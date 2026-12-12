import {readFileSync as file,writeFileSync as save} from 'node:fs'
import {build} from 'esbuild'
const inline=p=>file(p).toString('base64')
const font=n=>inline('node_modules/@fontsource-variable/'+n+'/files/'+n+'-latin-wght-normal.woff2')
const style=file('style.css','utf8').replace('__DM__',font('dm-sans')).replace('__NR__',font('newsreader'))
const out=await build({entryPoints:['view.js'],bundle:true,format:'iife',target:'es2020',minify:true,write:false,legalComments:'inline'})
const html=file('template.html','utf8').replace('__SCRIPT__',()=>out.outputFiles[0].text.replaceAll('</script','<\\/script')).replace('__STYLE__',()=>style).replace('__DATA__',()=>inline('../build/view.bin'))
const notices=['three','fflate','@fontsource-variable/dm-sans','@fontsource-variable/newsreader'].map(p=>p+'\n'+file('node_modules/'+p+'/LICENSE','utf8')).join('\n')
save('../Christiansborg.html',html+'\n<!--\n'+notices.replaceAll('-->','- ->')+'\n-->')
