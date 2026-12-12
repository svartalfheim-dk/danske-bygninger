"""Visningsvalg og eksploderet visning gemmes i SolidCraft. Kør efter samlet.sh."""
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
cam=dict(target=[-5,-102,11],yaw=.65,pitch=.61,distance=471,fov=.68)
a=read('build/gemte.json')
cmds=[dict(command="browser.visibility",params=dict(items=[s['name'] for s in a['sketches'] if s['visible']],visible=False)),dict(command="view.set_home",params=dict(camera=cam)),dict(command="component.list",params={})]
r=run('indstil',cmds,'model/Christiansborg.sc','build/clean.sc')[-1]
children=r['components'][0]['children']
names=read('build/names.json')
refs={v:k for k,v in names.items()}
info=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {info} from './site/guide.js'; console.log(JSON.stringify(info))"]))
moves=[]
for o in children:
 key=refs[o['name'].rsplit(':',1)[0]]
 offset=[0,0,-18] if key=='sokkel' else info[key]['delta']
 moves.append(dict(occurrence=o['id'],translate=offset))
assert len(moves)==23
title='Slottets dele'
cmds=[dict(command='explode.create',params=dict(name=title,moves=moves)),dict(command='explode.show',params={}),dict(command='explode.list',params={})]
r=run('adskil',cmds,'build/clean.sc','build/samlet.sc')
print(str(r)[:300])
Path('build/vis.json').write_text(json.dumps(dict(commands=[dict(command='explode.show',params=dict(view=title))]),ensure_ascii=False))
