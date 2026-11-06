from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
import time
import uuid

from .appserver import AppServer, envelope_schema
from .common import inside, fingerprint, sha, read_json, write_json, now, redact
from .contracts import graph_order, bind_inputs, validate_data
from .store import Store
from .delivery import (completion_mode, verify_text, verify_main_file, prompt_document_allowed,
                       asset_workbook_allowed, verify_asset_workbook,
                       verify_prompt_document, verify_prompt_text, PROMPT_DOCUMENT_CAPABILITIES)


def _scheduler_pid_alive(pid):
    """Probe a scheduler without sending Windows' terminating ``kill(pid, 0)``.

    Unknown/denied Windows state raises so the existing lock remains intact.
    The minimum SYNCHRONIZE right permits a zero-time process-handle wait.
    """
    if os.name != 'nt':
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        return True
    if not 0 < pid <= 0xffffffff:
        raise ValueError('Scheduler lock has an invalid Windows process ID')
    import ctypes
    from ctypes import wintypes
    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel32.OpenProcess.restype = wintypes.HANDLE
    kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel32.WaitForSingleObject.restype = wintypes.DWORD
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel32.CloseHandle.restype = wintypes.BOOL
    handle = kernel32.OpenProcess(0x00100000, False, pid)  # SYNCHRONIZE only
    if not handle:
        error = ctypes.get_last_error()
        if error == 87:  # ERROR_INVALID_PARAMETER: no process for this valid PID
            return False
        raise OSError(error, 'Cannot establish scheduler process state; lock preserved')
    try:
        result = kernel32.WaitForSingleObject(handle, 0)
        if result == 0:  # WAIT_OBJECT_0: the process has terminated
            return False
        if result == 0x00000102:  # WAIT_TIMEOUT: still running
            return True
        raise OSError(ctypes.get_last_error(), 'Cannot wait on scheduler process; lock preserved')
    finally:
        if not kernel32.CloseHandle(handle):
            raise OSError(ctypes.get_last_error(), 'Cannot close scheduler process handle; lock preserved')


def input_files(value):
    found={}
    def visit(item):
        if isinstance(item,dict):
            for child in item.values(): visit(child)
        elif isinstance(item,list):
            for child in item: visit(child)
        elif isinstance(item,str) and len(item)<4096:
            try:
                path=Path(item)
                if path.is_absolute() and path.is_file(): found[str(path.resolve())]=sha(path)
            except OSError: pass
    # A caller-bound persistent document is the mutable output, protected by
    # document revision checks; it is not an immutable upstream input file.
    visit({key: child for key, child in value.items() if key != 'document_path'}
          if isinstance(value, dict) else value)
    return found

def verify_result(result, capability, artifact_dir, task_inputs=None, plugin_root=None):
    validate_data(result,envelope_schema(capability['output_schema']))
    artifacts=[]
    if result['status']=='succeeded':
        validate_data(result['result'],capability['output_schema'])
        character_task = capability.get('id', '').startswith('character-')
        asset_workbook = asset_workbook_allowed(capability, task_inputs)
        mode = completion_mode(capability, task_inputs, result['result']) if character_task else 'files'
        ordinary_document = prompt_document_allowed(capability, task_inputs) if character_task else False
        main = result['result'].get('artifact_path', '')
        bound_document = None
        if ordinary_document and isinstance(main, str) and Path(main).is_absolute():
            target = (task_inputs or {}).get('document_path')
            if (Path(main).expanduser().is_symlink() or not target
                    or Path(target).expanduser().resolve() != Path(main).expanduser().resolve()
                    or Path(main).suffix.lower() not in {'.md', '.markdown'}):
                raise ValueError('Absolute prompt document must equal actual inputs.document_path')
            bound_document = Path(main).expanduser().resolve()
        for relative in result['artifacts']:
            path=(bound_document if bound_document is not None and relative == main
                  else inside(artifact_dir,relative))
            if not path.is_file() or path.is_symlink():
                raise ValueError(f'Missing or invalid artifact: {relative}')
            artifacts.append({'path':str(path.resolve()),'sha256':sha(path)})
        if character_task and mode != 'files':
            verify_text(result['result'])
            if capability.get('id') == 'character-image-prompt':
                root=Path(plugin_root or Path(__file__).resolve().parents[2]).resolve()
                if ordinary_document:
                    verify_prompt_text(result['result']['content'], task_inputs, root)
                else:
                    helper=inside(root,'scripts/verify_prompt_delivery.py')
                    checked=subprocess.run([sys.executable,str(helper),'--text'],
                                           input=json.dumps({'inputs':task_inputs,'content':result['result']['content']},ensure_ascii=False),
                                           capture_output=True,text=True,encoding='utf-8',timeout=30)
                    if checked.returncode:
                        raise ValueError('Prompt text contract failed: '+(checked.stderr or checked.stdout).strip())
            return artifacts
        if character_task or 'artifact_path' in capability.get('output_schema', {}).get('properties', {}):
            verify_main_file(result['result'], result['artifacts'], artifact_dir)
        if asset_workbook:
            root = Path(plugin_root or Path(__file__).resolve().parents[2]).resolve()
            verify_asset_workbook(inside(artifact_dir, main), task_inputs, root)
            return artifacts
        if capability.get('id') in PROMPT_DOCUMENT_CAPABILITIES:
            main = result['result']['artifact_path']
            if Path(main).suffix.lower() in {'.md', '.markdown'} and ordinary_document:
                root=Path(plugin_root or Path(__file__).resolve().parents[2]).resolve()
                validated = verify_prompt_document(bound_document or inside(artifact_dir, main), task_inputs or {}, root)
                seen = {item['path'] for item in artifacts}
                for filename in validated['artifacts']:
                    path = Path(filename)
                    if not path.is_absolute() or not path.is_file() or path.is_symlink():
                        raise ValueError('Missing or invalid program-derived prompt artifact')
                    resolved = str(path.resolve())
                    if resolved not in seen:
                        artifacts.append({'path': resolved, 'sha256': sha(path)})
                        seen.add(resolved)
                return artifacts
            if (task_inputs or {}).get('delivery_contract') == 'prompt_document':
                raise ValueError('Prompt document delivery needs its actual Markdown main artifact')
            # A legacy JSON return remains subject to its complete old contract.
            # Choosing a Markdown filename never grants a formal/typed escape.
            if capability.get('id') == 'character-assets':
                if Path(main).suffix.lower() != '.json':
                    raise ValueError('Formal/typed delivery requires its real typed artifact, not a renamed document')
                value = read_json(inside(artifact_dir, main))
                legacy = {'CharacterDesignDeliveryV1': ('character-design-delivery-v1', ['design-result.json', 'design.md']),
                          'CharacterPromptPackageV1': ('character-prompt-package-v1', ['prompt-package.json', '提示词.txt'])}
                if not isinstance(value, dict) or value.get('schema_version') not in legacy:
                    raise ValueError('Character delivery needs a validated prompt document or supported legacy typed result')
                contract, required = legacy[value['schema_version']]
                capability = {**capability, 'artifact_contract': contract, 'required_artifacts': required}
        for required in capability.get('required_artifacts',[]):
            if required not in result['artifacts']:
                raise ValueError(f'Required artifact not declared: {required}')
        if capability.get('artifact_contract')=='character-design-delivery-v1':
            if result['result'].get('artifact_path')!='design-result.json':
                raise ValueError('Design result artifact_path must identify design-result.json')
            if not isinstance(task_inputs,dict):
                raise ValueError('Design delivery needs the actual task inputs and project basis')
            root=Path(plugin_root or Path(__file__).resolve().parents[2]).resolve()
            helper=inside(root,'scripts/verify_design_delivery.py')
            checked=subprocess.run([sys.executable,str(helper),'validate','--design',
                                    str(inside(artifact_dir,'design-result.json')),
                                    '--markdown',str(inside(artifact_dir,'design.md'))],
                                   input=json.dumps(task_inputs,ensure_ascii=False),
                                   capture_output=True,text=True,encoding='utf-8',timeout=30)
            if checked.returncode:
                raise ValueError('Design delivery contract failed: '+(checked.stderr or checked.stdout).strip())
        if capability.get('artifact_contract')=='character-prompt-package-v1':
            if result['result'].get('artifact_path')!='prompt-package.json':
                raise ValueError('Prompt result artifact_path must identify prompt-package.json')
            package=read_json(inside(artifact_dir,'prompt-package.json'))
            if not isinstance(package,dict) or package.get('schema_version')!='CharacterPromptPackageV1':
                raise ValueError('Prompt output must be CharacterPromptPackageV1 JSON')
            if package.get('stage') not in {'avatar','expression','full_body','costume_design','execution'}:
                raise ValueError('Prompt package has no valid image stage')
            prompts=package.get('prompts')
            if not isinstance(prompts,list) or not prompts or any(
                not isinstance(item,dict) or not isinstance(item.get('text'),str) or not item['text'].strip()
                for item in prompts):
                raise ValueError('Prompt package needs nonempty prompts[].text')
            if not isinstance(package.get('acceptance_checks'),list) or not package['acceptance_checks']:
                raise ValueError('Prompt package needs acceptance_checks')
            if '提示词.txt' not in result['artifacts']:
                raise ValueError('Required artifact not declared: 提示词.txt')
            text_path=inside(artifact_dir,'提示词.txt')
            expected_text=('\n\n'.join(item['text'] for item in prompts)+'\n').encode('utf-8')
            if text_path.read_bytes()!=expected_text:
                raise ValueError('提示词.txt must be the exact UTF-8 export of prompts[].text')
            if not isinstance(task_inputs,dict):
                raise ValueError('Prompt delivery needs the actual task inputs and project basis')
            root=Path(plugin_root or Path(__file__).resolve().parents[2]).resolve()
            helper=inside(root,'scripts/verify_prompt_delivery.py')
            checked=subprocess.run([sys.executable,str(helper),'--package',
                                    str(inside(artifact_dir,'prompt-package.json'))],
                                   input=json.dumps(task_inputs,ensure_ascii=False),
                                   capture_output=True,text=True,encoding='utf-8',timeout=30)
            if checked.returncode:
                raise ValueError('Prompt delivery contract failed: '+(checked.stderr or checked.stdout).strip())
    return artifacts

class Executor:
    def __init__(self, root, agent_backend='host'):
        if agent_backend not in {'host', 'appserver'}:
            raise ValueError('Unknown agent backend')
        self.agent_backend=agent_backend
        self.root=Path(root).resolve()
        self.client=None
        self.client_lock=threading.Lock()

    def __call__(self, capability, task, node, canceled, thread_id, on_thread):
        directory=Path(task['artifact_dir'])
        directory.mkdir(parents=True,exist_ok=True)
        validate_data(task['inputs'],capability['input_schema'])
        if prompt_document_allowed(capability, task['inputs']):
            # This is the actual caller-bound task, not a model-authored copy.
            inputs_path = directory / 'task-inputs.json'
            write_json(inputs_path, task['inputs'])
            task = {**task, 'inputs_path': str(inputs_path.resolve())}
        execution=capability['execution']
        timeout=node.get('timeout_seconds',600)
        if execution['kind']=='agent':
            if self.agent_backend != 'appserver':
                raise RuntimeError('Agent work requires host-native subagents; this CLI cannot call host tools. Use the plugin Skill in the host, or explicitly opt into temporary compatibility execution with --agent-backend appserver.')
            with self.client_lock:
                if self.client is None:
                    client=AppServer()
                    try:
                        client.start()
                    except Exception:
                        client.close()
                        raise
                    self.client=client
            return self.client.run(inside(self.root,f'skills/{capability["skill_name"]}/SKILL.md'),
                task,envelope_schema(capability['output_schema']),directory,
                writable=execution.get('access','read-only')=='workspace-write',
                network=execution.get('network',False),timeout=timeout,cancel=canceled,
                thread_id=thread_id,on_thread=on_thread)
        write_json(directory/'input.json',task)
        result_path=directory/'result.json'
        result_path.unlink(missing_ok=True)
        script=inside(self.root,execution['script'])
        env={**os.environ,'PYTHONPATH':str(self.root/'runtime'),
             'PYTHONUTF8':'1','PYTHONIOENCODING':'utf-8'}
        with (directory/'stdout.log').open('w',encoding='utf-8') as stdout, (directory/'stderr.log').open('w',encoding='utf-8') as stderr:
            process=subprocess.Popen([sys.executable,str(script),'--input',str(directory/'input.json'),
                                      '--output',str(result_path)],cwd=directory,env=env,
                                     stdout=stdout,stderr=stderr,start_new_session=os.name!='nt')
            deadline=time.monotonic()+timeout
            try:
                while process.poll() is None:
                    if canceled.is_set(): raise InterruptedError('Task canceled')
                    if time.monotonic()>=deadline: raise TimeoutError('Python node timed out')
                    time.sleep(0.05)
                if process.returncode:
                    raise RuntimeError(f'Python node exited {process.returncode}; see {directory / "stderr.log"}')
                if not result_path.is_file(): raise ValueError('Python node did not write result.json')
                return read_json(result_path),None
            finally:
                if process.poll() is None:
                    if os.name=='nt': process.kill()
                    else: os.killpg(process.pid,signal.SIGKILL)
                    process.wait()

    def close(self):
        client,self.client=self.client,None
        if client: client.close()

class Engine:
    def __init__(self, root, workspace, executor=None, *, agent_backend='host'):
        self.root=Path(root).resolve()
        self.workspace=Path(workspace).resolve()
        self.catalog=read_json(self.root/'capabilities.json')
        self.capabilities={item['id']:item for item in self.catalog['capabilities']}
        self.store=Store(self.workspace/'.harness/runs.sqlite3')
        self.executor=executor or Executor(self.root, agent_backend=agent_backend)

    def create(self,workflow,inputs):
        graph_order(workflow,self.capabilities)
        run_id='run-'+uuid.uuid4().hex[:16]
        self.store.append(run_id,'created',{'run_id':run_id,'graph':workflow,'inputs':inputs,
            'plugin_hash':fingerprint(self.root),'input_files':input_files(inputs),'created_at':now()})
        return run_id

    def execute(self,run_id,answers=None):
        base=self.workspace/'.harness'/run_id
        base.mkdir(parents=True,exist_ok=True)
        lock=base/'scheduler.lock'
        if lock.exists():
            if not _scheduler_pid_alive(int(lock.read_text())):
                lock.unlink()
            else:
                raise RuntimeError('A scheduler already owns this run')
        fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
        os.write(fd,str(os.getpid()).encode()); os.close(fd)
        try:
            return self._execute(run_id,base,answers)
        finally:
            lock.unlink(missing_ok=True)
            close=getattr(self.executor,'close',None)
            if close: close()

    def _execute(self,run_id,base,answers):
        state=self.store.get(run_id)
        if state['status']=='canceled': raise ValueError('Canceled runs are immutable; create a new run')
        if fingerprint(self.root)!=state['plugin_hash']:
            raise ValueError('Plugin changed; create a new run with current capabilities')
        if input_files(state['inputs'])!=state['input_files']:
            raise ValueError('Input files changed; create a new run')
        graph=state['graph']
        order=graph_order(graph,self.capabilities)
        nodes={node['id']:node for node in graph['nodes']}
        for node_id,prior in list(state['nodes'].items()):
            if prior['status']=='succeeded':
                recorded=verify_result(prior['output'],self.capabilities[nodes[node_id]['capability']],
                                       base/node_id/f'attempt-{prior["attempt"]}',
                                       bind_inputs(nodes[node_id],state['inputs'],{
                                           key:value['output']['result'] for key,value in state['nodes'].items()
                                           if value.get('status')=='succeeded'}),self.root)
                if recorded!=prior.get('artifacts',[]):
                    raise ValueError('Completed artifact changed; create a new run')
            if prior['status']=='running':
                can_retry=nodes[node_id].get('idempotent',False) and prior['attempt']<=nodes[node_id].get('retries',1)
                self.store.append(run_id,'node',{**prior,'status':'retry' if can_retry else 'failed',
                                                'error':'Previous scheduler interrupted'})
        if answers: self.store.append(run_id,'answers',answers)
        resumable = {key for key,value in self.store.get(run_id)['nodes'].items()
                     if value['status']=='blocked'} if answers else set()
        self.store.append(run_id,'status',{'status':'running'})
        cap=min(3,max(1,graph.get('max_concurrency',3)))
        canceled=threading.Event()
        futures={}
        with ThreadPoolExecutor(max_workers=cap) as pool:
            while True:
                state=self.store.get(run_id)
                if state['status']=='canceled':
                    canceled.set()
                    for future in futures: future.cancel()
                    break
                completed={key:value for key,value in state['nodes'].items() if value['status']=='succeeded'}
                if len(completed)==len(nodes):
                    self.store.append(run_id,'status',{'status':'completed'})
                    break
                active={value[0] for value in futures.values()}
                ready=[]
                for node_id in order:
                    prior=state['nodes'].get(node_id,{})
                    if node_id in active or node_id in completed: continue
                    if prior.get('status') in {'failed','blocked'}:
                        if not (prior['status']=='blocked' and node_id in resumable): continue
                    if all(dep in completed for dep in nodes[node_id].get('depends_on',[])):
                        ready.append(node_id)
                for node_id in ready[:cap-len(futures)]:
                    node=nodes[node_id]
                    prior=state['nodes'].get(node_id,{})
                    attempt=prior.get('attempt',0)+(0 if prior.get('status')=='blocked' else 1)
                    attempt=max(1,attempt)
                    directory=base/node_id/f'attempt-{attempt}'
                    try:
                        inputs=bind_inputs(node,state['inputs'],{key:value['output']['result'] for key,value in completed.items()})
                    except (ValueError, KeyError, TypeError) as exc:
                        self.store.append(run_id,'node',{'id':node_id,'status':'failed','attempt':attempt,
                            'error':redact(exc),'finished_at':now()})
                        continue
                    resumable.discard(node_id)
                    task={'task_id':f'{run_id}:{node_id}:{attempt}','objective':node.get('objective',''),
                          'inputs':inputs,'answers':state.get('answers',{}),'artifact_dir':str(directory)}
                    if prior.get('status') == 'blocked':
                        task['previous_output'] = prior.get('output')
                    record={'id':node_id,'status':'running','attempt':attempt,
                            'thread_id':prior.get('thread_id'),'started_at':now()}
                    self.store.append(run_id,'node',record)
                    def remember(thread_id,record=record):
                        self.store.append(run_id,'node',{**record,'thread_id':thread_id})
                    future=pool.submit(self.executor,self.capabilities[node['capability']],task,node,canceled,
                                       prior.get('thread_id'),remember)
                    futures[future]=(node_id,attempt,directory,inputs)
                if not futures:
                    blocked=[value for value in state['nodes'].values() if value['status']=='blocked']
                    status='awaiting_input' if blocked else 'failed'
                    questions=[q for value in blocked for q in value.get('output',{}).get('questions',[])]
                    self.store.append(run_id,'status',{'status':status,'questions':list(dict.fromkeys(questions))})
                    break
                done,_=wait(futures,timeout=0.2,return_when=FIRST_COMPLETED)
                for future in done:
                    node_id,attempt,directory,task_inputs=futures.pop(future)
                    if self.store.get(run_id)['status']=='canceled': continue
                    prior=self.store.get(run_id)['nodes'][node_id]
                    try:
                        output,thread_id=future.result()
                        artifacts=verify_result(output,self.capabilities[nodes[node_id]['capability']],directory,
                                                task_inputs,self.root)
                        status=output['status']
                        if status=='failed': raise ValueError(output.get('error') or 'Node returned failed')
                        self.store.append(run_id,'node',{**prior,'status':status,'output':output,
                            'thread_id':thread_id,'artifacts':artifacts,'finished_at':now()})
                    except Exception as exc:
                        node=nodes[node_id]
                        retry=node.get('idempotent',False) and attempt<=node.get('retries',1)
                        self.store.append(run_id,'node',{**prior,'status':'retry' if retry else 'failed',
                            'error':redact(exc),'finished_at':now()})
        result=self.store.get(run_id)
        write_json(base/'run-report.json',result)
        return result
