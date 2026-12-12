// Presentation encoding of SolidCraft OBJ exports. Remove interior triangle edges
// on convex coplanar faces. If in doubt, keep the exact triangulation from CAD.
import { readFileSync as file,writeFileSync as save } from 'node:fs'
import { deflateRawSync as zip } from 'node:zlib'
const root='../arbejde/'+process.argv[2]+'/'
const names=JSON.parse(file(root+'names.json')), palette=Object.keys(JSON.parse(file(root+'farver.json')))
const stats={},blobs=[]
let nf=0, nt=0
function boundary(p,normal,tris) {
 if (tris.length<4) return null
 const edges=new Map()
 for(const tri of tris)for(let i=0;i<3;i++) {
   let a=tri[i][0],b=tri[(i+1)%3][0]
   let inv=b*1000000+a
   if(edges.has(inv))edges.delete(inv)
   else edges.set(a*1000000+b,[a,b])
 }
 const nx=new Map(edges.values())
 if(nx.size!==edges.size || nx.size<3) return null
 let poly=[],first=nx.keys().next().value,k=first
 do {poly.push(k);k=nx.get(k);if(k==null||poly.length>nx.size)return null} while(k!==first)
 if(poly.length!==nx.size)return null
 const n=normal
 let out=[]
 for(let i=0;i<poly.length;i++) {
   const a=p[poly[(i+poly.length-1)%poly.length]],b=p[poly[i]],c=p[poly[(i+1)%poly.length]]
   const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],u=c[0]-b[0],v=c[1]-b[1],w=c[2]-b[2]
   const det=n[0]*(y*w-v*z)+n[1]*(z*u-x*w)+n[2]*(x*v-y*u)
   if(det< -1e-10)return null
   if(det>1e-10)out.push([poly[i],tris[0][0][1]])
 }
 if(out.length<3)return null
 return out.slice(2).map((v,i)=>[out[0],out[i+1],v])
}
// Keep indices exactly as written by SolidCraft, grouped by component.
const ps=[null],ns=[null],buckets={}
let tag0
for(const s of file(root+'cad.obj','utf8').split('\n')){
 if(s.startsWith('o '))tag0=s.slice(2).split('_')[0]
 if(tag0)(buckets[tag0]??=[]).push(s)
}
for(const [tag,name] of Object.entries(names)) {
 const res=[],idc=[]
 let body=null,first=ps.length,fac=[],count=0
 function flush(){
  if(!body)return
  count++
  const rawMat=body.split('_')[1], mi=palette.indexOf(rawMat)
  if (mi<0)throw Error(body)
  let faces=new Map(),output=[],mn=[1e6,1e6,1e6],mx=[-1e6,-1e6,-1e6]
  for(let i=first;i<ps.length;i++)for(let j=0;j<3;j++){mn[j]=Math.min(mn[j],ps[i][j]);mx[j]=Math.max(mx[j],ps[i][j])}
  first=ps.length
  for(let tri of fac){
    const ni=tri[0][1]
    if(ni!==tri[1][1]||ni!==tri[2][1]){output.push(tri);continue}
    const n=ns[ni],p=ps[tri[0][0]],key=ni+':'+Math.round((p[0]*n[0]+p[1]*n[1]+p[2]*n[2])*100000)
    if(!faces.has(key))faces.set(key,[])
    faces.get(key).push(tri)
  }
  for(const tris of faces.values()){
    const n=ns[tris[0][0][1]]
    const t=boundary(ps,n,tris)??tris
    for(const f of t)output.push(f)
  }
  nf+=fac.length; nt+=output.length
  const iMap=new Map(),h=mx[0]-mn[0]>mx[1]-mn[1]?0:1,texture=['glas','vindue','glasvaeg','glasdoer','ur','maling','lysning'].includes(rawMat)
  for(const tri of output)for(const [v,ni] of tri) {
    const key=v*1000000+ni
    if(!iMap.has(key)){
      const p=ps[v],n=ns[ni]
      const u=texture?(p[h]-mn[h])/(mx[h]-mn[h]):0, w=texture?(p[2]-mn[2])/(mx[2]-mn[2]):0
      iMap.set(key,res.length/9)
      res.push(...p.map(v=>Math.round(v*10000)),...n.map(v=>Math.round(v*32767)),mi,Math.round(u*255),Math.round(w*255))
    }
    idc.push(iMap.get(key))
  }
  fac=[]
 }
 for(const s of buckets[tag]){
  if(s[0]==='o') {flush();body=s.slice(2)}
  else if(s.startsWith('v '))ps.push(s.slice(2).trim().split(/\s+/).map(Number))
  else if(s.startsWith('vn '))ns.push(s.slice(3).trim().split(/\s+/).map(Number))
  else if(s.startsWith('f '))fac.push(s.slice(2).trim().split(/\s+/).map(x=>x.split('//').map(Number)))
 }
 flush()
 let size=res.length/9
 // Delta coding for the offline viewer. Keep each stream homogeneous.
 const bytes=Buffer.alloc(size*21+idc.length*4)
 let dst=0
 for(let j=0;j<9;j++){
  let last=0
  for(let i=j;i<res.length;i+=9){
   if(j<3){bytes.writeInt32LE(res[i]-last,dst);dst+=4;last=res[i]}
   else if(j<6){bytes.writeInt16LE(res[i],dst);dst+=2}
   else bytes[dst++]=res[i]
  }
 }
 let last=0
 for(const x of idc){bytes.writeInt32LE(x-last,dst);dst+=4;last=x}
 let b=zip(bytes,{level:8})
 stats[tag]={name,size,tri:idc.length/3,bytes:b.length,count}
 blobs.push(b)
 console.log(tag,count,size,idc.length/3,b.length)
}
save(root+'parts.json',JSON.stringify(stats,null,1))
save(root+'view.bin',Buffer.concat(blobs))
console.log('OBJ → WebGL',nf,nt)
