'use strict'
const $=id=>document.getElementById(id)
const shapes={
 time:'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
 cube:'<path d="m12 2 9 5v10l-9 5-9-5V7zM3 7l9 5 9-5m-9 5v10M7.5 4.5l9 5"/>',
 grid:'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
 map:'<path d="m3 5 6-2 6 2 6-2v16l-6 2-6-2-6 2zm6-2v16m6-14v16"/>',
 pin:'<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.75"/>',
 layers:'<path d="m12 2 10 5-10 5L2 7zM2 12l10 5 10-5M2 17l10 5 10-5"/>',
 book:'<path d="M12 6C8.5 3.8 5 3.5 2 4.5v14c3-1 6.5-.7 10 1.5 3.5-2.2 7-2.5 10-1.5v-14c-3-1-6.5-.7-10 1.5zm0 0v14"/>',
 plus:'<path d="M5 12h14M12 5v14"/>',
 close:'<path d="m5 5 14 14m-14 0L19 5"/>',
 menu:'<path d="M3 6h18M3 12h18M3 18h18"/>',
 room:'<path d="M4 21h16M6 21V4h12v17m-12 0 8-3V2L6 4m5 8v.4"/>',
 tick:'<path d="m4 12 5 5L20 6"/>',
 walk:'<circle cx="12" cy="4" r="2"/><path d="m5 12 3-3 4-1 3 4 4 1m-6-5-2 6 4 3 1 5m-5-8-2 5-4 2"/>'
}
const icon=k=>'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24">'+shapes[k]+'</svg>'
const art=n=>window.STILLS?.[n]||'assets/'+n+'.webp'
const main=$('indhold'),houses=window.HOUSES
for(const b of houses){
 const info=window.REGISTER[b.id]
 b.places=info.places||[]
 b.links={...info.links,...b.sources}
 b.parts=info.parts
 b.sections=info.sections
}
const getHouse=id=>houses.find(b=>b.id===id)
const allStories=Array.from({length:Math.max(...houses.map(b=>b.stories.length))},(_,i)=>houses.map(b=>[b,b.stories[i]]).filter(([,s])=>s)).flat()
const storyById=id=>allStories.find(([,s])=>s.id===id)
function modelPath(b,key,inside){
 return '#model/'+b.id+(key?'/'+key:'')+(inside?'/inde':'')
}
function modelButton(b,key='',label='Åbn i 3D',inside=false,style='primary'){
 const glyph=key==='tur'?'walk':['dele','loeft'].includes(key)?'layers':inside?'room':'cube'
 return '<a class="'+style+'" href="'+modelPath(b,key,inside)+'" aria-label="'+label+' · '+b.title+'">'+icon(glyph)+label+'</a>'
}
const link=(b,id)=>'<a target="_blank" rel="noopener noreferrer" href="'+b.links[id][1]+'">'+b.links[id][0]+'</a>'
function sources(b,ids){
 return '<ul class="sources">'+[...new Set(ids.split(' '))].filter(Boolean).map(id=>'<li>'+link(b,id)+'</li>').join('')+'</ul>'
}
const crumb=(title,url)=>'<nav class="crumb" aria-label="Brødkrummer"><a href="#'+url+'">'+title+'</a><span>/</span>'
const heading=(label,lead)=>'<div><h1>'+label+'</h1><p class="lead">'+lead+'</p></div>'
function card(b){
 return `<article class="building ${b.tone}" data-house="${b.id}">
  <div class="art">
   <a class="model-link" href="${modelPath(b)}" aria-label="Udforsk ${b.title} i 3D">
    <img class="whole" loading="lazy" src="${art(b.id)}" alt="${b.alt}" width="1830" height="1210">
   </a>
   <button type="button" class="apart" aria-pressed="false" aria-label="Skil ${b.title} ad">${icon('layers')}<span>Skil ad</span></button>
  </div>
  <div class="description">
   <div class="meta">${icon('pin')}${b.city}<i></i>${b.year}<i></i>${b.style}</div>
   <h2><a href="${modelPath(b)}">${b.title}</a></h2>
   <div class="actions">${modelButton(b)}<a class="read" href="#bygning/${b.id}" aria-label="Historie og kilder for ${b.title}">${icon('book')}Historie og kilder</a></div>
  </div>
 </article>`
}
function toggleBuilding(button){
 const host=button.closest('.building'),b=getHouse(host.dataset.house)
 const apart=button.getAttribute('aria-pressed')!=='true'
 button.setAttribute('aria-pressed',String(apart))
 button.innerHTML=icon(apart?'cube':'layers')+'<span>'+(apart?'Saml':'Skil ad')+'</span>'
 button.setAttribute('aria-label',(apart?'Saml ':'Skil ')+b.title+(apart?'':' ad'))
 const a=host.querySelector('.model-link')
 if(!a.querySelector('.pieces')){
  const img=new Image()
  img.src=art('dele-'+b.id);img.className='pieces';img.alt=b.title+' adskilt i 3D'
  a.append(img)
 }
 host.classList.toggle('separated',apart)
 a.querySelector('.whole').setAttribute('aria-hidden',String(apart))
 a.querySelector('.pieces').setAttribute('aria-hidden',String(!apart))
 for(const m of host.querySelectorAll('a[href^="#model/"]'))m.href=modelPath(b,apart?'dele':'')
}
function storyTile([b,s]){
 return `<a class="story" href="#fortaelling/${s.id}"><div class="print ${s.cover} ${b.tone}"><img width="1360" height="900" loading="lazy" src="${art(s.cover)}" alt=""></div><div class="eyebrow">${b.short} · ${s.kind}</div><h3>${s.title}</h3></a>`
}
function features(pairs,title='Fortællinger fra husene',more=true){
 return `<section class="features"><div class="sectionhead"><h2>${title}</h2>${more?'<a class="read" href="#fortaellinger">Alle fortællinger</a>':''}</div><div class="tiles">${pairs.map(storyTile).join('')}</div></section>`
}
const sequence=['christiansborg','grundtvig','aros','egeskov','aarhus-raadhus','rundetaarn','legohouse','oesterlars','dybboel','rubjerg']
const galleryOrder=[...houses].sort((a,b)=>(sequence.indexOf(a.id)+1||1e3)-(sequence.indexOf(b.id)+1||1e3))
function yearList(){
 const year=b=>Number(String(b.year).match(/\d{3,4}/)?.[0]||0)
 return `<ol class="years" aria-label="Bygninger efter årstal">${[...houses].sort((a,b)=>year(a)-year(b)).map(b=>
  `<li><div class="date"><time>${b.year}</time><small>${b.yearNote}</small></div>
   <a class="yearimg ${b.tone}" href="${modelPath(b)}"><img alt="Se ${b.title} i 3D" src="${art(b.id)}"></a>
   <div><div class="meta">${b.city} · ${b.style}</div><h2><a href="#bygning/${b.id}">${b.title}</a></h2><p>${b.intro}</p>
   <div class="actions">${modelButton(b,'','Åbn i 3D',false,'read')}<a class="read" href="#bygning/${b.id}">${icon('book')}Historie og kilder</a></div></div></li>`).join('')}</ol>`
}
function gallery(type){
 const map=type==='kort',years=type==='tidslinje'
 const msg=years?'Følg arkitekturen gennem tiden. Årstallet viser en begivenhed i hvert hus’ historie.':map?'Vælg en by på kortet for at se, hvilke bygninger du kan besøge.':'Udforsk '+houses.length+' bygninger i 3D. Drej dem, skil dem ad, og gå på opdagelse i historien.'
 main.innerHTML=`<section class="intro">${heading('Danske bygninger',msg)}
  <nav class="views" aria-label="Vis samlingen som"><a href="#bygninger" ${map||years?'':'aria-current="page"'}>${icon('grid')}Galleri</a><a href="#kort" ${map?'aria-current="page"':''}>${icon('map')}Kort</a><a href="#tidslinje" ${years?'aria-current="page"':''}>${icon('time')}Tidslinje</a></nav></section>
  ${map?mapHTML():years?yearList():`<section class="cards" aria-label="Bygninger">${galleryOrder.map(card).join('')}</section>`}
  ${features(allStories.slice(0,3))}`
 if(map){
  const first=getHouse(location.hash.split('/')[1])
  if(first){
   const active=[...main.querySelectorAll('.pin')].find(n=>n.dataset.city===first.city)
   active?.setAttribute('aria-current','location')
  }
 }
}
function mapHTML(){
 const cities=new Map()
 for(const b of houses){
  if(!cities.has(b.city))cities.set(b.city,[])
  cities.get(b.city).push(b)
 }
 const pins=[...cities].map(([city,items],i)=>{
  const {xy:[x,y]}=items[0],left=(x-385000)*.002/11,top=(6470000-y)*.002/9.2
  return `<a style="left:${left}%;top:${top}%" data-city="${city}" class="pin ${(left>84||city==='Sønderborg'||city==='Billund')?'west':''}" href="${'#kort/'+items[0].id}" aria-label="${city} · ${items.map(b=>b.title).join(', ')}"><span>${city}${items.length===1?'':' ('+items.length+')'}</span></a>`
 }).join('')
 const selected=location.hash.split('/')[1]
 const list=selected&&getHouse(selected)?cities.get(getHouse(selected).city):houses
 return `<section class="mapbox">
 <div class="mapview"><div class="mapdraw"><img src="${window.STILLS?.danmark||'assets/danmark.svg'}" alt="Danmark" width="1100" height="920">${pins}</div></div>
 <div class="maplist" tabindex="0" aria-label="Bygninger på kortet"><h2>${list===houses?'Vælg en bygning':list[0].city}</h2>
 ${list.map(b=>`<article><a class="little ${b.tone}" aria-label="Se ${b.title} i 3D" href="${modelPath(b)}"><img src="${art(b.id)}" alt=""></a>
 <div><small>${b.city} · ${b.year}</small><h3><a href="${modelPath(b)}">${b.title}</a></h3><a class="read" href="#bygning/${b.id}">Historie og kilder</a></div></article>`).join('')}
 ${list===houses?'':'<a class="read" href="#kort">Vis alle steder</a>'}
 <p class="credits">Kort fra <a href="https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/" target="_blank" rel="noopener">Natural Earth</a> · Adressedata fra <a href="https://datafordeler.dk/dataoversigt/danmarks-adresseregister-dar/dar-graphql/" target="_blank" rel="noopener">DAR</a></p></div></section>`
}
function storyIndex(id){
 const b=getHouse(id)
 main.innerHTML=`<section class="intro">${heading('Fortællinger','Fra vindrosen på Dybbøl Mølle til de otte ovenlys i Billund.')}</section>
 <div class="filters"><a href="#fortaellinger" ${b?'':'aria-current="page"'}>Alle</a>${houses.map(item=>`<a href="#fortaellinger/${item.id}" ${item===b?'aria-current="page"':''}>${item.short}</a>`).join('')}</div>
 <div class="tiles collections">${allStories.filter(([owner])=>!b||owner===b).map(storyTile).join('')}</div>`
}
function article(b,s){
 const other=allStories.filter(([owner,t])=>t!==s).sort(([a],[c])=>(a===b)-(c===b)).slice(0,3)
 main.innerHTML=`${crumb('Fortællinger','fortaellinger')}<a href="#bygning/${b.id}">${b.short}</a></nav>
 <article class="essay">
 <div class="copy">
 <div class="eyebrow">${s.kind}</div><h1>${s.title}</h1><p class="standfirst">${s.lead}</p>
 ${s.text.map(([text])=>'<p>'+text+'</p>').join('')}
 <aside class="notice"><h2>Se efter i modellen</h2><p>${s.tip}</p>${modelButton(b,s.part,s.label,s.inside)}</aside>
 <fieldset class="quiz"><legend>${s.quiz[0]}</legend>
 ${s.quiz[1].map((o,i)=>`<button data-option="${i}">${o}</button>`).join('')}<div role="status" id="answer"></div></fieldset>
 <h2>Kilder</h2>${sources(b,s.text.map(([,r])=>r).join(' '))}
 </div>
 <aside class="photo"><a aria-label="${s.label}" class="print ${b.tone} ${s.cover}" href="${modelPath(b,s.part,s.inside)}"><img src="${art(s.cover)}" alt="${b.title} · ${s.kind}"></a>
 <div class="caption"><span>${b.short} · Modelstudie</span>${modelButton(b,s.part,'Se i 3D',s.inside,'read')}</div></aside>
 </article>${features(other,'Flere fortællinger')}`
 main.querySelector('.quiz').onclick=ev=>{
  const button=ev.target.closest('button')
  if(!button)return
  const correct=+button.dataset.option===s.quiz[2]
  for(const opt of main.querySelectorAll('[data-option]')){opt.removeAttribute('class');opt.removeAttribute('aria-pressed')}
  button.className=correct?'yes':'no'
  button.setAttribute('aria-pressed','true')
  $('answer').textContent=correct?'Rigtigt. '+s.quiz[3]:'Prøv igen. Du kan finde svaret i teksten ovenfor.'
 }
}
function guide(b,section){
 return b.parts.filter(p=>p.group===section).map(p=>`<details id="del-${p.key}"><summary>${p.name}${icon('plus')}</summary><div>
 <p class="highlight">${p.fact}</p><h4>${p.lead}</h4><p>${p.note}</p>
 <div class="actions">${modelButton(b,p.key,'Se i 3D',p.group===4,'read')}${b.places.includes(p.key)?modelButton(b,p.key,'Se fra stedet',true,'read'):''}</div>
 ${sources(b,p.sources.join(' '))}</div></details>`).join('')
}
function building(b,part){
 main.innerHTML=`${crumb('Bygninger','bygninger')}${b.title}</nav>
 <section class="record">
 <div><div class="eyebrow">${b.city} · ${b.style}</div><h1>${b.title}</h1><p class="standfirst">${b.intro}</p>
 <dl><dt>${b.role||(b.architects.includes(' og ')?'Arkitekter':'Arkitekt')}</dt><dd>${b.architects}</dd><dt>${b.yearNote}</dt><dd>${b.year}</dd><dt>${b.id==='rubjerg'?'Sted':'Adresse'}</dt><dd>${b.address}</dd></dl>
 <div class="actions">${modelButton(b)}${modelButton(b,'tur','Tag på rundvisning',false,'read')}${b.places.length?modelButton(b,'loeft','Se snit',false,'read'):''}</div>
 </div>
 <a class="recordart ${b.tone}" href="${modelPath(b,'dele')}" aria-label="Se ${b.title} skilt ad"><img alt="${b.title} adskilt i 3D" src="${art('dele-'+b.id)}"></a>
 </section>
 <section class="history"><div class="copy"><h2>${b.lead}</h2>
 ${b.paragraphs.map(([text])=>`<p>${text}</p>`).join('')}
 <h3>Læs videre</h3>${sources(b,b.paragraphs.map(([,r])=>r).join(' '))}</div>
 <div class="timeline"><h2>År for år</h2>${b.years.map(([year,text,r,key])=>`<div class="event"><time>${year}</time><div><p>${text}</p><div class="eventlinks">${modelButton(b,key,'Se i 3D',false,'read')}${link(b,r.split(' ')[0])}</div></div></div>`).join('')}</div></section>
 <section class="lookup"><div><h2>Bygningens dele</h2><p class="lead">Læs om de enkelte dele, eller se dem på nært hold i modellen.</p></div>
 <div class="chapters">${b.sections.map((s,i)=>`<section><h3>${s}</h3>${guide(b,i)}</section>`).join('')}</div></section>
 <section class="documentation"><div><h2>Fra tegning til model</h2><p>${b.limitations}</p><p>${b.mapcheck} Målet viser, hvor stor en del af det samlede omrids der er fælles. Kortet er også brugt som tegnegrundlag. Tallet siger ikke noget om nøjagtigheden i højden eller i de enkelte detaljer.</p><button class="primary" data-plan="${b.id}">${icon("map")}Sammenlign omrids</button></div>
 <div><h3>Tegninger og data</h3>${sources(b,b.maprefs)}<details class="allrefs"><summary>Alle kilder til ${b.short}${icon('plus')}</summary>${sources(b,Object.keys(b.links).join(' '))}</details></div></section>
 ${features(b.stories.slice(0,3).map(s=>[b,s]),'Fortællinger fra '+b.short)}`
 if(part&&b.parts.some(p=>p.key===part)){
  const el=$('del-'+part);el.open=true
  requestAnimationFrame(()=>{el.scrollIntoView({block:'center'});el.querySelector('summary').focus({preventScroll:true})})
 }
}
function about(){
 main.innerHTML=`<section class="intro">${heading('Om samlingen','Bygningsatlas er en samling af dansk arkitektur, du kan tage fra hinanden.')}</section>
 <section class="essay about"><div class="copy">
 <h2>Et hus ad gangen</h2><p>Hvorfor er der tre kroner på Christiansborg? Hvorfor fik Aarhus Rådhus et tårn, når det ikke var med på den første tegning? Vi begynder med en bygning og de spørgsmål, man får lyst til at stille, når man ser nærmere på den.</p>
 <p>Samlingen vokser med historisk interessante og arkitektonisk bemærkelsesværdige bygninger fra hele Danmark. Du kan åbne hver model, dreje den og skille den ad. I udvalgte rum kan du se dig omkring fra faste ståsteder.</p>
 <h2>Hvad bygger modellerne på?</h2>
 <p>Offentliggjorte grundplaner, opstalter, fotos og lokalhistoriske kilder hjælper med at fastlægge form og funktion. Kortdata og højdemodeller giver mål. Hver bygning er tegnet i SolidCraft i målestok 1:1000 og vist med Three.js.</p>
 <p>En tegning kan vise et tidligt forslag, og et foto kan være fra før en ombygning. Derfor står der ved hver bygning, hvad der er målt, hvad der er tolket, og hvilke rum man kan besøge. Indretning, kunst og beplantning er forenklet.</p>
 <h2>Find dokumentationen</h2>
 <p>Vælg <strong>Historie og kilder</strong> på et bygningskort. Her finder du tidslinjen, opslag om de enkelte dele og de tegninger, der ligger til grund for modellen. Alt kan læses uden 3D.</p>
 <ul class="sources">${houses.map(b=>`<li><a href="#bygning/${b.id}">${b.title} · Historie og kilder</a></li>`).join('')}</ul>
 <h2>Kort og ophav</h2><p>Markørerne viser byer. De samler bygninger med samme bynavn. Stederne er fastlagt med danske-data fra Danmarks Adresseregister og GeoDanmarks bygningsomrids. Danmarkskortet er en forenkling af Natural Earths landegrænser. Omrids, højdedata og ortofoto er bearbejdet fra GeoDanmark og Klimadatastyrelsen. Christiansborg bygger desuden på Københavns Kommunes bymodel fra 2013.</p>
 <ul class="sources"><li><a href="https://datafordeler.dk/dataoversigt/danmarks-adresseregister-dar/dar-graphql/">DAR · Danmarks Adresseregister</a></li><li><a href="https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/">Natural Earth · Admin 0</a></li><li><a href="https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/">GeoDanmark Vektor</a></li><li><a href="https://www.opendata.dk/city-of-copenhagen/kobenhavn-3d-bymodel">Københavns Kommune · Bydata</a></li><li><a href="https://creativecommons.org/licenses/by/4.0/deed.da">CC BY 4.0</a></li></ul></div>
 <aside class="photo"><a class="print sage" href="#model/aarhus-raadhus/trappe/inde"><img src="${art('trappe')}" alt="Inde i den runde trappe på Aarhus Rådhus"></a><div class="caption">Trafikhallen i Aarhus Rådhus</div></aside></section>`
}
const fold=s=>s.toLocaleLowerCase('da-DK').replaceAll('å','aa').replaceAll('ø','oe').replaceAll('æ','ae').normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim()
const records=houses.flatMap(b=>[
 [b.title,b.city+' · '+b.year,'#bygning/'+b.id,b.style+' '+b.architects+' '+(b.id==='rundetaarn'?'Rundetårn ':'')+b.address+' '+b.intro,'book'],
 [b.title+' i 3D','Interaktiv model',modelPath(b),b.city+' '+b.style+' '+b.architects,'cube'],
 ...b.stories.map(s=>[s.title,b.short+' · Fortælling','#fortaelling/'+s.id,s.kind+' '+s.lead+' '+s.text.map(p=>p[0]).join(' '),'book']),
 ...b.parts.map(p=>[p.name,b.short+' · '+b.sections[p.group],modelPath(b,p.key,p.group===4),p.fact+' '+p.lead+' '+p.note,p.group===4?'room':'cube'])
])
const dialog=$('search'),query=$('query')
function search(){
 const term=fold(query.value), tokens=term.split(/\s+/)
 const rows=term?records.map(([title,group,href,tags,shape])=>{
  const head=fold(title),meta=fold(group),body=fold(tags)
  const score=tokens.map(t=>head.includes(t)?10:meta.includes(t)?3:body.includes(t)?1:0)
  return [title,group,href,tags,shape,score.includes(0)?0:score.reduce((a,b)=>a+b,0)]
 }).filter(row=>row[5]).sort((a,b)=>b[5]-a[5]):records.filter(r=>r[2].startsWith('#bygning/'))
 $('found').textContent=term?rows.length+(rows.length===1?' resultat':' resultater'):'Bygninger'
 $('hits').innerHTML=rows.length?rows.map(([t,g,h,,i])=>`<a href="${h}">${icon(i)}<span>${t}<small>${g}</small></span></a>`).join(''):'<p>Ingen match. Prøv et bynavn, en arkitekt eller en detalje som ur eller kuppel.</p>'
 $('hits').scrollTop=0
}
function showSearch(){
 if(!dialog.open){menu(false);query.value='';search();dialog.showModal();query.focus()}
}
query.oninput=search
query.onkeydown=ev=>{
 const a=$('hits').querySelector('a')
 if(ev.key==='Enter'&&a){ev.preventDefault();a.click()}
 if(ev.key==='ArrowDown'&&a){ev.preventDefault();a.focus()}
}
$('hits').onkeydown=ev=>{
 if(['ArrowDown','ArrowUp'].includes(ev.key)){
  ev.preventDefault()
  const t=ev.key==='ArrowDown'?ev.target.nextElementSibling:ev.target.previousElementSibling||query
  t?.focus()
 }
}
document.querySelectorAll('.searchbutton').forEach(button=>button.onclick=showSearch)
$('cancel').onclick=()=>dialog.close()
dialog.onclick=e=>{if(e.target===dialog)dialog.close()}
function menu(open){
 $('mainnav').classList.toggle('open',open)
 $('menu').setAttribute('aria-expanded',String(open))
 $('menu').innerHTML=icon(open?'close':'menu')
}
$('menu').onclick=()=>menu(!$('mainnav').classList.contains('open'))
document.addEventListener('keydown',e=>{
 if(!$('viewer').hidden||dialog.open||$('plan').open)return
 if(e.key==='Escape'){menu(false);$('menu').focus()}
 if(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&!e.altKey){e.preventDefault();showSearch()}
})
let frame=null,activeBuilding,activeTarget
function openModel(b,key,inside){
 const host=$('viewer')
 document.body.classList.add('fullscreen')
 $('site').hidden=true
 host.hidden=false
 activeTarget={type:'atlas:show',key,room:inside}
 activeBuilding=b
 const iframe=document.createElement('iframe')
 iframe.title=b.title+' i 3D'
 frame=iframe
 if(window.MODELS)iframe.srcdoc=window.MODELS[b.id]
 else iframe.src='models/'+b.id+'.html'
 host.replaceChildren(iframe)
 iframe.focus()
}
function leaveModel(){
 if(history.state?.returnPage)history.back()
 else navigate('#bygninger',true)
}
window.addEventListener('message',ev=>{
 if(!frame||ev.source!==frame.contentWindow)return
 if(ev.data?.type==='atlas:ready')frame.contentWindow.postMessage(activeTarget,'*')
 if(ev.data?.type==='atlas:close')leaveModel()
 if(ev.data?.type==='atlas:error'){
  const b=activeBuilding
  $('viewer').innerHTML=`<div class="fallback"><h1>${b.title}</h1><p>Denne browser kunne ikke åbne WebGL 2. Du kan stadig læse historien, se billeder og udforske delene.</p><div class="actions"><a class="primary" href="#bygning/${b.id}">Historie og kilder</a><a href="#bygninger">Alle bygninger</a></div></div>`
 }
})
let lastRoute
function route(restore=false){
 if(dialog.open)dialog.close()
 if($('plan').open)$('plan').close()
 menu(false)
 const addr=location.hash||'#bygninger'
 lastRoute=addr
 const [type,id,sub,inside]=addr.slice(1).split('/')
 const b=getHouse(id)
 if(type==='model'&&b){
  document.title=b.title+' i 3D · Bygningsatlas'
  openModel(b,sub,inside==='inde');return
 }
 frame=null
 document.body.classList.remove('fullscreen')
 $('viewer').replaceChildren()
 $('viewer').hidden=true
 $('site').hidden=false
 let tab='bygninger'
 if(type==='bygning'&&b)building(b,sub)
 else if(type==='fortaellinger'){tab='fortaellinger';storyIndex(id)}
 else if(type==='fortaelling'&&storyById(id)){tab='fortaellinger';article(...storyById(id))}
 else if(type==='om'){tab='om';about()}
 else gallery(type)
 for(const anchor of $('mainnav').children){
  if(anchor.hash==='#'+tab)anchor.setAttribute('aria-current','page')
  else anchor.removeAttribute('aria-current')
 }
 document.title=main.querySelector('h1').textContent+' · Bygningsatlas'
 if(restore&&history.state?.atlas){
  for(const key of history.state.parts||[]){
   const d=$(key)
   if(d)d.open=true
  }
  for(const id of history.state.separated||[]){
   const c=main.querySelector('[data-house="'+id+'"] .apart')
   if(c)toggleBuilding(c)
  }
  window.scrollTo(0,history.state.top||0)
  const focus=history.state.focus
  if(focus)Array.from(main.querySelectorAll('a')).find(a=>a.hash===focus)?.focus({preventScroll:true})
 }else{
  window.scrollTo(0,0)
  main.focus({preventScroll:true})
 }
}
function navigate(hash,replace=false){
 if(hash==='#indhold'){main.focus();return}
 if(!$('viewer').hidden&&hash===lastRoute)return
 if(!$('site').hidden){
  history.replaceState({atlas:true,top:window.scrollY,focus:hash,parts:[...main.querySelectorAll('details[open]')].map(e=>e.id),separated:[...main.querySelectorAll('.separated')].map(e=>e.dataset.house)},'')
 }
 if(hash===lastRoute)replace=true
 history[replace?'replaceState':'pushState']({atlas:true,returnPage:hash.startsWith('#model/')&&!replace},'',hash)
 route()
}
document.addEventListener('click',ev=>{
 const target=ev.target
 if(!target.closest('.mast'))menu(false)
 const showPlan=target.closest('[data-plan]')
 if(showPlan){
  const key=showPlan.dataset.plan
  const chart=$('plan').querySelector('img')
  chart.alt='GeoDanmarks omrids og 3D-modellen af '+getHouse(key).title+' lagt oven på hinanden'
  chart.src=window.STILLS?.['plan-'+key]||'assets/plan-'+key+'.png'
  $('plan').showModal()
  $('plan').scrollTop=0
  return
 }
 if(target===$('plan'))$('plan').close()
 const split=target.closest('.apart')
 if(split){toggleBuilding(split);return}
 const a=target.closest('a[href^="#"]')
 if(a&&!ev.defaultPrevented&&ev.button===0&&!ev.ctrlKey&&!ev.metaKey&&!ev.shiftKey&&!ev.altKey){
  ev.preventDefault()
  navigate(a.getAttribute('href'))
 }
})
history.scrollRestoration='manual'
window.onpopstate=()=>route(true)
window.onhashchange=()=>{if((location.hash||'#bygninger')!==lastRoute)route()}
route(!!history.state?.atlas)
