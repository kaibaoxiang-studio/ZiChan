import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const index = JSON.parse(fs.readFileSync(path.join(root, 'index.json'), 'utf8'));
const entries = new Map(index.entries.map(e => [e.id, e]));
const body = id => fs.readFileSync(path.resolve(root, epath(id)), 'utf8');
const epath = id => entries.get(id).entry_path;
function fail(message) { throw new Error(message); }
function args(argv) {
  const out = {}; for (let i=0;i<argv.length;i++) { const a=argv[i]; if (a==='--query'||a==='--domain'||a==='--id') out[a.slice(2)] = argv[++i]; else if (a==='--read') out.read=true; else if (a==='--list-domains') out.listDomains=true; else fail(`未知参数: ${a}`); }
  return out;
}
const a = args(process.argv.slice(2));
if (!a.listDomains && !a.query && !a.id) fail('需要 --query、--id 或 --list-domains');
if (a.listDomains) { console.log(JSON.stringify({domains:[...new Set(index.entries.map(e=>e.domain))]}, null, 2)); process.exit(0); }
if (a.id) { const e=entries.get(a.id); if(!e) fail(`未找到条目: ${a.id}`); console.log(JSON.stringify(a.read?{entry:e,content:body(a.id)}:{entry:e},null,2)); process.exit(0); }
const terms=a.query.trim().split(/\s+/).filter(Boolean);
if (!terms.length) fail('查询不能为空');
const domainAliases = {
  visual: '01-visual-language',
  space: '02-spatial-design',
  atmosphere: '03-atmosphere-design',
  narrative: '04-narrative-design',
  game: '05-game-specific',
  workflow: '06-production-workflow',
  cases: '07-case-studies'
};
const domainFilter = a.domain ? (domainAliases[a.domain] || a.domain) : null;
if (domainFilter && !index.entries.some(e => e.domain === domainFilter || e.domain.startsWith(`${domainFilter}/`))) fail(`未找到领域: ${a.domain}`);
const results=index.entries.filter(e => !domainFilter || e.domain === domainFilter || e.domain.startsWith(`${domainFilter}/`)).map(e=>{ const hay=[e.title,e.domain,...e.tags].join(' ').toLowerCase(); const matches=terms.filter(t=>hay.includes(t.toLowerCase())); return {entry:e,matches,score:matches.length}; }).filter(x=>x.score).sort((x,y)=>y.score-x.score||x.entry.id.localeCompare(y.entry.id));
console.log(JSON.stringify({query:a.query,returned:results.length,results:results.map(x=>({...x.entry,matches:x.matches}))},null,2));
