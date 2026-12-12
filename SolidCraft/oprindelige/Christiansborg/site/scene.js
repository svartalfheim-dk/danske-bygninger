import * as T from 'three'
import {inflateSync} from 'fflate'
import stats from './parts.json'
import palette from './farver.json'
import {info} from './guide.js'
export {stats}
const colors=Object.values(palette).map(v=>new T.Color('#'+v))
const vert='attribute vec3 surface; varying vec3 vSurface, vLocal, vNormalLocal;'
const frag=`
varying vec3 vSurface, vLocal, vNormalLocal;
float ruled(float x, float w) {
 float q=abs(fract(x+0.5)-0.5);
 float grad=max(.00001,fwidth(x));
 return (1.0-smoothstep(w-grad*.45,w+grad*.45,q))*clamp(.65/grad,0.,1.);
}
float rand2(vec2 xy){return fract(sin(dot(mod(xy,100.), vec2(12.9898,78.233)))*43758.5453);}
vec3 finishSurface(vec3 c) {
 int k=int(vSurface.x+0.5);
 vec3 p=vLocal;
 vec3 n=abs(vNormalLocal);
 vec2 uv=vSurface.yz;
 vec2 plane=n.z>.78?p.xy:vec2(n.x>n.y?p.y:p.x,p.z);
 float grain=rand2(floor(plane*12.));
 if(k==7){
    float edges=1.-smoothstep(.032,.065,min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y)));
    float bars=max(ruled(uv.x*2.,.036),ruled((uv.y-.64)*3.,.039));
    float glass=max(ruled(uv.x*6.,.029),ruled(uv.y*9.,.035));
    c*=.81+uv.y*.42+smoothstep(.65,.7,uv.y)*.15;
    c=mix(c,vec3(.83,.78,.62),max(max(edges,bars)*.91,glass*.61));
 }else if(k==0||k==1||k==5||k==6||k==2){
    vec2 grid=plane/vec2(k==0?1.38:2.5,k==0?.66:.85);
    grid.x+=mod(floor(grid.y),2.)*.5;
    float joint=max(ruled(grid.y,.019),ruled(grid.x,.01));
    float a=k==0||k==1?1.:.34;
    c*=1.+a*(.18*(rand2(floor(grid))-.5)-.28*joint+.12*(grain-.5));
    c*=.83+.17*smoothstep(0.,3.2,p.z);
 }else if(k==10||k==11||k==12||k==13||k==14){
    float u=n.x>n.y?p.y:p.x;
    float seam=ruled(u*1.28,.028);
    c*=1.025-.27*seam-.072*ruled(plane.y*.35,.016)+.091*(rand2(vec2(floor(u*1.28),0.))-.5);
 }else if(k==18||k==19||k==17){
    vec2 grid=plane*(k==19?.66:.22);
    c*=1.+.04*(grain-.5);
    if(k==19)c*=1.-.085*max(ruled(grid.x,.009),ruled(grid.y,.009));
    if(k==17)c*=1.+.058*sin(length(p.xy-vec2(0.,-184.))*.18);
 }else if(k==21){c*=.96+.12*grain;}
 else if(k==28) {
    vec2 cell=floor(uv*vec2(18.,21.));
    float t=rand2(cell+floor(p.xy));
    vec3 fill=t<.18?vec3(.47,.13,.06):t<.39?vec3(.06,.17,.22):t<.58?vec3(.68,.36,.1):t<.76?vec3(.19,.28,.18):vec3(.68,.25,.19);
    if(min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y))<.037)fill=vec3(.29,.067,.033);
    c=fill*(.86+.25*grain);
 }else if(k==30){
    c=mix(c,vec3(.3,.55,.42),.53*(1.-ruled(uv.y*14.,.3))*step(.5,rand2(floor(uv*vec2(10.,14.)))));
 }
 return c;
}`
function decode(bytes,{size:n,tri}) {
 const buf=inflateSync(bytes), view=new DataView(buf.buffer,buf.byteOffset,buf.byteLength)
 const pos=new Float32Array(n*3),norm=new Float32Array(n*3),rgb=new Float32Array(n*3),detail=new Float32Array(n*3),index=new Uint32Array(3*tri)
 let k=0
 for(let j=0;j<3;j++){
  let a=0
  for(let i=0;i<n;i++,k+=4) pos[i*3+j]=(a+=view.getInt32(k,true))*.0001
 }
 for(let j=0;j<3;j++)for(let i=0;i<n;i++,k+=2)norm[i*3+j]=view.getInt16(k,true)/32767
 for(let i=0;i<n;i++) {
   let id=buf[k+i]
   colors[id].toArray(rgb,i*3)
   detail[3*i]=id;detail[3*i+1]=buf[k+n+i]/255;detail[3*i+2]=buf[k+2*n+i]/255
 }
 k+=3*n
 let acc=0
 for(let i=0;i<index.length;i++,k+=4)index[i]=(acc+=view.getInt32(k,true))
 if(k!==buf.byteLength)throw new Error('Eksporten er ufuldstændig')
 const geo=new T.BufferGeometry()
 for(const [name,arr] of Object.entries({position:pos,normal:norm,color:rgb,surface:detail}))geo.setAttribute(name,new T.BufferAttribute(arr,3))
 geo.setIndex(new T.BufferAttribute(index,1));geo.computeBoundingBox();geo.computeBoundingSphere()
 return geo
}
export function createScene(canvas) {
 const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
 renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,2))
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap;renderer.shadowMap.autoUpdate=false
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(22,1,.1,5000)
 camera.up.set(0,0,1)
 const sun=new T.DirectionalLight(0xfff4e3,2.57)
 sun.castShadow=true;sun.shadow.mapSize.set(2048,2048)
 sun.shadow.bias=-.00016;sun.shadow.normalBias=.105;sun.shadow.radius=2.1
 scene.add(sun,sun.target)
 const sky=new T.HemisphereLight(0xfffaff,0xf7e5cd,1.81)
 sky.position.set(0,0,1)
 const bounce=new T.DirectionalLight(0xd3e5ff,.64);bounce.position.set(2,1,1)
 scene.add(sky,bounce)
 const meshes={}, raw=Uint8Array.from(atob(document.getElementById('data').textContent),c=>c.charCodeAt(0))
 let ptr=0
 for(const [key,meta] of Object.entries(stats)){
   const geo=decode(raw.subarray(ptr,ptr+meta.bytes),meta)
   ptr+=meta.bytes
   const mat=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
   mat.onBeforeCompile=shader=>{
     shader.vertexShader=vert+'\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vSurface=surface; vLocal=position;vNormalLocal=normal;')
     shader.fragmentShader=frag+'\n'+shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n diffuseColor.rgb=finishSurface(diffuseColor.rgb);')
   }
   if(key==="sokkel"){mat.transparent=true;mat.side=T.FrontSide}
   const mesh=new T.Mesh(geo,mat)
   mesh.castShadow=!key.endsWith("luk");mesh.receiveShadow=true;mesh.name=key;mesh.visible=!key.endsWith('luk')&&info[key]?.group!==4
   mesh.userData.delta=new T.Vector3(...(info[key]?.delta||[0,0,0]))
   meshes[key]=mesh;scene.add(mesh)
 }
 // Shadow receiver is solely a viewport effect, never exported or pickable.
 const shade=new T.Mesh(new T.PlaneGeometry(3000,3000),new T.ShadowMaterial({opacity:.113,transparent:true,depthWrite:false}))
 shade.receiveShadow=true;scene.add(shade)
 function light(alone,fraction){
   const b=alone?meshes[alone].geometry.boundingBox:null
   const c=b?b.getCenter(new T.Vector3()):new T.Vector3(-12,-106,12)
   const range=b?Math.max(14,b.getSize(new T.Vector3()).length()*.61):209+fraction*135
   sky.intensity=info[alone]?.group===4?2.36:1.60
   sun.position.set(-1.11,.095,1.48).multiplyScalar(range*1.77).add(c)
   sun.target.position.copy(c)
   const sc=sun.shadow.camera
   Object.assign(sc,{left:-range,right:range,top:range,bottom:-range,near:.1,far:range*6})
   sc.updateProjectionMatrix()
   sun.shadow.normalBias=range*.00032
   shade.visible=!alone
   shade.position.z=-4.17
   shade.material.opacity=.17*(1-.33*fraction)
   renderer.shadowMap.needsUpdate=true
 }
 return {renderer,scene,camera,meshes,light}
}
