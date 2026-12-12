import {readFileSync as file,writeFileSync as write,readdirSync as ls} from 'node:fs'
import {resolve} from 'node:path'
import {fileURLToPath} from 'node:url'
const out=resolve(process.argv[2]||'Bygningsatlas.html')
process.chdir(fileURLToPath(new URL('../dist/',import.meta.url)))
const read=p=>file(p,'utf8')
function dataUrl(p){
 const type=p.endsWith('.woff2')?'font/woff2':p.endsWith('.svg')?'image/svg+xml':p.endsWith('.png')?'image/png':'image/webp'
 return 'data:'+type+';base64,'+file(p).toString('base64')
}
const stills=Object.fromEntries(ls('assets').map(n=>[n.split('.')[0],dataUrl('assets/'+n)]))
const pages=Object.fromEntries(ls('models').filter(n=>n.endsWith('.html')).map(n=>[n.slice(0,-5),read('models/'+n)]))
const css=read('atlas.css').replace(/url\((fonts\/[^)]+)\)/g,(_,n)=>'url('+dataUrl(n)+')')
const scripts=['register.js','bygninger.js','atlas.js'].map(read).join('\n;\n').replaceAll('</script','<\\/script')
const json=x=>JSON.stringify(x).replaceAll('<','\\u003c')
const pack='window.STILLS='+json(stills)+';window.MODELS='+json(pages)+';\n'+scripts
const html=read('index.html').replaceAll('assets/atlas.svg',stills.atlas).replace(/<script defer.*?<\/script>\n/g,'').replace('<link rel="stylesheet" href="atlas.css">',()=>'<style>'+css+'</style>').replace('</body>',()=>'<script>'+pack+'</script></body>')
const licenses=ls('fonts').filter(n=>n.endsWith('.md')).map(n=>read('fonts/'+n)).join('\n').replaceAll('-->','- ->')
write(out,html+'\n<!--\n'+licenses+'\n-->')
console.log('Samlet i',out)
