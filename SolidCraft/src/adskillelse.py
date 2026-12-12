"""Brug SolidCraft til at genåbne hver model og sammenligne ydermål i slutstillingen."""
from pathlib import Path
import numpy as np
import itertools,json,sys,subprocess
root=Path(__file__).resolve().parents[1]
def check(k):
    d=root/'arbejde'/k
    sc=root/'model'/(k+'.sc')
    def read(n):return json.loads((d/n).read_text())
    def evaluate(*cmd):
        subprocess.run(['solidcraft-cli',*cmd,'--quiet'],check=True,cwd=d)
    # Query the saved document itself, without saving any changes.
    (d/'hent.json').write_text(json.dumps({'commands':[{'command':n,'params':{}}for n in ['component.list','explode.list']]}))
    evaluate('run','hent.json','--in',str(sc),'--results','--json-out','efter.json')
    evaluate('eval',str(sc),'--json-out','genaabnet.json')
    data=read('genaabnet.json')
    assert all(o['closed'] and o['volume_mm3']>0 for o in data['bodies'])
    assert not any(o.get('error') or o.get('warning')for o in data['timeline'])
    meta=read('meta.json')['objects']
    children,views=read('efter.json')
    ids={c['name'].rsplit(':',1)[0]:c['id'] for c in children['components'][0]['children']}
    title='Bygningens dele'
    moves=dict(next(v for v in views['views'] if v['name']==title)['moves'])
    assert len(moves)==len(meta)
    for o in meta.values():
        assert moves[ids[o['name']]]==o['delta'],o['name']
    def bbox(key=''):
        bodies=[o for o in data['bodies']if o['name'].startswith(key)]
        return np.stack([op([p['bbox'][e] for p in bodies],axis=0)for op,e in [(np.min,'min'),(np.max,'max')]])
    boxes={p:bbox(p+'_')+m['delta'] for p,m in meta.items()if p!='sokkel'}
    pairs=[]
    for a,b in itertools.combinations(boxes,2):
        u,v=boxes[a],boxes[b]
        dist=np.linalg.norm(np.maximum(0,np.maximum(u[0]-v[1],v[0]-u[1])))
        assert dist>.001,(k,a,b,dist)
        pairs.append((float(dist),a,b))
    lo,hi=bbox()
    minimum,u,v=min(pairs)
    result=dict(model=sc.name,maal_med_plade=(hi-lo).round(2).tolist(),legemer=len(data['bodies']),par=len(pairs),mindste_afstand=round(minimum,4),naermeste_par=[u,v],visning=title,forskydninger={key:m['delta'] for key,m in meta.items()})
    (root/'kontrol'/('dele-'+k+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=1))
    print(k,result['par'],'par',result['mindste_afstand'],'mm',flush=True)
if __name__=='__main__':
    for k in sys.argv[1:] or sorted(f.stem for f in (root/'kortudsnit').glob('*.json')):check(k)
