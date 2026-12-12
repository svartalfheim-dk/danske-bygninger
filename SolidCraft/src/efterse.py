"""Plan check on the projected triangular surfaces of the SolidCraft exports."""
from pathlib import Path
from math import cos,sin,radians
import json,sys,numpy as np,shapely
from shapely.geometry import Polygon

def plan(k):
 record=json.loads((Path('kortudsnit')/(k+'.json')).read_text())
 a=radians(record['lokal_vinkel'])
 r=np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
 return (np.asarray(record['punkter'])-record['sted'])@r

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
# Exclude settings, interior studies and elements overhanging the mapped roof outline.
sel=dict(grundtvig='vest indgang taarn skib syd nord kor tag',rundetaarn='mur portal',rubjerg='mur',dybboel='bund galleri krop hus',egeskov='vest oest taarne trappe midte',oesterlars='rum ova piller kor vaaben',aros='tag',legohouse='vest nord syd oest terrasser zoner klods')
def projection(k):
 pt=[[0,0]];tris=[];dest=Path('arbejde')/k
 picked=sel[k].split()
 take=False
 for ln in (dest/'cad.obj').open():
  if ln.startswith('o '):take=ln[2:].split('_')[0] in picked
  elif ln.startswith('v '):pt.append([float(q) for q in ln.split()[1:3]])
  elif take and ln.startswith('f '):tris.append([int(q.split('/')[0]) for q in ln.split()[1:4]])
 xy=np.asarray(pt)[np.asarray(tris)]
 ab=xy[:,1]-xy[:,0];ac=xy[:,2]-xy[:,0]
 xy=xy[(ab[:,0]*ac[:,1]-ab[:,1]*ac[:,0])>1e-8]
 cad=shapely.union_all(shapely.polygons(xy),grid_size=.003).buffer(.005).buffer(-.005).simplify(.004)
 # Compare exterior footprints. A vertical well is part of the footprint.
 cad=shapely.union_all([Polygon(q.exterior) for q in shapely.get_parts(cad) if q.geom_type=='Polygon'])
 geo=Polygon(plan(k))
 overlap=geo.intersection(cad).area/geo.union(cad).area*100
 meta=json.loads((dest/'meta.json').read_text())
 a=json.loads((dest/'genaabnet.json').read_text())
 bodies=[o for o in a['bodies'] if not o['name'].startswith('sokkel_')]
 def size(dim,fun):return np.array(fun([q['bbox'][dim] for q in bodies],axis=0))
 lo=size('min',np.min);hi=size('max',np.max)
 print(k,round(overlap,2),len(a['bodies']),hi.round(2), (hi-lo).round(2),flush=True)
 q=json.loads((Path('kortudsnit')/(k+'.json')).read_text())
 results=dict(titel=meta['title'],model=k+'.sc',dele=len(meta['objects'])-1,legemer=len(a['bodies']),lukkede=sum(bool(o['closed']) for o in a['bodies']),trin=len(a['timeline']),fejl=sum(bool(o.get('error')) for o in a['timeline']),advarsler=sum(bool(o.get('warning')) for o in a['timeline']),maal=(hi-lo).round(2).tolist(),top=float(hi[2].round(2)),beregnet=round(overlap,1),valgte=picked,areal_kort=round(geo.area,2),areal_model=round(cad.area,2),kilde='GeoDanmark Vektor, Klimadatastyrelsen og GeoDanmark, CC BY 4.0, omarbejdet',sted=q['sted'],lokal_vinkel=q['lokal_vinkel'],lokalId=q['lokalId'],registreret=q['registreret'],omrids=plan(k).round(3).tolist())
 (Path('kontrol')/(k+'.json')).write_text(json.dumps(results,ensure_ascii=False,indent=1))
 fig,ax=plt.subplots(figsize=(8.5,6.6),dpi=155,facecolor='#faf9f5')
 ax.set_facecolor('#faf9f5')
 for a,c in [(geo,'#e5a56a'),(cad,'#68a491')]:
  for poly in shapely.get_parts(a):
   if poly.area<.01:continue
   ax.fill(*poly.exterior.xy,color=c,alpha=.54)
   for interior in poly.interiors:ax.fill(*interior.xy,color='#faf9f5')
 for a,c,style in [(cad,'#156154','-'),(geo,'#ae5121','--')]:
  for poly in shapely.get_parts(a):
   if poly.area<.01:continue
   ax.plot(*poly.exterior.xy,color=c,linestyle=style,linewidth=1.75)
 ax.margins(.13)
 fig.text(.09,.924,meta['title'],fontsize=20,color='#12352d',fontfamily='DejaVu Serif')
 fig.text(.09,.875,'Sammenfald i plan   '+str(round(overlap,1)).replace('.',',')+' %    ·    Fælles areal delt med samlet areal',fontsize=11,color='#435b58')
 ax.set_aspect('equal',adjustable='datalim');ax.set_axisbelow(True);ax.grid(color='#e5e3da',linewidth=.75)
 for a in ax.spines.values():a.set_visible(False)
 ax.tick_params(colors='#405955',labelsize=9,length=0)
 fig.legend(handles=[Line2D([0],[0],label='GeoDanmark',color='#ae5121',linestyle='--',linewidth=2),Line2D([0],[0],label='SolidCraft',color='#156154',linewidth=2)],frameon=False,ncol=2,loc='lower left',bbox_to_anchor=(.075,.068))
 fig.text(.09,.039,'Lokale mål i meter   ·   GeoDanmark Vektor, Klimadatastyrelsen og GeoDanmark   ·   CC BY 4.0',fontsize=9,color='#47635f')
 fig.subplots_adjust(left=.099,bottom=.17,top=.81,right=.934)
 fig.savefig('kontrol/plan-'+k+'.png');plt.close(fig)
if __name__=='__main__':
 Path('kontrol').mkdir(exist_ok=True)
 for k in sys.argv[1:] or sel:projection(k)
