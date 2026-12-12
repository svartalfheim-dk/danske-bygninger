import {readFileSync as file,writeFileSync as save,existsSync,mkdirSync} from 'node:fs'
import {build} from 'esbuild'
const inline=p=>file(p).toString('base64')
const font=n=>inline('node_modules/@fontsource-variable/'+n+'/files/'+n+'-latin-wght-normal.woff2')
const style=file('style.css','utf8').replace('__DM__',font('dm-sans')).replace('__NR__',font('newsreader'))
const out=await build({entryPoints:['view.js'],bundle:true,format:'iife',target:'es2020',minify:true,write:false,legalComments:'inline'})
const notices=['three','fflate','@fontsource-variable/dm-sans','@fontsource-variable/newsreader'].map(p=>p+'\n'+file('node_modules/'+p+'/LICENSE','utf8')).join('\n')
const read=p=>JSON.parse(file(p,'utf8'))
for(const key of process.argv.slice(2)){
 const dir='../arbejde/'+key+'/'
 const stats=read(dir+'parts.json'),palette=read(dir+'farver.json'),model=read(dir+'meta.json')
 const o=existsSync(dir+'formidling.json')?read(dir+'formidling.json'):{}
 const ids=Object.keys(stats).filter(k=>k!=='sokkel')
 const info=Object.fromEntries(ids.map(k=>[k,{...model.objects[k],group:0,fact:stats[k].name,lead:'',note:'',sources:[],...o.info?.[k]}]))
 const data={stats,palette,model,info,sections:o.sections||['Dele'],route:o.route||[],links:o.links||{},eyes:o.eyes||{},intro:o.intro||'',limits:o.limits||'',tourName:o.tourName||'Rundvisning',subtitle:o.subtitle||'Bygningsatlas'}
 const html=file('template.html','utf8').replaceAll('__TITLE__',model.title).replaceAll('__SUB__',data.subtitle).replace('__VALUES__',()=>JSON.stringify(data).replaceAll('<','\\u003c')).replace('__SCRIPT__',()=>out.outputFiles[0].text.replaceAll('</script','<\\/script')).replace('__STYLE__',()=>style).replace('__DATA__',()=>inline(dir+'view.bin'))
 save(dir+key+'.html',html+'\n<!--\n'+notices.replaceAll('-->','- ->')+'\n-->')
 console.log(key,ids.length,html.length)
}
