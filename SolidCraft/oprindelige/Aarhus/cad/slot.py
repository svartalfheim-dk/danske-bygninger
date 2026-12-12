"""Generate named solid features and draw them exclusively using SolidCraft CLI.
Lengths here are m on site, mm in CAD (1:1000). Z is up."""
from math import *
from pathlib import Path
import subprocess as sp, json, os, sys, time, concurrent.futures
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
os.chdir(root)
for d in ['build','model','checks','site']: Path(d).mkdir(exist_ok=True)
paint=dict(granit='9c897a',kvader='837365',sand='c2ae93',kant='d8c6a9',lys='eadabc',kalk='dfcfb4',sokkel='b9a489',glas='435461',skygge='35363b',port='46352d',kobber='584949',tag='574e4e',blik='726261',ir='60968a',morkir='427568',guld='eab34e',bronze='476f60',grus='d7c09f',sti='ede3cc',flise='d7cbbc',graes='93a46c',haek='617d52',bund='d2c3ad',vand='7fa7ab',hvid='fff3da',trae='905d3e',eg='c69b6b',stol='657961',roed='a05748',loft='f1dfba',tavle='294340')
parts={}
def record(tag,name):
 global part,cmds,names,cn,checks
 part=tag; cmds=[];names=defaultdict(list);cn=defaultdict(int);checks={}
 parts[tag]=(name,cmds,names,checks)
def cmd(key,**kw):
 cmds.append(dict(command=key,params=kw))
def nm(m,n):
 cn[n]+=1
 return f'{part}_{m}_{n}_{cn[n]}'
def make(command,m,n,**kw):
 b=nm(m,n)
 cmd('solid.'+command,name=b,body_name=b,operation='new',**kw)
 names[m].append(b)
 return b
def repeat(ob,dx,dy,dz,n,note='Fag'):
 if n==1:return
 step=hypot(dx,dy,dz);obs=[ob] if isinstance(ob,str) else ob
 cmd('solid.pattern.rectangular',name=nm('serie',note),bodies=obs,dir1=[dx/step,dy/step,dz/step],count1=n,spacing1=step)
 for b in obs:names[b.split('_')[1]].extend(f'{b} ({i})' for i in range(2,n+1))
def around(obs,x,y,n,angle=360):
 if isinstance(obs,str):obs=[obs]
 cmd('solid.pattern.circular',name=nm('serie','Kreds'),bodies=obs,axis=dict(origin=[x,y,0],dir=[0,0,1]),angle=angle,count=n)
 for b in obs:names[b.split('_')[1]].extend(f'{b} ({i})' for i in range(2,n+1))
def box(m,n,x1,x2,y1,y2,z1,z2):
 a,b=sorted([x1,x2]);c,d=sorted([y1,y2])
 assert b>a and d>c and z2>z1,(n,a,b,c,d,z1,z2)
 return make('box',m,n,corner=[a,c,z1],length=b-a,width=d-c,height=z2-z1)
def block(m,n,x,y,z,w,d,h):
 return box(m,n,x-w/2,x+w/2,y-d/2,y+d/2,z,z+h)
def cyl(m,n,x,y,z,r,h,rt=None,axis=None):
 return make('cylinder' if rt==None else 'cone',m,n,base=[x,y,z],radius=r,height=h,**({} if rt==None else dict(top_radius=rt)),**({} if axis==None else dict(axis=axis)))
def ball(m,n,x,y,z,r):
 return make('sphere',m,n,center=[x,y,z],radius=r)
def move(b,origin,degrees,axis=[0,0,1]):
 cmd('solid.move',name=nm('stilling','Vinkel'),bodies=b if isinstance(b,list) else [b],angle=degrees,origin=origin,axis=axis)
def sketch(pts,plane='XY',h=0):
 s=nm('snit','Profil')
 pts=[[round(u,6),round(v,6)] for u,v in pts]
 cmd('sketch.create',plane=plane,name=s,offset=h)
 cmd('sketch.line',points=pts,closed=True)
 cmd('sketch.constraint.fix',entities=['l'+str(i+1) for i in range(len(pts))],fixed=True)
 cmd('sketch.solve')
 cmd('sketch.finish')
 return s
def prism(m,n,pts,z,h):
 return make('extrude',m,n,sketch=sketch(pts,h=z),distance=h)
def vertical(m,n,pts,t,d,side=False):
 # points (horizontal,z), side=True along Y, +X extrusion, otherwise along X, +Y extrusion
 s=sketch(pts if side else [(x,-z) for x,z in pts],'YZ' if side else 'XZ',t)
 return make('extrude',m,n,sketch=s,distance=d)
def rect(x,y,w,d):
 return [(x+dx*w/2,y+dy*d/2) for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def loft(m,n,pts,z,pts2,z2):
 a=sketch(pts,h=z);b=sketch(pts2,h=z2)
 return make('loft',m,n,sections=[dict(sketch=a),dict(sketch=b)])
def hip(m,n,x,y,z,w,d,h,tw,td):
 return loft(m,n,rect(x,y,w,d),z,rect(x,y,tw,td),z+h)
def spin(m,n,x,y,pts,ang=360,start=0):
 s=sketch(pts,dict(origin=[x,y,0],x_dir=[cos(radians(start)),sin(radians(start)),0],y_dir=[0,0,1]))
 return make('revolve',m,n,sketch=s,axis=dict(origin=[x,y,0],dir=[0,0,1]),angle=ang)
def poly(x,y,r,N=8,start=22.5):
 return [(x+r*cos(radians(start+i*360/N)),y+r*sin(radians(start+i*360/N))) for i in range(N)]
def tier(m,n,z,r,h,r2=None):
 if r2==None:return prism(m,n,poly(0,0,r),z,h)
 return loft(m,n,poly(0,0,r),z,poly(0,0,r2),z+h)
def arc(c,w,z,rise,N=10):
 return [(c+w/2*cos(i*pi/N),z+rise*sin(i*pi/N)) for i in range(N+1)]
def arch(m,n,u,v,z,w,height,depth,side=False,rise=None):
 rise=w*.44 if rise is None else rise
 return vertical(m,n,[(u-w/2,z),(u+w/2,z)]+arc(u,w,z+height-rise,rise),v,depth,side)
def door(m,n,u,v,z,w,opening,wall,depth,side=False,rise=None):
 # spandrel only. opening through, piers drawn separately
 rise=w*.48 if rise is None else rise
 return vertical(m,n,[(u-w/2,z+wall),(u+w/2,z+wall)]+arc(u,w,z+opening-rise,rise),v,depth,side)
def stripe(m,n,u1,u2,v1,v2,z1,z2,side):
 return box(m,n,v1,v2,u1,u2,z1,z2) if side else box(m,n,u1,u2,v1,v2,z1,z2)
def row(u,step,num,v,sign,z,w,h,side=False,arched=False,detail=0,m='glas',rim='sand',depth=.16):
 # pane flush with surround, a thin sill at the base
 a=[]
 def tile(mat,n,lo,hi,z0,z1,dep,curve=False):
  p=v+sign*lo;q=v+sign*hi
  if curve:return arch(mat,n,u,min(p,q),z0,dep,z1-z0,abs(p-q),side,min(.41*dep,.35*(z1-z0)))
  return stripe(mat,n,u-dep*.5,u+dep*.5,p,q,z0,z1,side)
 if detail>=1:a.append(tile(rim,'Karm',0,depth,z-.17,z+h+.22,w+.4,arched))
 a.append(tile(m,'Buevindue' if arched else 'Rude',depth if detail else 0,depth+.045,z,z+h,w,arched))
 if detail>=2:a.append(tile(rim,'Saalbaenk',0,depth+.24,z-.26,z-.07,w+.62))
 if detail>=3:a.append(tile(rim,'Fordakning',0,depth+.34,z+h+.22,z+h+.46,w+.76))
 repeat(a,step if not side else 0,step if side else 0,0,num)
 return a
def arcades(u,step,num,v,dep,height,width,opening,side,m='kalk',z=0):
 a=[door(m,'Bueslag',u,v,z,width,opening,height,dep,side)]
 a+=[stripe(m,'Pille',u+width/2,u+step-width/2,v,v+dep,z,z+height,side)]
 a+=[stripe('kant','Kragsten',u+width/2-.16,u+step-width/2+.16,v-.14,v+dep+.14,z+opening-width*.48-.26,z+opening-width*.48,side)]
 repeat(a,step if not side else 0,step if side else 0,0,num,'Arkader')
 stripe(m,'Endepille',u-step+width/2,u-width/2,v,v+dep,z,z+height,side)
def named(file):
 return parts[file][0]
def finalize(tag):
 name,cmds,names,checks=parts[tag];cs=cmds.copy()
 for m,bb in names.items():
  for j in range(0,len(bb),200):cs.append(dict(command='appearance.assign',params=dict(bodies=bb[j:j+200],color='#'+paint[m])))
 data=json.dumps(dict(commands=cs),ensure_ascii=False,indent=1)
 path=Path(f'build/{tag}.json')
 files=[Path(p) for p in (f'model/{tag}.sc',f'build/{tag}.obj',f'checks/{tag}.json')]
 if path.exists() and path.read_text()==data and all(p.exists() and p.stat().st_mtime>path.stat().st_mtime for p in files):
  print(tag,'genbrugt',flush=True);return
 path.write_text(data)
 t=time.time();nf=sum(map(len,names.values()))
 print(tag,'forventer',nf,'legemer',len(cs),'trin',flush=True)
 with open(f'build/{tag}.log','w') as log:
  r=sp.run(['solidcraft-cli','run',str(path),'--param-check','strict','--save',str(files[0]),'--out',str(files[1]),'--chord','0.045','--json-out',str(files[2]),'--quiet'],stdout=log,stderr=log)
 if r.returncode:
  print(tag,'FEJL',Path(f'build/{tag}.log').read_text()[-600:],flush=True);return False
 a=json.loads(files[2].read_text())
 assert len(a['bodies'])==nf and all(x['closed'] for x in a['bodies'])
 assert all(not x['error'] for x in a.get('timeline',[]))
 print(tag,'OK',nf,'legemer',round(time.time()-t,1),'sek',flush=True)
def build():
 tags=[x for x in parts if len(sys.argv)==1 or x in sys.argv[1:]]
 Path('build/names.json').write_text(json.dumps({tag:named(tag) for tag in parts},ensure_ascii=False,indent=1))
 Path('site/farver.json').write_text(json.dumps(paint))
 with concurrent.futures.ThreadPoolExecutor(5) as pool:
  if False in list(pool.map(finalize,tags)):sys.exit(1)
