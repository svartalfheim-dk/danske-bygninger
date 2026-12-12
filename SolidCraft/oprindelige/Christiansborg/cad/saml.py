from slot import *
p=json.loads(Path('build/names.json').read_text())
cs=[]
for tag,name in p.items():
 if tag in ('salen','ridder','salluk','ridderluk') or not Path(f'model/{tag}.sc').exists():continue
 if sys.argv[1:] and tag not in sys.argv[1:]: continue
 cs.append(dict(command='component.insert_design',params=dict(path=str((root/f'model/{tag}.sc')),name=name)))
 cs.append(dict(command='component.break_link',params=dict(component=name)))
Path('build/saml.json').write_text(json.dumps(dict(commands=cs),indent=1,ensure_ascii=False))
