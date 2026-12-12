import assert from 'node:assert/strict'
import {existsSync,readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
process.chdir(fileURLToPath(new URL('../dist/',import.meta.url)))
globalThis.window={}
await import('../dist/register.js')
await import('../dist/bygninger.js')
const {HOUSES,REGISTER}=window
const ids=new Set(),stories=new Set()
function unique(id,set){
 assert.match(id,/^[a-z0-9-]+$/)
 assert(!set.has(id),id)
 set.add(id)
}
let count=0
for(const b of HOUSES){
 unique(b.id,ids)
 const {parts,sections,links}=REGISTER[b.id]
 const sources={...links,...b.sources}
 const verify=s=>s.split(' ').forEach(key=>assert(sources[key],key+' i '+b.id))
 for(const [name,url] of Object.values(sources)){
  assert(name.length>2)
  assert.equal(new URL(url).protocol,'https:')
 }
 const keys=new Set()
 for(const p of parts){
  unique(p.key,keys)
  verify(p.sources.join(' '))
  assert(sections[p.group])
  count++
 }
 const media=n=>assert(existsSync('assets/'+n+'.webp'),n)
 assert(existsSync('assets/plan-'+b.id+'.png'),b.id)
 media(b.id);media('dele-'+b.id)
 assert(readFileSync('models/'+b.id+'.html','utf8').includes('atlas:ready'))
 assert(b.xy[0]>=385000&&b.xy[0]<=935000&&b.xy[1]>=6010000&&b.xy[1]<=6470000)
 verify(b.maprefs)
 b.years.forEach(([y,t,r,k])=>{verify(r);assert(keys.has(k))})
 b.paragraphs.forEach(([,r])=>verify(r))
 for(const s of b.stories){
  unique(s.id,stories)
  media(s.cover)
  assert(keys.has(s.part))
  s.text.forEach(([,r])=>verify(r))
  if(s.inside)assert(REGISTER[b.id].places?.includes(s.part)||parts.some(p=>p.group===4&&p.key===s.part))
  assert(s.quiz[1][s.quiz[2]])
 }
}
console.log(ids.size,'bygninger,',stories.size,'fortællinger og',count,'opslag kontrolleret.')
