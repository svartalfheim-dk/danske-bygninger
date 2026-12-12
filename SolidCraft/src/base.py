"""Generate named solid features and draw them exclusively using SolidCraft CLI.
Lengths here are m on site, mm in CAD (1:1000). Z is up."""
from math import *
from pathlib import Path
import subprocess as sp, json, os, sys, time, concurrent.futures
from collections import defaultdict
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
# The recipes produce SolidCraft command streams. The web viewer only uses
# the OBJ written by the very same SolidCraft run as the native document.
paint.update(kalk='efe9d8',graa='aea79a',hul='313536',staal='8b9899',lysmetal='dadad1',sort='303035',fyrr='ab4936',mork='654139',tegl='a4543d',klink='dcbd81',gulsten='dabd89',pille='ecd6a7',bord='77472e',dunkel='433b31',blaat='3b739f',korn='ccab64',himmel='80a9b5',hvidt='faf8ec',bly='696964',tavl='875335',flag='b93637',dyb='2d4a47',krone='75925b',maling='f4ead1',koele='47657c',sandsten='c8ac83',jord='ae926a',hav='699fa5')
root=Path(__file__).resolve().parents[1]
def init(key,title,view,cut,center,distance,framing=None):
 global meta
 parts.clear()
 meta=dict(key=key,title=title,view=view,cut=cut.split(),center=center,distance=distance,framing=framing or view,objects={})
def p(k,name,delta=(0,0,0),look=None,anchor=None):
 record(k,name);meta['objects'][k]=dict(name=name,delta=list(delta),view=look or meta['view'],anchor=anchor)
def b(m,x,y,z,w,d,h,n='Felt'):
 return block(m,n,x,y,z,w,d,h)
def tube(m,n,x,y,z,ri,ro,h):
 return spin(m,n,x,y,[(ri,z),(ro,z),(ro,z+h),(ri,z+h)])
def line(m,x1,y1,z1,x2,y2,z2,r,n='Stang'):
 d=dist([x1,y1,z1],[x2,y2,z2])
 return cyl(m,n,x1,y1,z1,r,d,axis=[(x2-x1)/d,(y2-y1)/d,(z2-z1)/d])
def angleobs(obs,a,x=0,y=0):
 if abs(a)>.0001:move(obs,[x,y,0],a)
 return obs
def qray(m,x,y,r,t,z,w,d,h,n='Felt'):
 return angleobs(b(m,x,y-r,z,w,d,h,n),t,x,y)
def pane(u,v,z,w,h,side=False,mat='glas',trim='sand',s=-1,archway=False):
 def q(m,n,wi,bo,to,lo,hi):
  a=v+lo*s;d=v+hi*s
  return stripe(m,n,u-wi/2,u+wi/2,a,d,bo,to,side)
 def face(m,n,wi,z,h,t,dp):
  if archway:return arch(m,n,u,min(v+t*s,v+(t+dp)*s),z,wi,h,dp,side)
  return q(m,n,wi,z,z+h,t,t+dp)
 return [face(trim,'Karm',w+.22,z-.09,h+.22,0,.095),face(mat,'Vindue',w,z,h,.094,.035),q(trim,'Saalbaenk',w+.28,z-.145,z-.055,0,.20),q(trim,'Post',min(w*.08,.078),z,z+h-.03,.128,.16),q(trim,'Sprosse',w,z+h*.60,z+h*.60+.06,.128,.16)]
def join(m,x,y,w,d,z,h,top,mat='tag'):
 # Gable with two sloped roof skins
 vertical(m,'Gavl',[(x-w/2,z),(x+w/2,z),(x,z+h)],y-d/2,d)
 roof(mat,x,y,w,d,z,h,top)
def roof(m,x,y,w,d,z,h,t=.14):
 for sign in (-1,1):
  a=x+sign*w/2
  vertical(m,'Tagflade',[(x,z+h),(a,z),(a,z+t),(x,z+h+t)],y-d/2-.07,d+.14)
def floorframe(m,x,y,z,w,d,t,h):
 return [b(m,x,y+e*(d-t)/2,z,w,t,h) for e in(-1,1)]+[b(m,x+e*(w-t)/2,y,z,t,d-2*t,h) for e in(-1,1)]
def baseplate(w,d,x=0,y=0,depth=.68,mat='grus'):
 p('sokkel','Landskab',(0,0,-8))
 c=min(w,d)*.05
 pts=[(x-w/2+c,y-d/2),(x+w/2-c,y-d/2),(x+w/2,y-d/2+c),(x+w/2,y+d/2-c),(x+w/2-c,y+d/2),(x-w/2+c,y+d/2),(x-w/2,y+d/2-c),(x-w/2,y-d/2+c)]
 prism('bund','Underlag',pts,-depth,.8*depth);prism(mat,'Grund',pts,-depth*.2,.2*depth)
def main():
 k=meta['key']
 meta['section']=dict(rundetaarn=[32,12],rubjerg=[-34,18],oesterlars=[-30,65],dybboel=[-15,37],egeskov=[-79,42],grundtvig=[159,51],aros=[18,64]).get(k,[meta['view'][0],55])
 temp=root/'arbejde'/k
 temp.mkdir(parents=True,exist_ok=True)
 def dump(path,val):path.write_text(json.dumps(val,ensure_ascii=False,indent=1))
 dump(temp/'meta.json',meta)
 dump(temp/'farver.json',paint)
 dump(temp/'names.json',{tag:r[0] for tag,r in parts.items()})
 cam=dict(target=meta['center'],yaw=radians(meta['view'][0]-90),pitch=radians(meta['view'][1]),distance=meta['distance'],fov=.68)
 cs=[];expected={}
 for tag,(name,cmds,names,_) in parts.items():
  expected[tag]=sum(map(len,names.values()))
  cs.append(dict(command='component.create',params=dict(name=name,activate=True,grounded=True)))
  cs.extend(cmds)
  for m,bb in names.items():
   for j in range(0,len(bb),150):cs.append(dict(command='appearance.assign',params=dict(bodies=bb[j:j+150],color='#'+paint[m])))
  cs.append(dict(command='component.activate.parent',params={}))
 cs.append(dict(command='browser.visibility',params=dict(folder='sketches',visible=False)))
 cs.append(dict(command='view.set_home',params=dict(camera=cam)))
 # Named views stored with the editable file.
 for title,az,el in [('Overblik',cam['yaw'],cam['pitch']),('Facade',-pi/2,.055),('Ovenfra',-pi/2,1.57075)]:
  cs.append(dict(command='view.save',params=dict(name=title,camera={**cam,'yaw':az,'pitch':el})))
 dump(temp/'byg.json',dict(commands=cs))
 print(k,len(cs),'kommandoer',sum(expected.values()),'legemer',flush=True)
 os.chdir(temp);t=time.time()
 def sc(*args):
  sp.run(['solidcraft-cli',*args,'--quiet'],check=True)
 sc('run','byg.json','--param-check','strict','--save','dele.sc','--out','cad.obj','--chord','0.038','--json-out','kontrol.json')
 read=lambda path:json.loads(Path(path).read_text())
 sc('eval','dele.sc','--json-out','kontrol.json')
 a=read('kontrol.json')
 assert len(a['bodies'])==sum(expected.values()),(len(a['bodies']),expected)
 assert all(o['closed'] and o['volume_mm3']>0 for o in a['bodies'])
 assert not any(o.get('error') for o in a['timeline'])
 adjust=[]
 sk=[s['name'] for s in a.get('sketches',[]) if s['visible']]
 if sk:adjust.append(dict(command='browser.visibility',params=dict(items=sk,visible=False)))
 adjust.append(dict(command='component.list',params={}))
 dump(temp/'rens.json',dict(commands=adjust))
 sc('run','rens.json','--in','dele.sc','--save','ren.sc','--results','--json-out','liste.json')
 children=read('liste.json')[-1]['components'][0]['children']
 refs={q[0]:tag for tag,q in parts.items()}
 moves=[dict(occurrence=o['id'],translate=meta['objects'][refs[o['name'].rsplit(':',1)[0]]]['delta']) for o in children]
 assert len(moves)==len(parts)
 dump(temp/'vis.json',dict(commands=[dict(command='explode.create',params=dict(name='Bygningens dele',moves=moves)),dict(command='explode.show',params={}),dict(command='explode.list',params={})]))
 (root/'model').mkdir(exist_ok=True)
 dest=root/'model'/(k+'.sc')
 sc('run','vis.json','--in','ren.sc','--save',str(dest),'--results','--json-out','liste2.json')
 sc('eval',str(dest),'--json-out','genaabnet.json')
 f=read('genaabnet.json')
 assert len(f['bodies'])==len(a['bodies']) and all(o['closed'] for o in f['bodies']) and not any(o.get('error') for o in f['timeline'])
 for i,j in zip(f['bodies'],a['bodies']):
  assert all(dist(i['bbox'][e],j['bbox'][e])<.001 for e in ['min','max'])
 print(k,'OK i SolidCraft',len(moves),round(time.time()-t,1),'s',flush=True)
