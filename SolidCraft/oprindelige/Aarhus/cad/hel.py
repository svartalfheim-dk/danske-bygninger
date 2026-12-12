from slot import *
p=json.loads(Path('build/names.json').read_text())
cs=[]
for tag,name in p.items():
 if sys.argv[1:] and tag not in sys.argv[1:]: continue
 cs.append(dict(command='component.create',params=dict(name=name,activate=True,grounded=True)))
 cs.extend(json.loads(Path(f'build/{tag}.json').read_text())['commands'])
 cs.append(dict(command='component.activate.parent',params={}))
cs.append(dict(command="browser.visibility",params=dict(folder="sketches",visible=False)))
cs.append(dict(command="view.set_home",params=dict(camera=dict(target=[31,-23,14],yaw=-1.05,pitch=.51,distance=228,fov=.68))))
Path('build/alle.json').write_text(json.dumps(dict(commands=cs),indent=1,ensure_ascii=False))
print(len(cs))
