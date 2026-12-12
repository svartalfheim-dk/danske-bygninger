"""Installér kun færdige SolidCraft-eksporter med godkendt kontrol i atlasmappen."""
import sys,json,shutil,re
from pathlib import Path
src=Path(__file__).resolve().parents[1]
dist=Path(sys.argv[1]).resolve()
ids=sys.argv[2:] or ['grundtvig','aros','egeskov','dybboel','rundetaarn','legohouse','oesterlars','rubjerg']
register=dist/'register.js'
data=json.loads(register.read_text().strip()[len('window.REGISTER = '):-1])
houses=dist/'bygninger.js'
beg='// Start på samlingen fra SolidCraft'
end='// Slut på samlingen fra SolidCraft'
html=houses.read_text()
new={}
if beg in html:
 a,b=html.split(beg,1);ext,b=b.split(end,1)
 html=a.rstrip()+'\n'+b.lstrip()
 new={q['id']:q for q in json.loads(ext.strip()[len('window.HOUSES.push(...'):-2])}
for key in ids:
 d=src/'arbejde'/key
 h=json.loads((d/'bygning.json').read_text())
 assert not json.loads((src/'kontrol'/(key+'.json')).read_text())['fejl']
 data[key]=json.loads((d/'register.json').read_text())
 data[key]['places']=list(json.loads((d/'formidling.json').read_text())['eyes'])
 new[key]=h
 shutil.copyfile(d/(key+'.html'),dist/'models'/(key+'.html'))
 shutil.copyfile(src/'kontrol'/('plan-'+key+'.png'),dist/'assets'/('plan-'+key+'.png'))
 for img in [key,'dele-'+key]+[s['cover'] for s in h['stories']]:
  shutil.copyfile(d/(img+'.webp'),dist/'assets'/(img+'.webp'))
register.write_text('window.REGISTER = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n')
houses.write_text(html.rstrip()+'\n\n'+beg+'\nwindow.HOUSES.push(...'+json.dumps(list(new.values()),indent=1,ensure_ascii=False)+');\n'+end+'\n')
