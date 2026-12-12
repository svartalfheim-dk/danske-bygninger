import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {createScene,stats} from './scene.js'
import {info,links,sections,route} from './guide.js'
const $=id=>document.getElementById(id)
const svg=id=>'<svg aria-hidden="true"><use href="#i-'+id+'"/></svg>'
const canvas=$('model'),panel=$('panel'),modal=$('modal'),stage=$('stage'),ids=Object.keys(info),outside=ids.filter(k=>info[k].group!==4)
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches
const V=(...v)=>new T.Vector3(...v)
const clamp=(x,a,b)=>Math.max(a,Math.min(x,b))
const rad=Math.PI/180
const num=n=>(n+1+'').padStart(2,'0')
const source=id=>'<a href="'+links[id][1]+'" target="_blank" rel="noopener noreferrer">'+links[id][0]+svg('up')+'</a>'
let state
try{state=createScene(canvas)}catch(e){$('loading').textContent='3D-visningen kræver WebGL 2. Prøv en browser med grafikacceleration.';throw e}
const {camera,scene,renderer,meshes,light}=state
const controls=new OrbitControls(camera,canvas)
controls.zoomToCursor=true;controls.screenSpacePanning=true;controls.enableDamping=false
controls.maxDistance=3700;controls.minDistance=2;controls.rotateSpeed=.69
const ray=new T.Raycaster(),sight=new T.Raycaster()
function obscured(key,target){
 const delta=target.clone().sub(camera.position)
 sight.far=delta.length()-.15
 sight.set(camera.position,delta.normalize())
 for(const id of outside){
  if(id===key||!meshes[id].visible||(id==='kuppel'&&key==='kirke'))continue
  if(sight.intersectObject(meshes[id],false).length)return true
 }
 return false
}
let stop=-1
let focus='',solo='',panelMode='',hover='',labels=true,e=0,w=0,h=0,flight=null,ready=false,dirty=false,inside=false,yaw=0,pitch=0
let start=null,moved=false,down=false
function overview(){return w<h*.8?[0,52]:w<h*1.16?[-24,41]:[-50,31]}
let view=overview()
const presets={'Overblik':[-50,31],'Fra Ridebanen':[0,14],'Fra Slotspladsen':[180,12],'Fra Slotskirken':[-90,18],'Fra Rigsdagsgården':[90,18],'Lodret oppefra':[0,89.98]}
const pins={}
const anchors={taarn:[0,0,74],kirke:[-113,-2,31],nord:[-48,-40,37],syd:[48,-50,37],bane:[0,-171,0],bro:[0,-268,1],teater:[73,-169,25],ridehus:[-72,-162,25],kongeport:[0,19,37],gaard:[0,-49,0],plads:[0,60,8],buenord:[-68,-229,12],buesyd:[68,-229,12]}
for(const key of outside){
 const b=document.createElement('button');b.className='pin';b.textContent=stats[key].name
 b.hidden=true;b.onclick=()=>select(key);b.onmouseenter=()=>highlight(key);b.onmouseleave=()=>highlight('')
 $('pins').append(b);pins[key]=b
}
function locate(f){
 for(const [key,m] of Object.entries(meshes)){
  m.visible=solo?(key===solo||(solo==='kirke'&&stop>=0&&key==='kuppel')||(inside&&key===(solo==='ridder'?'ridderluk':'salluk'))):!!info[key]&&info[key].group!==4||key==='sokkel'
  if(key==='sokkel'){
   m.material.opacity=clamp(1.05-f*1.78,0,1)
   m.visible=!solo&&m.material.opacity>0
   m.castShadow=f<.32
  }
  m.position.copy(m.userData.delta).multiplyScalar(solo?0:f)
 }
 light(solo,f)
}
function updateLabels(){
 const narrow=w<650,used=[],show=labels&&!solo&&!inside&&panelMode!=='list'&&h>280
 const wanted=show&&!focus?[...new Set(['taarn','kirke','bro','syd',...(e>.34?['nord','teater','ridehus','kongeport','bane','buenord','buesyd']:[]),...(narrow?[]:['ridehus'])])]:[]
 for(const [key,p] of Object.entries(pins))if(!wanted.includes(key))p.hidden=true
 if(wanted.length)scene.updateMatrixWorld()
 for(const key of wanted){
   const b=pins[key];if(!b)continue
   const m=meshes[key]
   const target=(anchors[key]?V(...anchors[key]):m.geometry.boundingBox.getCenter(V())).add(m.position)
   if(key==='kirke')target.z-=e*7
   const v=target.clone().project(camera)
   const dx=key==='taarn'?(narrow?53:79):key==='kirke'&&!narrow?e*81:0,x=(v.x+1)*w/2+dx,y=(1-v.y)*h/2
   const len=key==='taarn'?narrow?12:22:key==='bro'?narrow?19:29:narrow?22:34
   const bw=stats[key].name.length*(narrow?6.6:7.7)+(narrow?20:25)
   const rect=[x-bw*.5,y-len-(narrow?25:32),x+bw*.5,y]
   const off=rect[0]<6||rect[2]>w-6||rect[1]<7||y>h-(narrow?68:90)||v.z>1||v.z< -1||
    (rect[1]<(narrow?73:107)&&(rect[0]<(narrow?237:385)||rect[2]>w-(narrow?137:219)))||
    (y>h-235&&rect[2]>w-75)||used.some(([l,t,r,d])=>rect[0]<r+9&&rect[2]>l-9&&rect[1]<d+4&&rect[3]>t-4)
   b.hidden=off||obscured(key,target)
   if(!b.hidden){
     b.style.setProperty('--shift',dx+'px');b.style.setProperty('--slant',Math.hypot(len,dx)+'px');b.style.setProperty('--angle',Math.atan2(dx,len)+'rad');b.style.left=x+'px';b.style.top=y+'px';b.style.setProperty('--length',len+'px')
     b.classList.toggle('chosen',key===focus);used.push(rect)
   }
 }
}
function draw(){
 if(dirty)return;dirty=true
 requestAnimationFrame(()=>{dirty=false;camera.updateMatrixWorld();updateLabels();renderer.render(scene,camera)})
}
function tint(){
 for(const [key,m] of Object.entries(meshes)){
   const active=!solo&&key===focus, hit=key===hover&&!solo
   m.material.emissive.setHex(active?0x473222:hit?0x372917:0)
   m.material.color.setHex(active?0xffefcf:0xffffff)
 }
 draw()
}
function highlight(key){
 if(hover===key)return
 hover=key;canvas.style.cursor=hover&&!solo?'pointer':'grab';tint()
}
function dir(a,b){return V(Math.sin(a)*Math.cos(b),-Math.cos(a)*Math.cos(b),Math.sin(b))}
function direction(){return camera.position.clone().sub(controls.target).normalize()}
function resize(){
 let nw=stage.clientWidth,nh=stage.clientHeight
 if(nw===w&&nh===h)return
 w=nw;h=nh
 renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix()
 if(ready){flight=null;if(inside)look();else fit(!focus&&!panelMode?dir(...overview().map(a=>a*rad)):direction(),0)}
}
function bounds(key,shift){
 const m=meshes[key],box=m.geometry.boundingBox.clone()
 return box.translate(m.userData.delta.clone().multiplyScalar(solo?0:shift))
}
function frame(d,amount=e,selected=focus){
 const keys=solo?(solo==='kirke'&&stop>=0?[solo,'kuppel']:[solo]):[...outside,...(amount<.58?['sokkel']:[])]
 const right=V().crossVectors(d,camera.up).normalize(),up=V().crossVectors(right,d).normalize()
 const pts=[]
 for(const key of keys){
  const box=bounds(key,amount)
  if(key==='sokkel'||key==='plads'||key==='bane'||key.startsWith('bue')||key==='kuppel'){
   const v=meshes[key].geometry.attributes.position
   for(let i=0;i<v.count;i+=8)pts.push(V().fromBufferAttribute(v,i).addScaledVector(meshes[key].userData.delta,solo?0:amount))
  }else{
   for(let j=0;j<8;j++)pts.push(V(j&1?box.max.x:box.min.x,j&2?box.max.y:box.min.y,j&4?box.max.z:box.min.z))
  }
 }
 const yTop=h<500?61:w<650?84:92,yBot=h<500?78:w<650?88:106
 const rx=(w-(w<650?34:124))/w,ry=Math.max(.47,(h-yTop-yBot)/h),tan=Math.tan(camera.fov*rad/2)
 const p=pts.map(p=>[p.dot(right),p.dot(up),p.dot(d)])
 const z=(Math.min(...p.map(v=>v[2]))+Math.max(...p.map(v=>v[2])))*.5
 const ax=tan*camera.aspect*rx, ay=tan*ry
 const ext=(j,a)=>[Math.min(...p.map(v=>v[j]-a*(v[2]-z))),Math.max(...p.map(v=>v[j]+a*(v[2]-z)))]
 const [x0,x1]=ext(0,ax),[y0,y1]=ext(1,ay)
 let dist=Math.max((x1-x0)/(2*ax),(y1-y0)/(2*ay))
 const c=right.multiplyScalar((x0+x1)/2).addScaledVector(up,(y0+y1)/2+(yTop-yBot)*tan*dist/h).addScaledVector(d,z)
 if(selected&&!solo&&info[selected]?.group!==4){
  const b=bounds(selected,amount),ext=b.getSize(V()),mid=b.getCenter(V())
  const midDist=Math.max(65,ext.length()*1.08)/(2*tan*Math.min(camera.aspect*rx,ry))
  dist=Math.min(dist,Math.max(midDist,dist*.31))
  c.copy(mid)
 }
 return {dist,c,d}
}
function setCamera(d,c,dist){
 controls.target.copy(c);camera.position.copy(c).addScaledVector(d,dist)
 camera.near=Math.max(.045,dist/430);camera.far=Math.max(1700,dist+1280);camera.updateProjectionMatrix()
 controls.update();draw()
}
function fit(d=dir(view[0]*rad,view[1]*rad),ms=600,amount=e,selected=focus){
 if(inside)return
 const dest=frame(d,amount,selected)
 const src={c:controls.target.clone(),d:direction(),dist:controls.getDistance()}
 const init=e,at=performance.now(),token=flight={}
 const spin=new T.Quaternion().setFromUnitVectors(src.d,d)
 function step(now){
  if(token!==flight)return
  let t=ms&&!reduce?clamp((now-at)/ms,0,1):1
  t=t*t*(3-2*t)
  if(init!==amount){e=init+(amount-init)*t;locate(e);syncSlider()}
  setCamera(src.d.clone().applyQuaternion(new T.Quaternion().slerp(spin,t)),src.c.clone().lerp(dest.c,t),src.dist*(1-t)+dest.dist*t)
  if(t<1)requestAnimationFrame(step)
  else flight=null
 }
 step(at)
}
function syncSlider(){
 const n=Math.round(e*100)
 $('split').value=n;$('split').style.setProperty('--v',n+'%')
 const label=e>.5?'Saml':'Skil ad'
 if($('explode').textContent!==label)$('explode').innerHTML=svg(e>.5?'box':'stack')+'<span>'+label+'</span>'
}
function hideCamera(){ $('cameras').hidden=true;$('views').setAttribute('aria-expanded','false') }
function clearHover(){highlight('');$('hover').hidden=true}
function change(){
 flight=null;clearHover();hideCamera()
 document.body.classList.toggle('show',!!panelMode);document.body.classList.toggle('index',panelMode==='list')
 document.body.classList.toggle('alone',!!solo);document.body.classList.toggle('inside',inside)
 $('return').hidden=!solo;panel.hidden=!panelMode
 $('browse').setAttribute('aria-expanded',String(panelMode==='list'))
 controls.enabled=!inside
 controls.maxPolarAngle=solo?Math.PI-.015:Math.PI*.514
 controls.minDistance=solo?.95:4
 controls.zoomToCursor=true
 camera.fov=inside?71:22
 camera.updateProjectionMatrix()
 locate(e);tint();resize()
}
function stopInside(){inside=false;camera.fov=22;camera.updateProjectionMatrix();controls.enabled=true}
function home(animate=true){
 stopInside();stop=-1;focus='';solo='';panelMode='';view=overview();change();fit(undefined,animate?610:0,0)
}
function closePanel(){
 if(panelMode==='list'&&focus){panelMode='info';details();change();if(inside)look();else fit(direction(),360);return}
 const d=direction();const was=solo
 stopInside();stop=-1;focus='';solo='';panelMode='';change()
 fit(was?dir(...overview().map(a=>a*rad)):d,480)
}
function index(){
 if(panelMode==='list'){closePanel();return}
 panelMode='list'
 panel.innerHTML='<div class="nav"><strong>Udforsk slottet</strong><button class="round" data-act="close" aria-label="Luk oversigten">'+svg('close')+'</button></div><div class="scroll list"><button data-act="tour" class="tour-start">'+svg('door')+'<span><small>Rundvisning · 7 stop</small>Tre slotte på én tur</span>'+svg('arr')+'</button>'+
 sections.map((s,g)=>'<div class="cap">'+s+'</div>'+ids.filter(k=>info[k].group===g).map(k=>'<button data-part="'+k+'" class="'+(k===focus?'sel':'')+'"><small>'+num(ids.indexOf(k))+'</small><span>'+stats[k].name+'</span>'+svg(g===4?'door':'arr')+'</button>').join('')).join('')+'</div>'
 change()
}
function details(){
 const key=focus,o=info[key],isRoom=o.group===4,walk=stop>=0?route[stop]:null
 const btn=(act,icon,txt,cl='primary')=>'<button class="'+cl+'" data-act="'+act+'">'+svg(icon)+txt+'</button>'
 const more=isRoom?btn('enter',inside?'box':'eye',inside?'Se ovenfra':'Stå i salen')+btn('parent','arr','Tilbage til fløjen','pill back'):btn('isolate',solo?'box':'focus',solo?'Vis i anlægget':'Se delen alene')+(o.room?btn(o.room,'door','Se '+stats[o.room].name,'pill'):'')
 const foot=walk?btn('prev','arr',stop?'Forrige':'Alle dele','prev')+'<span>Stop '+(stop+1)+' / '+route.length+'</span><button data-act="next">'+(stop===route.length-1?'Afslut tur':'Næste')+' '+svg('arr')+'</button>':btn('prev','arr','Forrige','prev')+'<span>'+num(ids.indexOf(key))+' / '+ids.length+'</span><button data-act="next">Næste '+svg('arr')+'</button>'
 const refs=walk?walk[3].split(' '):o.sources
 panel.innerHTML='<div class="nav">'+btn('index','list','Alle dele','backlist')+'<button class="round" data-act="close" aria-label="Luk">'+svg('close')+'</button></div>'+
 '<div class="scroll"><div class="cap">'+(walk?walk[1]:isRoom?'Rumstudie · illustreret':sections[o.group])+'</div><h1>'+stats[key].name+'</h1><div class="fact">'+o.fact+'</div><div class="btns">'+more+'</div><h3>'+(walk?'Tre slotte på én tur':o.lead)+'</h3><p>'+(walk?walk[2]:o.note)+'</p>'+(walk&&isRoom?'<p>Rummet er vist som et selvstændigt, forenklet rumstudie.</p>':'')+(inside?'<p>Træk for at se dig omkring. Rul for at ændre synsfeltet.</p>':'')+'<div class="rule"></div><div class="cap">Læs videre</div><div class="sources">'+refs.map(source).join('')+'</div></div>'+
 '<div class="bottom">'+foot+'</div>'
}
function tour(n){
 if(n<0){stop=-1;index();return}
 if(n>=route.length){home();return}
 select(route[n][0],true,n)
}
function select(key,isolate=false,walk=-1){
 if(!info[key])return
 const before=solo,wasInside=inside
 stopInside();stop=walk;focus=key;solo=isolate||info[key].group===4?key:'';panelMode='info';details()
 const old=direction()
 change()
 const pref={ridder:[-21,56],salen:[-17,35],kirke:[143,23],kongeport:[164,20],taarn:[-26,15],bro:[-77,16],pavsyd:[28,14],pavnord:[-28,14],nord:[19,30],syd:[-26,30],ridehus:[74,19],teater:[-72,19],plads:[154,27]}
 const angle=pref[key]||[-48,32]
 let d=solo||wasInside||before?dir(angle[0]*rad,angle[1]*rad):old
 if(!solo&&!before&&['taarn','nord','syd','kirke','kongeport'].includes(key)&&e<.3)d=dir(angle[0]*rad,angle[1]*rad)
 fit(d,solo||before?0:580)
}
function look(){
 camera.lookAt(camera.position.clone().sub(dir(yaw,-pitch)))
 camera.updateProjectionMatrix();draw()
}
function enter(){
 if(inside){select(focus,true,stop);return}
 inside=true;details();change()
 camera.near=.04;camera.far=150;camera.fov=72
 if(focus==='ridder'){camera.position.set(-16.9,-1.7,1.71);yaw=-81*rad;pitch=11*rad}
 else{camera.position.set(0,-6.76,1.82);yaw=0;pitch=10*rad}
 look()
}
panel.addEventListener('click',ev=>{
 const el=ev.target.closest('button');if(!el)return
 const a=el.dataset.act,k=el.dataset.part
 if(k)select(k)
 else if(a==='close')closePanel()
 else if(a==='tour')tour(0)
 else if(stop!==-1&&(a==='next'||a==='prev'))tour(stop+(a==='next'?1:-1))
 else if(a==='index')index()
 else if(a==='isolate')select(focus,!solo,stop)
 else if(a==='enter')enter()
 else if(a==='parent')select(focus==='ridder'?'nord':'syd')
 else if(info[a])select(a,true)
 else if(a==='prev'||a==='next')select(ids[(ids.indexOf(focus)+(a==='prev'?-1:1)+ids.length)%ids.length],!!solo&&info[focus].group!==4)
})
function zoom(f){
 flight=null
 if(inside){camera.fov=clamp(camera.fov*f,23,96);look();return}
 setCamera(direction(),controls.target,clamp(controls.getDistance()*f,controls.minDistance,controls.maxDistance))
}
function spread(f,smooth){
 if(solo){stopInside();solo=''}
 if(panelMode){stop=-1;panelMode='';focus='';change()}
 hideCamera();clearHover()
 if(smooth){
  let d=direction()
  const overviewDir=dir(...overview().map(a=>a*rad)),openDir=w>h*1.16?dir(-54*rad,34*rad):overviewDir
  if(d.distanceTo(overviewDir)<.001||d.distanceTo(openDir)<.001)d=f>.5?openDir:overviewDir
  fit(d,970,f)
 }
 else {flight=null;e=f;syncSlider();locate(e);fit(direction(),0)}
}
$('explode').onclick=()=>spread(e>.5?0:1,true)
$('split').oninput=ev=>spread(Number(ev.target.value)/100,false)
$('plus').onclick=()=>zoom(.76);$('minus').onclick=()=>zoom(1/.76)
$('browse').onclick=index;$('brand').onclick=()=>home();$('return').onclick=()=>home()
$('reset').onclick=()=>{if(solo)select(solo,true,stop);else fit(dir(...overview().map(a=>a*rad)),610)}
$('labels').onclick=()=>{labels=!labels;$('labels').setAttribute('aria-pressed',String(labels));draw()}
for(const [title,angle] of Object.entries(presets)){
 const b=document.createElement('button');b.textContent=title
 b.onclick=()=>{hideCamera();view=title==='Overblik'?overview():angle;fit(dir(...view.map(x=>x*rad)),660)}
 $('cameras').append(b)
}
$('views').onclick=()=>{if(inside){select(focus,true,stop);return}$('cameras').hidden=!$('cameras').hidden;$('views').setAttribute('aria-expanded',String(!$('cameras').hidden))}
function dialog(content){
 modal.querySelector('article').innerHTML='<button class="round" aria-label="Luk" data-dismiss>'+svg('close')+'</button>'+content
 modal.showModal();modal.scrollTop=0
}
$('rooms').onclick=()=>dialog('<div class="cap">To rumstudier</div><h2>Indenfor</h2><p>Vælg en sal. Se den oppefra, eller stil dig på gulvet og kig rundt. Begge rum er fortolkninger ud fra fotografier og beskrivelser.</p>'+['salen','ridder'].map(k=>'<button class="room" data-room="'+k+'">'+stats[k].name+svg('arr')+'</button>').join(''))
$('about').onclick=()=>dialog('<div class="cap">Om modellen</div><h2>Tre slotte i ét</h2><p>Staldene og broen er fra det første Christiansborg. Kirken er fra det andet. Hovedslottet er det tredje. Skil anlægget ad, og vælg en del for at se, hvad den har overlevet.</p><h3>Sådan går du på opdagelse</h3><p>Træk for at dreje. Brug to fingre eller musehjulet til at zoome. Højre museknap flytter udsnittet. Piletasterne drejer, + og − zoomer. Tryk E for at skille ad og Esc for at gå tilbage.</p><h3>Sådan er modellen lavet</h3><p>SolidCraft, 1:1000. Modellen viser slottet, kirken, løngangene og Ridebaneanlægget frem til Marmorbroen. Tagprofiler og vægge er tegnet efter offentlige kortdata. Udsmykning, vinduesfag og terræn er forenklet. Rumstudierne er selvstændige. Der er ingen sammenhængende indvendig plan.</p><h3>Kilder og tegningsgrundlag</h3><p>Egen bearbejdning af Københavns Kommune, Bydata, 3D-bymodel 2013. Kontrolleret med GeoDanmark Vektor og Danmarks Højdemodel fra Klimadatastyrelsen, CC BY 4.0, via danske-data. Ortofoto og skråfoto fra 2025 har været visuelle referencer. De historiske tegninger viser også forslag, som aldrig blev bygget.</p><div class="sources">'+Object.keys(links).map(source).join('')+'</div>')
modal.onclick=ev=>{let b=ev.target.closest('button');if(ev.target===modal||b){modal.close();if(b?.dataset.room)select(b.dataset.room,true)}}
function pick(ev){
 const r=canvas.getBoundingClientRect()
 ray.setFromCamera({x:(ev.clientX-r.left)/w*2-1,y:-(ev.clientY-r.top)/h*2+1},camera)
 const hit=ray.intersectObjects(outside.filter(k=>meshes[k].visible).map(k=>meshes[k]),false)[0]
 return hit?.object.name||''
}
let lastHover=0,touches=0
canvas.addEventListener('pointerdown',ev=>{
 flight=null;hideCamera();clearHover();down=true;touches++
 moved=touches>1;start={x:ev.clientX,y:ev.clientY,a:yaw,b:pitch}
 if(inside)canvas.setPointerCapture(ev.pointerId)
})
canvas.addEventListener('pointermove',ev=>{
 if(down&&start){
  const u=ev.clientX-start.x,v=ev.clientY-start.y
  if(Math.hypot(u,v)>4)moved=true
  if(inside){yaw=start.a+u*.004;pitch=clamp(start.b+v*.004,-1.45,1.43);look()}
 }else if(!solo&&ev.pointerType==='mouse'&&performance.now()-lastHover>55){
  lastHover=performance.now()
  const key=pick(ev);highlight(key)
  const tip=$('hover');tip.hidden=!key||!pins[key].hidden
  if(!tip.hidden){tip.textContent=stats[key].name;tip.style.left=clamp(ev.clientX+16,4,w-tip.offsetWidth-6)+'px';tip.style.top=Math.max(ev.clientY-39,5)+'px'}
 }
})
function end(ev){
 touches=Math.max(0,touches-1)
 if(ev.type==='pointerup'&&down&&!moved&&!solo&&ev.button===0){
   const key=pick(ev)
   if(key)select(key)
   else if(panelMode)closePanel()
 }
 down=false;start=null
}
canvas.addEventListener('pointerup',end)
canvas.addEventListener('pointercancel',end)
canvas.addEventListener('pointerleave',clearHover)
canvas.addEventListener('wheel',ev=>{flight=null;clearHover();if(inside){ev.preventDefault();zoom(ev.deltaY>0?1.07:.93)}},{passive:false})
document.addEventListener('keydown',ev=>{
 if(modal.open||ev.target.nodeName==='INPUT'||ev.altKey||ev.ctrlKey||ev.metaKey)return
 let key=ev.key.toLowerCase()
 if(key==='escape'){if(!$('cameras').hidden)hideCamera();else if(inside)select(focus,true,stop);else if(solo&&info[focus].group!==4)select(focus,false,stop);else if(panelMode)closePanel();else home()}
 else if(key==='e'&&!solo)spread(e>.5?0:1,true)
 else if(key==='+'||key==='=')zoom(.82)
 else if(key==='-')zoom(1.22)
 else if(key==='home')home()
 else if(key.startsWith('arrow')){
   const u=key==='arrowright'?.13:key==='arrowleft'?-.13:0,v=key==='arrowup'?.09:key==='arrowdown'?-.09:0
   if(inside){yaw+=u;pitch=clamp(pitch+v,-1.45,1.45);look()}
   else {flight=null;const d=direction();setCamera(dir(Math.atan2(d.x,-d.y)+u,clamp(Math.asin(d.z)+v,solo?-1.55:-.04,1.569)),controls.target,controls.getDistance())}
 }else return
 ev.preventDefault()
})
controls.addEventListener('change',draw)
controls.addEventListener('start',()=>{flight=null;clearHover()})
new ResizeObserver(resize).observe(stage)
camera.position.set(-500,-600,560)
resize();ready=true;home(false);$('loading').hidden=true
// Read-only diagnostics let the test runner compare the interactive positions with CAD.
window.modelStatus=()=>({e,solo,focus,inside,flight:!!flight,panelMode,parts:Object.fromEntries(Object.entries(meshes).map(([id,m])=>[id,{visible:m.visible,offset:m.position.toArray(),center:bounds(id,e).getCenter(V()).project(camera).toArray()}])),distance:controls.getDistance(),eye:camera.position.toArray(),triangles:renderer.info.render.triangles})
