"""Visningsvalg og eksploderet visning gemmes i SolidCraft. Kør efter hel.py og samling i SolidCraft."""
import json,subprocess
from pathlib import Path
import os,sys
os.chdir(Path(__file__).resolve().parents[1])
def read(path):return json.loads(Path(path).read_text())
def run(name,cmds,design,dest=None):
 cmd=Path('build/'+name+'.json')
 cmd.write_text(json.dumps(dict(commands=cmds),indent=1,ensure_ascii=False))
 out='build/'+name+'_svar.json'
 subprocess.run(['solidcraft-cli','run',str(cmd),'--in',str(design),'--quiet','--results','--json-out',out]+(['--save',dest] if dest else []),check=True)
 return read(out)
cam=dict(target=[23,-35,-1],yaw=-.735,pitch=.41,distance=234,fov=.68)
a=read('build/gemte.json')
cmds=[dict(command="browser.visibility",params=dict(items=[s['name'] for s in a['sketches'] if s['visible']],visible=False)),dict(command="view.set_home",params=dict(camera=cam)),dict(command="component.list",params={})]
if not cmds[0]['params']['items']:cmds=cmds[1:]
views={
 'Overblik':cam,
 'Fra parken':dict(target=[36,-37,5],yaw=.94,pitch=.32,distance=237,fov=.68),
 'Hovedindgangen':dict(target=[42,33,10.6],yaw=-2.89,pitch=.14,distance=43,fov=.68),
 'Tårn og ur':dict(target=[53.86,-54.78,36.1],yaw=-.41,pitch=.033,distance=97,fov=.68),
 'Tagene':dict(target=[32,-28,6],yaw=-1.5708,pitch=1.5707,distance=204,fov=.68)}
cmds[-1:-1]=[dict(command='view.save',params=dict(name=name,camera=c)) for name,c in views.items()]
r=run('indstil',cmds,'build/samlet.sc','build/clean.sc')[-1]
children=r['components'][0]['children']
names=read('build/names.json')
refs={v:k for k,v in names.items()}
info=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {info} from './site/guide.js'; console.log(JSON.stringify(info))"]))
moves=[]
for o in children:
 key=refs[o['name'].rsplit(':',1)[0]]
 offset=[0,0,-13] if key=='sokkel' else info[key]['delta']
 moves.append(dict(occurrence=o['id'],translate=offset))
assert len(moves)==21
title='Rådhusets dele'
cmds=[dict(command='explode.create',params=dict(name=title,moves=moves)),dict(command='explode.show',params={}),dict(command='explode.list',params={})]
r=run('adskil',cmds,'build/clean.sc','model/AarhusRaadhus.sc')
print(str(r)[:300])
Path('build/vis.json').write_text(json.dumps(dict(commands=[dict(command='explode.show',params=dict(view=title))]),ensure_ascii=False))
