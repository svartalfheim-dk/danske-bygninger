import {readFileSync as file,writeFileSync as save} from 'node:fs'
import {createRequire} from 'node:module'
import {resolve,dirname} from 'node:path'
import {fileURLToPath,pathToFileURL} from 'node:url'
const read=p=>file(p,'utf8')
const dist=fileURLToPath(new URL('../dist/',import.meta.url))
const [id,input]=process.argv.slice(2)
if(!/^[a-z0-9-]+$/.test(id||'')||!input)throw new Error('Angiv id og sti til den selvstændige HTML-fil')
const old=resolve(input)
const path=resolve(dirname(old),'site')
const modelRequire=createRequire(resolve(path,'package.json'))
const {build}=modelRequire('esbuild')
const models=JSON.parse(read(dist+'register.js').replace(/^window.REGISTER = /,'').replace(/;\s*$/,''))
const hook=`
let atlasDone=false
window.addEventListener('message',ev=>{
 if(ev.source!==parent||ev.data?.type!=='atlas:show'||atlasDone)return
 atlasDone=true
 const key=ev.data.key
 if(key==='tur')tour(0)
 else if(key==='dele')spread(1,true)
 else if(key==='loeft')document.getElementById('roof')?.click()
 else if(Object.hasOwn(info,key)){
  select(key,true)
  if(ev.data.room&&info[key].group===4)enter()
 }
})
document.querySelector('#tilbage').onclick=()=>parent.postMessage({type:'atlas:close'},'*')
window.addEventListener('keydown',ev=>{
 if(ev.key==='Escape'&&!panelMode&&!modal.open&&!solo&&!inside&&document.querySelector('#cameras').hidden&&!e&&!ev.defaultPrevented)parent.postMessage({type:'atlas:close'},'*')
},true)
parent.postMessage({type:'atlas:ready'},'*')
`
const css=`
#tilbage svg{width:18px}
@media(min-width:901px) and (max-width:1180px){body.show #tilbage span,body.show #browse span{display:none}body.show #tilbage,body.show #browse{padding:0;width:44px}}
@media(max-width:820px),(max-height:550px){#tilbage span,body.show #tilbage span{display:none}#tilbage,body.show #tilbage{padding:0;width:40px;height:40px}}
@media(max-width:496px){#brand,body.show #brand{font-size:clamp(20px,6.17vw,26px)}#crown{width:26px}#browse span{display:none}#browse,body.show #browse{width:40px;padding:0}nav{gap:5px}header,body.show header{padding:15px 12px}#brand small{font-size:8px}}
@media(max-width:350px){header,body.show header{padding:14px 8px}#brand,body.show #brand{gap:4px}#crown{width:22px}#brand small{font-size:7px}nav{gap:4px}#tilbage,#browse,#about,body.show #tilbage,body.show #browse{height:36px;width:36px}}
@media(max-height:550px) and (orientation:landscape) and (max-width:720px){body.show header{display:none}}
body.inside header{display:flex}
body.inside header>*:first-child,body.inside #browse,body.inside #about{display:none}
body.inside #tilbage{font-size:14px;height:40px}
@media(max-width:820px){body.inside #tilbage{width:auto;padding:0 12px}body.inside #tilbage span{display:block}}
.scroll p{font-size:16px}
`
const home=`<button class="pill" id="tilbage" aria-label="Tilbage til samlingen" title="Tilbage til samlingen"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg><span>Tilbage</span></button>`
{
 const guide=await import(pathToFileURL(resolve(path,'guide.js')))
 const part=JSON.parse(read(path+'/parts.json'))
 const src=read(path+'/view.js').replace("catch(e){$('loading')", "catch(e){parent.postMessage({type:'atlas:error'},'*');$('loading')")
 const view=await build({stdin:{contents:src+'\n'+hook,resolveDir:resolve(path)},bundle:true,format:'iife',target:'es2020',minify:true,write:false,legalComments:'inline'})
 const original=read(old)
 const i=original.indexOf('<script>'),j=original.indexOf('</script>',i)
 if(i<0||j<0||!original.includes('<nav>')||!src.includes('function select(')||!src.includes('window.modelStatus'))throw new Error('model script')
 const page=(original.slice(0,i+8)+view.outputFiles[0].text.replaceAll('</script','<\\/script')+original.slice(j)).replace('<nav>',()=>'<nav>'+home).replace('</style>',()=>css+'</style>')
 save(dist+'models/'+id+'.html',page)
 models[id]={links:guide.links,sections:guide.sections,parts:Object.entries(guide.info).map(([key,{group,fact,lead,note,sources}])=>({key,name:part[key].name,group,fact,lead,note,sources}))}
 console.log(id,models[id].parts.length,page.length)
}
save(dist+'register.js','window.REGISTER = '+JSON.stringify(models,null,1)+';\n')
