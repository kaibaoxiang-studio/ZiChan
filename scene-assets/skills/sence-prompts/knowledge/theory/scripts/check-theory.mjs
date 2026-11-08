import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const index=JSON.parse(fs.readFileSync(path.join(root,'index.json'),'utf8'));
const sources=JSON.parse(fs.readFileSync(path.join(root,'sources.json'),'utf8'));
const errors=[]; const ids=new Set();
if(index.schema_version!=='1.0.0') errors.push('index schema_version');
for(const e of index.entries){
  if(!/^[a-z0-9-]+$/.test(e.id)||ids.has(e.id)) errors.push(`重复或非法ID: ${e.id}`); ids.add(e.id);
  if(!e.title||!e.domain||!Array.isArray(e.tags)||!e.tags.length) errors.push(`字段缺失: ${e.id}`);
  const target=path.resolve(root,e.entry_path);
  if(!target.startsWith(root)||!fs.existsSync(target)) errors.push(`正文缺失: ${e.id}`);
  else if(!fs.readFileSync(target,'utf8').startsWith(`# ${e.id} ${e.title}\n`)) errors.push(`正文标题不一致: ${e.id}`);
}
if(!Array.isArray(sources.sources)||sources.sources.length<1) errors.push('来源为空');
console.log(JSON.stringify({passed:errors.length===0,entries:index.entries.length,sources:sources.sources.length,errors},null,2));
if(errors.length) process.exit(1);
