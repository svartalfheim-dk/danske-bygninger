"""Dansk redaktion for de nye huse. Alle kildenumre følger links.json."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
read=lambda p: json.loads((root/p).read_text())
urls=read('src/links.json')
def opret(key,by,adresse,aar,begivenhed,stil,navn,rolle,tone,alt,intro,lead,om,kort,typ,refs,body,years,parts,stories,eyes,tur):
 d='arbejde/'+key+'/'
 c=read('kontrol/'+key+'.json')
 meta=read(d+'meta.json')
 links={'geo':['GeoDanmark · Bygningsomrids','https://datafordeler.dk/vejledning/brugervilkaar/geodanmark-vektor/'],'dhm':['Danmarks Højdemodel · Terræn og overflade','https://datafordeler.dk/dataoversigt/danmarks-hoejdemodel-dhm/dhm-wcs/']}
 for i,t in refs.items():links['k'+str(i)]=[t,urls[key][i]]
 def pairs(rows):return [[t,r] for t,r in rows]
 def partsource(r):return r.split(' ')
 parts0={q[0]:dict(group=q[1],fact=q[2],lead=q[3],note=q[4],sources=partsource(q[5])) for q in parts}
 assert set(parts0)==set(meta['objects'])-{'sokkel'},key
 route=[[q[0],q[3],q[4],q[5]] for q in parts]
 features=[]
 for i,s in enumerate(stories):
  slug,title,part,kind,lead0,text,tip,label,quiz=s
  inside=part.startswith('+')
  features.append(dict(id=slug,title=title,part=part.lstrip('+'),kind=kind,cover=key+'-'+str(i+1),lead=lead0,text=pairs(text),tip=tip,label=label,quiz=quiz,inside=inside))
 rate=str(c['beregnet']).replace('.',',')
 model=dict(info=parts0,sections=typ[0],route=route,links=links,eyes=eyes,intro=intro,limits=om,tourName=tur,subtitle=by+' · '+str(aar),stories=features)
 house=dict(id=key,title=c['titel'],short={'oesterlars':'Østerlars','grundtvig':'Grundtvigs Kirke','rubjerg':'Rubjerg Knude','egeskov':'Egeskov'}.get(key,c['titel']),city=by,address=adresse,xy=c['sted'],year=aar,yearNote=begivenhed,style=stil,architects=navn,role=rolle,tone=tone,alt=alt,intro=intro,lead=lead,paragraphs=pairs(body),years=years,sources={},limitations=om,mapcheck=kort+' Sammenfaldet er '+rate+' %.',maprefs='geo dhm '+typ[1],stories=features)
 record=dict(links=links,sections=typ[0],parts=[dict(key=k,name=meta['objects'][k]['name'],**o)for k,o in parts0.items()])
 for t,r in body+[s for f in features for s in f['text']]:
  for a in r.split():assert a in links,(key,a)
 for f in features:
  assert f['part'] in parts0
  if f['inside']:assert f['part'] in eyes
 for k in eyes:assert k in parts0
 for n,obj in [('formidling',model),('bygning',house),('register',record)]: (root/d/(n+'.json')).write_text(json.dumps(obj,indent=1,ensure_ascii=False))
 print(key,len(parts0),'opslag',len(features),'fortællinger')
