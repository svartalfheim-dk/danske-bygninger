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
uniform float inRoom;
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
 if(k==7||k==33||k==44||k==46){
   float v=uv.y;float u=uv.x;
   float reflection=.64+v*.63+.36*smoothstep(.35,.76,v);
   float glare=smoothstep(.76,.97,u-.4*v);
   float shadow=smoothstep(.0,.11,u)*(1.-smoothstep(.85,1.,v));
   c=c*reflection*(.76+.24*shadow)+vec3(.039,.039,.037)*glare;
   if(k==7||k==33)c*=.72+.47*rand2(floor(plane/vec2(3.15,3.9)+vec2(.01,-.11)));
   if(k==44||k==46)c*=1.-.52*max(ruled(plane.x*.75,.013),ruled((plane.y+.3)*.255,.012));
 }else if(k==0||k==1||k==5||k==6||k==2){
    vec2 grid=plane/vec2(1.575,.978);
    float joint=max(ruled(grid.y,.012),ruled(grid.x,.008));
    float a=k==0||k==1?1.:.34;
    float veins=sin(plane.x*7.+plane.y*15.+sin(plane.y*14.-plane.x*3.)+3.*rand2(floor(grid)));
    c*=1.+a*(.176*(rand2(floor(grid))-.5)-.28*joint+.114*(grain-.5)+.028*veins);
    c*=.81+.19*smoothstep(0.,2.7,p.z);
 }else if(k==10||k==11||k==12||k==13||k==14){
    float u=n.x>n.y?p.y:p.x;
    float seam=ruled(u*1.48,.024);
    c*=1.025-.27*seam-.072*ruled(plane.y*.35,.016)+.091*(rand2(vec2(floor(u*1.48),0.))-.5);
 }else if(k==18||k==19||k==17){
    vec2 grid=plane*(k==19?.85:.22);
    c*=1.+.04*(grain-.5);
    if(k==19)c*=1.-.125*max(ruled(grid.x,.012),ruled(grid.y,.012));
 }else if(k==20||k==21){c*=.96+.12*grain;}
 else if(k==31){
    float mm=rand2(floor(uv*vec2(7.,11.)));
    c*=1.08+.27*(mm-.5)+.15*(grain-.5)-.07*ruled(uv.x*7.,.013);
 }else if(k==35||k==36){
   c=mix(c,vec3(.89,.945,1.),n.z>.5?.35:.64);
 }else if(k==37||k==25||k==26){
    vec2 st=plane/vec2(k==37?.83:.22,2.38);
    c*=1.+.12*sin(st.x*14.+sin(st.y*13.+st.x))+.23*(rand2(floor(st))-.5)-.21*ruled(st.x,.011);
 }else if(k==38){
    vec2 st=mat2(.707,.707,-.707,.707)*plane*2.9;
    vec2 planks=mod(floor(st.x)+floor(st.y),2.)<.5?st:st.yx;
    vec2 b=vec2(planks.x,planks.y*5.);
    c*=.88+.48*rand2(floor(b))-.25*max(ruled(b.x,.012),ruled(b.y,.032));
 }else if(k==39){
    vec2 g=mat2(.87,.49,-.49,.87)*(plane-vec2(44.7,25.9));
    float streets=max(ruled(g.x*.72,.033),ruled(g.y*.45,.022));
    float ring=ruled(length(g)*.21,.018);
    c=mix(c,vec3(.37,.16,.12),.51*step(.69,rand2(floor(g*vec2(.72,.45)))));
    c=mix(c,vec3(.79,.71,.55),.66*max(streets,ring));
 }else if(k==42){
    float dots=1.-smoothstep(.048,.061,length(fract(uv*vec2(8.,4.))-.5));
    float arc=ruled(length(uv-.5)*2.,.004);
    c=mix(c,vec3(.89,.64,.27),max(dots,arc));
 }
 if(inRoom>.5){
   float edge=min(min(abs(p.y-7.03),abs(p.y-26.01)),min(abs(p.x-.32),abs(p.x-54.05)));
   if(k==38){
      float glow=smoothstep(.03,1.,sin(p.x*.953));
      c*=.52+.22*glow+.2*smoothstep(0.,2.2,edge);
   }
   if(k==37||k==25||k==26)c*=.65+.19*smoothstep(2.,11.,p.z)+.065*sin(p.x*3.+p.y*2.);
   if(k==11||k==12)c=vec3(.87,.86,.82);
   if(k==36||k==35)c=vec3(1.38,1.6,1.82);
   if(k==44||k==46)c*=2.6;
   if(k==24)c*=1.24;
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
 const interior={value:0}
 const meshes={}, raw=Uint8Array.from(atob(document.getElementById('data').textContent),c=>c.charCodeAt(0))
 let ptr=0
 for(const [key,meta] of Object.entries(stats)){
   const geo=decode(raw.subarray(ptr,ptr+meta.bytes),meta)
   ptr+=meta.bytes
   const mat=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
   mat.onBeforeCompile=shader=>{
     shader.uniforms.inRoom=interior
     shader.vertexShader=vert+'\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vSurface=surface; vLocal=position;vNormalLocal=normal;')
     shader.fragmentShader=frag+'\n'+shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n diffuseColor.rgb=finishSurface(diffuseColor.rgb);')
   }
   if(key==="sokkel"){mat.transparent=true;mat.side=T.FrontSide}
   const mesh=new T.Mesh(geo,mat)
   mesh.castShadow=true;mesh.receiveShadow=true;mesh.name=key;mesh.visible=true
   mesh.userData.delta=new T.Vector3(...(info[key]?.delta||[0,0,0]))
   meshes[key]=mesh;scene.add(mesh)
 }
 // Shadow receiver is solely a viewport effect, never exported or pickable.
 const shade=new T.Mesh(new T.PlaneGeometry(3000,3000),new T.ShadowMaterial({opacity:.113,transparent:true,depthWrite:false}))
 shade.receiveShadow=true;scene.add(shade)
 function light(alone,fraction,inside){
   interior.value=inside?1:0
   const b=alone?meshes[alone].geometry.boundingBox:null
   const c=b?b.getCenter(new T.Vector3()):new T.Vector3(32,-22,14)
   const range=b?Math.max(14,b.getSize(new T.Vector3()).length()*.61):104+fraction*77
   sky.intensity=inside?2.35:info[alone]?.group===4?2.12:1.57
   sun.position.set(.56,-1.03,1.43).multiplyScalar(range*1.77).add(c)
   sun.target.position.copy(c)
   const sc=sun.shadow.camera
   Object.assign(sc,{left:-range,right:range,top:range,bottom:-range,near:.1,far:range*6})
   sc.updateProjectionMatrix()
   sun.shadow.normalBias=range*.00032
   shade.visible=!alone&&!inside
   shade.position.z=-2.24
   shade.material.opacity=.17*(1-.33*fraction)
   renderer.shadowMap.needsUpdate=true
 }
 return {renderer,scene,camera,meshes,light}
}
