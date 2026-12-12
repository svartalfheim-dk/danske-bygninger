"""Aarhus Rådhus. x langs hovedfacaden mod Park Allé, y mod Rådhuspladsen.
Modellens 1 mm svarer til 1 m. Alle geometrioperationer udføres i SolidCraft.
"""
from slot import *
paint.update(granit='bcb9ad',kvader='a4a295',sand='c2baa7',kant='d3d0c3',lys='e6e5db',kalk='d6d3c7',sokkel='85867f',glas='435761',skygge='222b2e',port='384149',kobber='855c41',tag='636b6a',blik='979e9a',ir='78a59b',morkir='456965',guld='c5a366',bronze='507669',grus='c3b39c',sti='d9d3c3',flise='c4c0b4',graes='8e9f74',haek='546f45',bund='dcd8cb',vand='6fa2a1',hvid='f8f6e8',trae='b68557',eg='84563a',stol='9e7042',roed='7a3628',loft='e2ded1',tavle='35655c')
paint.update(ur='80a79e',sort='182728',vindue='536570',stal='d7dcd8',glasloft='587685',lysning='718e99',mahogni='764933',moseeg='72503c',taeppe='73928c',blade='789057',birk='93a76b',maling='27598a',mark='b29f6a',glasvaeg='587782',krone='607c4f',glasdoer='324751',ler='a96146')
# Local building helpers
def lines(m,n,x1,y1,x2,y2,z1,z2,r):
 d=sqrt((x2-x1)**2+(y2-y1)**2+(z2-z1)**2)
 return cyl(m,n,x1,y1,z1,r,d,axis=[(x2-x1)/d,(y2-y1)/d,(z2-z1)/d])
def bays(b,delta,num,side=False):
 if num>1:repeat(b,0 if side else delta,delta if side else 0,0,num,'Gentagelse')
def window(u,v,sign,z,w,h,side=False,mat='glas',trim='stal',divider=False,sill=True):
 # Murhuller markeres med et mørkt falsefelt, karm, glas og fremspringende sålbænk.
 def plane(m,n,a,b,d,r,shift=0):
  return stripe(m,n,u-a/2+shift,u+a/2+shift,v+sign*d,v+sign*r,z+b[0],z+b[1],side)
 obs=[plane('skygge','Fals',w+.09,(-.045,h+.045),0,.044),plane(trim,'Ramme',w,(0,h),.044,.088),
      plane(mat,'Glas',w-.146,(.068,h-.068),.088,.106)]
 if sill:obs.append(plane('kobber','Sålbænk',w+.13,(-.092,-.041),.003,.214))
 if divider:obs.append(plane(trim,'Post',.05,(.063,h-.063),.105,.136,-w*.22))
 return obs
def win(u,p,num,v,s,z,w,h,side=False,**kw):
 obs=window(u,v,s,z,w,h,side,**kw)
 bays(obs,p,num,side)
def curtain(u,v,sign,z,w,h,side,num,levels,mat='glasvaeg',fr='stal',minor=True):
 stripe(mat,'Glasfelt',u-w/2,u+w/2,v,v+.086*sign,z,z+h,side)
 for a in levels+[0,h]:
  stripe(fr,'Tværsprosse',u-w/2-.05,u+w/2+.05,v+.078*sign,v+.19*sign,z+a-.049,z+a+.049,side)
 p=w/num
 ob=stripe(fr,'Vinduespost',u-w/2-.054,u-w/2+.054,v+.076*sign,v+.215*sign,z-.05,z+h+.05,side)
 bays(ob,p,num+1,side)
 if minor:
  ob=stripe('blik','Sprosse',u-w/2+p/2-.026,u-w/2+p/2+.026,v+.081*sign,v+.131*sign,z,z+h,side)
  bays(ob,p,num,side)
def railing(u,v,z,w,side=False,h=1.04,mat='stal',step=.24,simple=False):
 def q(a,b,c,d,h,j):
  return stripe(mat,'Værn',a,b,c,d,h,j,side)
 q(u-w/2,u+w/2,v-.034,v+.034,z+h-.066,z+h)
 q(u-w/2,u+w/2,v-.021,v+.021,z+.09,z+.128)
 steps=ceil(w/step)
 ob=q(u-w/2-.017,u-w/2+.017,v-.019,v+.019,z,z+h-.047)
 bays(ob,w/steps,steps+1,side)
def ring(m,n,x,y,z,w,d,b,h):
 return [block(m,n,x,y+s*(d-b)/2,z,w,b,h) for s in (-1,1)]+[block(m,n,x+s*(w-b)/2,y,z,b,d-2*b,h) for s in (-1,1)]
def mansard(x,y,w,d,z,b=2.46,rise=1.11,flat=True):
 # shallow pitched copper verge, with a plane or an open strip at its centre
 for s in (-1,1):
  a=x+s*w/2;u=a-s*b;r=y+s*d/2;v=r-s*b
  p=[(a,y-d/2),(a,y+d/2),(u,y+d/2-b),(u,y-d/2+b)]
  q=[(x-w/2,r),(x+w/2,r),(x+w/2-b,v),(x-w/2+b,v)]
  for i,t in enumerate((p,q)):
   if i==0:
    poly0=[(a,y-d/2),(a,y+d/2),(a-s*.25,y+d/2-.25),(a-s*.25,y-d/2+.25)]
   else:poly0=[(x-w/2,r),(x+w/2,r),(x+w/2-.25,r-s*.25),(x-w/2+.25,r-s*.25)]
   end=[(a-s*(b-.25),y-d/2+b-.25),(a-s*(b-.25),y+d/2-b+.25),t[2],t[3]] if i==0 else [(x-w/2+b-.25,r-s*(b-.25)),(x+w/2-b+.25,r-s*(b-.25)),t[2],t[3]]
   loft('ir','Kobberkant',poly0,z,end,z+rise)
 ring('morkir','Drypnæse',x,y,z-.13,w+.06,d+.06,.17,.13)
 if flat:block('tag','Tagpap',x,y,z-.06,w-2*b+.15,d-2*b+.15,.39)
# Støbt tårn, 6 selvstændige balkondæk, spinkle lodrette stolper, to 7 m urskiver.
X,Y=53.86,-54.78
W,D=9.54,11.46
record('kerne','Tårnets kerne')
block('granit','Tårnstamme',X,Y,0,6.36,7.36,54.86)
block('kvader','Sokkel',X,Y,0,6.92,7.5,.74)
for s in [-1,1]:
 for z in [3.4,11.14,20.13,29.07,38.18,47.26]:
  win(Y+.55,0,1,X+3.18*s,s,z,3.8,.74,True,trim='blik',sill=False)
 for z in [9.56,18.48,27.43,36.37,45.32]:
  window(X,Y+s*3.68,s,z,1.04,2.1,mat='glasdoer',sill=False)
record('ramme','Betonskelettet')
cmd('parameters.add',name='Taarnhoejde',expression='60 mm',comment='Overkant af den åbne betonramme')
for i in [-1,1]:
 for j in [-1,1]:
  for dx,dy in [(W/2-.14,D/2-.14),(.95,D/2-.14),(W/2-.14,1.83)]:
   make('box','lys','Betonsøjle',corner=[X+i*dx-.14,Y+j*dy-.14,0],length=.28,width=.28,height='Taarnhoejde - 0.26 mm')
for h in [9.05,18.02,26.99,35.96,44.93,53.9]:
 ring('kant','Balkondæk',X,Y,h,W-.08,D-.08,1.575,.48)
 for s in (-1,1):
  block('kant','Dækkant',X,Y+s*(D/2-1.77),h,6.31,.43,.46)
  railing(X,Y+s*(D/2-.211),h+.48,W-.41,step=.39)
  railing(Y,X+s*(W/2-.211),h+.48,D-.41,True,step=.39)
for s in [-1,1]:
 make('box','lys','Topbjælke',corner=[X-W/2,Y+s*(D-.28)/2-.14,'Taarnhoejde - 0.26 mm'],length=W,width=.28,height=.26)
 make('box','lys','Topbjælke',corner=[X+s*(W-.28)/2-.14,Y-D/2+.28,'Taarnhoejde - 0.26 mm'],length=.28,width=D-.56,height=.26)
 block('kant','Tværdrager',X+s*.95,Y,59.42,.19,D-.5,.24)
record('spil','Klokkespillet')
block('port','Platform',X,Y,54.82,6.72,7.71,.19)
for s in [-1,1]:
 for i in [-1,1]:block('skygge','Støtte',X+i*2.85,Y+s*3.32,54.98,.17,.17,2.17)
block('tag','Lydtag',X,Y,57.12,7.14,8.46,.21)
block('morkir','Dækplade',X,Y,57.33,7.33,8.65,.133)
for i,n in enumerate([5,6,6,7,7,8,9]):
 y=Y-3.18+i*1.06;r=.52-i*.046
 block('skygge','Åg',X,y,56.72,6.3,.141,.35)
 x=X-2.68
 b=spin('bronze','Klokke',x,y,[(0,56.72),(r*.48,56.72),(r*.66,56.72-r*.35),(r*.77,56.72-r*1.3),(r,56.72-r*1.59),(r,56.72-r*1.73),(r*.85,56.72-r*1.73),(r*.54,56.72-r*.7),(0,56.72-r*.7)])
 bays([b,ball('guld','Knebel',x,y,56.72-r*1.65,r*.195)],5.36/(n-1),n)
for s,tag in [(-1,'sydur'),(1,'nordur')]:
 record(tag,'Uret mod Banegårdspladsen' if s<0 else 'Uret mod Rådhuspladsen')
 z=35.28;y=Y+s*(D/2+.06);axis=[0,s,0]
 cyl('skygge','Kant',X,y,z,3.5,.17,axis=axis)
 cyl('ur','Urskive',X,y+s*.17,z,3.465,.037,axis=axis)
 for j in range(60):
  a=radians(j*6);h=.49 if j%5==0 else .109;w=.045 if j%5==0 else .022
  def pt(t,b):return (X+s*(sin(a)*t+cos(a)*b),z+cos(a)*t-sin(a)*b)
  pts=[pt(t,b) for t,b in [(3.3-h,-w),(3.3-h,w),(3.3,w),(3.3,-w)]]
  vertical('morkir' if j%5 else 'bronze','Minut' if j%5 else 'Time',pts,min(y+s*.207,y+s*.257),.05)
 # Aflæsningen er 10.10. Fortegnene spejles for de to sider.
 for a,r,w,t,name in [(305,2.5,.119,.283,'Lilleviser'),(60,3,.084,.359,'Storeviser')]:
  a=radians(a)
  def pt(h,b):return (X-s*(sin(a)*h+cos(a)*b),z+cos(a)*h-sin(a)*b)
  pts=[pt(-.86,-w*.64),pt(-.86,w*.64),pt(.14,w),pt(r,w*.47),pt(r,-w*.47),pt(.14,-w)]
  vertical('sort',name,pts,min(y+s*t,y+s*(t+.06)),.06)
 cyl('sort','Aksel',X,y+s*.18,z,.167,.32,axis=axis)
 cyl('guld','Nav',X,y+s*.50,z,.056,.02,axis=axis)
# Den lave, hvælvede fløj og vinduer langs Park Allé.
record('lav','Lavfløjen')
box('granit','Ekspedition',48.52,64.72,-96.86,-66.59,0,12.41)
box('granit','Tværstykke',54.5,64.72,-66.59,-60.58,0,12.41)
box('granit','Etage',58.71,64.72,-60.58,-58.58,0,12.41)
box('sokkel','Sokkel',48.49,64.76,-96.89,-66.59,0,.53)
for u,v,sg,n,z0 in [(-95.285,64.72,1,11,0),(-95.285,48.52,-1,8,3.55)]:
 step=3.495
 for z,h,mat in [(1.37,1.8,'glas'),(4.53,3.22,'glasvaeg'),(9.46,2.52,'vindue')]:
  if z<z0:continue
  win(u,step,n,v,sg,z,2.94 if h>2 else 1.99,h,True,trim='kobber',mat=mat)
  if z>4:
   ob=stripe('kant','Overkarm',u-1.47,u+1.47,v,v+sg*.152,z+h-.53,z+h-.47,True)
   bays(ob,step,n,True)
 bays(stripe('kalk','StøbtSøjle',u-step/2-.138,u-step/2+.138,v,v+sg*.115,z0,12.41,True),step,n+1,True)
 for z in [3.7,8.48]:stripe('lys','Bjælke',u-step/2,u+step*(n-.5),v,v+sg*.13,z,z+.23,True)
# Gavlen mod Agnete og Havmanden
for z,h,w in [(1.42,1.57,1.87),(4.5,3.23,3.18),(9.46,1.77,1.87)]:
 win(59.78 if z<2 else 56.16,3.58,2 if z<2 else 3,-96.86,-1,z,w,h,trim='stal',mat='glasvaeg')
window(56.13,-96.86,-1,.38,2.4,2.76,mat='glasdoer',divider=True)
for xx in [50.86,54.38,57.96,61.54,64.65]:
 box('kalk','Gavlpille',xx-.106,xx+.106,-97,-96.86,.42,12.37)
for z in [3.75,8.48]:box('kalk','Bånd',54.38,64.7,-97,-96.86,z,z+.2)
for i in range(3):block('flise','Trin',56.2,-97.64+i*.15,.12*i,3.7,.34,.12)
def cap(x):
 return 12.41+1.02*(1-((x-56.62)/8.1)**2)
def partarch(x1,x2,y,d,dark=False):
 pts=[x1+(x2-x1)*i/16 for i in range(17)]
 base=[(x,cap(x)-.02) for x in pts]
 if dark:
  vertical('ir','Kobberbue',base+[(x,cap(x)+.149) for x in reversed(pts)],y,d)
 else:
  vertical('granit','Gavlbue',[(x1,12.395),(x2,12.395)]+[(x,cap(x)) for x in reversed(pts)],y,d)
for dark in [False,True]:
 if dark:record('bue','Det hvælvede kobbertag')
 partarch(48.52,64.72,-96.86,30.27,dark)
 partarch(54.5,64.72,-66.59,6.01,dark)
 partarch(58.71,64.72,-60.58,2,dark)
for x in [48.52,64.72]:
 block('morkir','Rende',x,-81.725 if x<50 else -77.72,12.36,.24,30.32 if x<50 else 38.38,.21)
for j in range(24):
 x=48.85+j*.68
 v=-66.59 if x<54.5 else -60.58 if x<58.71 else -58.58
 box('morkir','Fals',x-.021,x+.021,-96.86,v,cap(x)+.122,cap(x)+.189)
cyl('blik','Aftræk',51.66,-93.14,13.07,.62,.34)
cyl('morkir','Hat',51.66,-93.14,13.41,.7,.11)
# Højfløjen. Kontorgangens to åbne sider er med i geometrien.
record('hoej','Panoptikonfløjen')
box('granit','Parkside',35.4,42.59,-66.59,.01,0,23.34)
box('granit','Gadeside',47.3,54.5,-48.98,.01,0,23.34)
box('granit','Tårnretur',47.3,49.015,-60.58,-48.98,0,23.34)
box('granit','Sydretur',47.3,54.5,-66.59,-60.58,0,23.34)
box('kvader','Fundament',42.59,47.3,-66.59,.01,0,3.4)
box('moseeg','Midtergang',42.59,47.3,-66.58,.01,3.4,3.52)
for v,s,u,n in [(35.4,-1,-64.75,21),(54.5,1,-45.85,15)]:
 for j,z in enumerate([.66,4.52,8.42,12.32,16.22,20.12]):
  if s<0 and j==0:n0=13;start=-45.85
  else:n0=n;start=u
  win(start,3.15,n0,v,s,z,1.93,1.8,True,mat=('glas','vindue','glas','glasvaeg','glas','vindue')[j])
  bays(stripe('kvader','Brystning',start-.989,start+.989,v,v+s*.035,z-.89 if z>1 else .27,z-.1,True),3.15,n0,True)
 for z in [.33,23.16]:
  stripe('sokkel','Murkant',u-1.6,u+(n-1)*3.15+1.67,v,v+s*.089,z,z+.16,True)
for s in [-1,1]:
 x=44.945+s*2.355
 box('trae','Bøg',x,x-s*.069,-66.5,-.05,3.5,23.35)
 for j,z in enumerate([3.52,7.42,11.32,15.22,19.12]):
  if j>0:
   stripe('lys','Svalegang',-66.46,-.04,x,x-s*1.26,z-.21,z,True)
   # Åbne værn med lodrette stave og to underlister
   for h in [.14,.98]:stripe('guld' if h>.5 else 'stal','Håndliste',-66.46,-.04,x-s*1.2,x-s*1.26,z+h,z+h+.064,True)
   bays(block('stal','Stander',x-s*1.23,-66.3,z,.048,.045,1.02),.67,99,True)
  obs=[stripe('eg','Dør',-65.46,-64.52,x-s*.067,x-s*.12,z,z+2.42,True),
      stripe('loft','Lampe',-64.13,-63.7,x-s*.068,x-s*.18,z+2.07,z+2.24,True)]
  bays(obs,3.15,21,True)
curtain(44.945,-66.55,-1,3.43,5.23,19.47,False,4,[3.2,3.92,7.1,7.82,11,11.72,14.9,15.62,18.79],minor=False)
curtain(44.945,-.2,1,3.48,4.71,19.41,False,4,[3.94,7.84,11.74,15.64])
for z in [7.4,11.3,15.2,19.1]:
 block('kant','Altan',41.52,-67.43,z-.25,3.22,1.75,.25)
 railing(41.52,-68.25,z,3.19,step=.176)
 for xx in [39.96,43.08]:railing(-67.4,xx,z,1.63,True,step=.17)
for z in [3.5,7.4,11.3,15.2,19.1]:
 box('kant','Tværbro',42.56,47.31,-66.55,-64.5,z-.23,z)
 box('kant','Tværbro',42.56,47.31,-3,-.13,z-.23,z)
# Det lave fremspring mod Park Allé
box('kvader','Fremspring',54.5,57.5,-49,-44,0,3.34)
block('ir','Udhæng',56,-46.5,3.34,3.34,5.3,.24)
curtain(-46.5,57.5,1,.29,4.52,2.9,True,4,[2.27],mat='glasdoer')
box('granit','TaghusVest',35.4,42.59,.01,10.64,19.1,23.34)
box('granit','TaghusØst',47.3,54.5,.01,10.64,19.1,23.34)
box('granit','TaghusGavl',42.59,47.3,10.24,10.64,19.1,23.34)
curtain(44.945,10.64,1,20.23,4,2.38,False,4,[],minor=False)
for v,s in [(35.4,-1),(54.5,1)]:win(2,3.15,3,v,s,20.12,1.93,1.8,True)
record('stribe','Ovenlys over kontorgangen')
# to tagrender omkring glasstriben
for x,w in [(40.05,4.83),(49.87,4.98)]:
 if x<45:box('tag','Tagflade',37.5,42.81,-64.44,8.5,23.34,24.26)
 else:
  box('tag','Tagflade',47.08,52.4,-48.97,8.5,23.34,24.26)
  box('tag','Tagflade',47.08,49.04,-60.58,-48.97,23.34,24.26)
  box('tag','Tagflade',47.08,52.4,-64.44,-60.58,23.34,24.26)
for x,s,v,r in [(35.4,1,-66.59,10.64),(54.5,-1,-48.97,10.64),(54.5,-1,-66.59,-60.58)]:
 a=[(x,23.34),(x+2.31*s,24.5),(x+2.31*s,23.34)]
 vertical('ir','Tagkant',a,v,r-v)
 box('morkir','Tagrende',x-s*.08,x+s*.16,v,r,23.18,23.36)
for v,s in [(-66.59,1),(10.64,-1)]:
 vertical('ir','Valm',[(v,23.34),(v+s*2.2,24.52),(v+s*2.2,23.34)],37.7,14.5,True)
box('glasloft','Ovenlys',42.74,47.12,-64.44,8.46,23.64,23.87)
for x in [42.79,44.93,47.07]:block('blik','Rygliste',x,-27.99,23.86,.113,72.93,.137)
bays(block('blik','Opsprosning',44.93,-64.39,23.858,4.46,.079,.12),1.58,47,True)
for x in [42.76,47.12]:block('kant','Lysning',x,-28,23.3,.19,73,.96)
block('blik','Lem',40.41,6.23,24.26,2.22,2.4,.29)
# Hovedfløjens vægdele, med frit spænd mellem de to kontorbånd.
record('hoved','Hovedfløjen')
box('granit','Nordmur',0,35.42,26.01,32.95,0,19.86)
box('granit','Sydmur',0,35.4,0,7.03,0,19.86)
box('granit','Nordøst',54.1,64.1,0,32.95,0,19.86)
box('granit','Sydgang',35.4,54.1,.07,6.91,0,19.12)
box('sokkel','Vestgavl',0,.47,7.03,26.01,0,3.48)
for z in [4.57,8.52,12.49,16.49]:
 for j in [1,-1]:
  y=32.95 if j==1 else 0
  win(2.12,3.15,11,y,j,z,1.95,1.82,mat='glas' if z!=12.49 else 'vindue')
  win(55.67,3.15,3,y,j,z,1.95,1.82)
  for start,n in [(2.12,11),(55.67,3)]:
   bays(block('kvader','Marmorbrystning',start,y+.02*j,z-.93,1.98,.049,.82),3.15,n)
for z in [.74,4.57,8.52,12.49,16.49]:
 win(2.18,3.15,10,64.1,1,z,1.97,1.82,True,mat='vindue' if z in (4.57,16.49) else 'glas')
 bays(block('kvader','Marmorbrystning',64.119,2.18,max(.15,z-.94),.045,1.99,.43 if z<1 else .82),3.15,10,True)
win(55.67,3.15,3,0,-1,.74,1.95,1.8)
box('sokkel','Sokkel',64.08,64.19,.08,32.95,0,.4)
# Glasgavl mod Frederiks Allé og de små altaner
curtain(16.52,0,-1,3.48,18.98,15.79,True,9,[2.93,3.77,7.14,7.92,11.06,11.86,14.61],minor=False)
for i in [-1,1]:
 for j in [0,1,2]:
  y=16.52+i*(3.52+2.065*j)
  block('kant','Gavlsøjle',-.237,y,3.48,.29,.135,15.91)
for z in [7.54,11.48,15.42]:
 block('kant','Balkon',-.94,6.74,z-.215,1.9,4.31,.215)
 railing(6.74,-1.80,z,4.26,True,step=.165)
 for y in (4.66,8.83):railing(-.95,y,z,1.8,step=.151)
for y in (2.12,29.24):
 for z in [4.5,8.47,12.41,16.46]:
  window(y,0,-1,z,.34,1.17,True,sill=False)
box('granit','Overligger',0,.42,7.03,26.01,19.27,19.86)
# Den fremskudte byrådssal ved den hævede ankomst.
record('indgang','Hovedindgangen')
box('granit','Vestside',35.43,35.96,32.94,37.48,3.49,15.33)
box('granit','Østside',53.58,54.1,32.94,37.48,3.49,15.33)
box('granit','Marmorfront',35.96,53.58,32.93,35.69,7.53,15.31)
box('kant','Altandæk',35.44,54.08,35.32,37.55,7.47,7.74)
box('kant','Altanloft',35.4,54.1,35.59,37.64,15.14,15.47)
box('tag','Udhæng',35.38,54.17,32.94,37.71,15.47,15.58)
for i in [35.87,41.47,42.04,47.51,48.08,53.69]:
 block('kant','Søjle',i,37.24,3.47,.26,.38,12.04)
for i in [38.72,44.78,50.83]:
 window(i,35.69,1,7.77,3.21,4.33,trim='kobber',mat='glasvaeg',divider=True)
 block('kobber','Tværpost',i,35.835,10.22,3.25,.071,.082)
 railing(i,37.51,7.74,5.78,step=.179)
 block('kant','Overlys',i,37.49,15.5,.55,.31,.29)
curtain(44.78,33.09,1,3.54,17.73,3.86,False,9,[2.88],mat='glasdoer',minor=False)
for x in [40.3,44.78,49.26]:
 window(x,33.332,1,3.56,2.87,2.68,False,mat='glasdoer',sill=False)
 block('stal','Midterpost',x,33.502,3.56,.061,.14,2.67)
 for s in (-1,1):cyl('guld','Dørgreb',x+s*.2,33.57,4.45,.025,.64)
for x in (41.76,47.81):
 cyl('port','Skilt',x,37.51,7.32,.56,.117,axis=[0,1,0])
 block('guld','Emblem',x,37.639,7.22,.184,.032,.24)
for x in (36.77,52.73):lines('stal','Stang',x,37.54,x,38.79,7.61,14.58,.045)
for j in range(4):block('sand','Ankomsttrin',44.76,38.79-j*.34,3.02+j*.138,17.86,.34,.138)
for u in [38.67,43,46.6,50.9]:
 cyl('stal','Gelænder',u,38.7,3.09,.038,.86)
 lines('stal','Gelænder',u,38.82,u,37.49,3.96,4.51,.039)
# Den større hal med sidegallerier, bøgetræ og mørk parket.
record('hal','Rådhushallen')
box('sokkel','Dæk',.42,35.4,7.03,26.01,0,3.37)
box('moseeg','Moseeg',.38,35.4,7.03,26.01,3.37,3.52)
for v,s in [(7.03,1),(26.01,-1)]:
 box('trae','Akustikpanel',.22,35.4,v,v+s*.07,3.52,19.23)
 block('eg','Fodliste',17.81,v+s*.09,3.52,35.17,.052,.17)
 for j,z in enumerate([3.52,7.48,11.44,15.4]):
  n=5 if j==0 else 10
  step=6.3 if j==0 else 3.15
  a=3.12 if j==0 else 2.45
  obs=[block('eg','Dør',a,v+s*.106,z,1.05,.08,2.43),block('guld','Dørgreb',a+.31,v+s*.171,z+.99,.18,.065,.044),
       block('guld','Væglampe',a+1.25,v+s*.16,z+2.01,.26,.18,.37),block('hvid','Opalglas',a+1.25,v+s*.268,z+2.017,.19,.04,.356)]
  bays(obs,step,n)
  if j==0:continue
  block('loft','Svalegang',17.8,v+s*.978,z-.28,35.18,1.954,.28)
  # korte tilbagetrækninger ved hvert altanfag
  for i in [0,1,2,3]:
   p=.22+i*8.81
   pts=[(p,v+s*1.942),(p+8.8,v+s*1.942),(p+8.8,v+s*2.08),(p+7.61,v+s*2.08),(p+7.29,v+s*2.46),(p+.47,v+s*2.46),(p+.19,v+s*2.08),(p,v+s*2.08)]
   prism('lys','Fremspring',pts,z-.28,.28)
   railing(p+3.89,v+s*2.38,z,6.83,h=1.02,step=.305)
   railing(p+8.25,v+s*1.99,z,1.73,h=1.02,step=.285)
   for xx in [p+.45,p+7.33]:block('stal','Hjørne',xx,v+s*2.18,z+1,.05,.4,.041)
for y in (11.98,21.06):
 block('skygge','FriSøjle',33.57,y,3.52,.88,.92,15.8)
 block('lys','Søjlefelt',33.101,y,3.52,.09,.26,15.8)
# Små høje borde placeret i en linje langs rådhushallen
for i in range(3):
 x=13.08+5.33*i
 cyl('guld','Fod',x,16.48,3.52,.36,.065)
 cyl('stal','Søjlefod',x,16.48,3.585,.042,.956)
 cyl('sand','Bordplade',x,16.48,4.54,.574,.047)
for i in range(4):
 for j in [-1,1]:
  x=10.14+i*6.28;y=16.52+j*5.7
  cyl('guld','Ophæng',x,y,13.07,.028,5.98)
  block('hvid','Glaslampe',x,y,11.57,.58,.58,1.51)
  for z in [11.53,13.04]:block('guld','Lampekant',x,y,z,.635,.635,.065)
  for jj in [-1,1]:block('guld','Messing',x+.27,y+jj*.28,11.54,.034,.037,1.5)
# Trafikhallen. Rund trappe ned til parterret og løb til 1. sal.
record('trappe','Trafikhallen og trappen')
CX,CY=46.04,15.44
rout=3.94
box('flise','Parterre',35.4,54.10,6.91,33.04,0,.28)
for xx in [35.4,54.1]:
 if xx>50:box('trae','Panel',xx-.044,xx,6.98,32.92,.28,19.21)
for xa,xb,ya,yb in [(35.4,CX-rout,6.91,33.04),(CX+rout,54.1,6.91,33.04),(CX-rout,CX+rout,6.91,CY-rout),(CX-rout,CX+rout,CY+rout,33.04)]:
 box('moseeg','Repos',xa,xb,ya,yb,3.22,3.52)
for i in range(4):
 pts=[(CX+rout*cos(i*pi/2+j*pi/40),CY+rout*sin(i*pi/2+j*pi/40)) for j in range(21)]
 t=i*pi/2+pi/4
 pts.append((CX+sqrt(2)*rout*cos(t),CY+sqrt(2)*rout*sin(t)))
 prism('moseeg','Hulrand',pts,3.22,.3)
for j in range(21):
 a=-45+j*10
 z=.28+(j+1)*3.24/21
 pts=[(CX+r*cos(radians(a+da)),CY+r*sin(radians(a+da))) for r,da in [(2.22,0),(3.86,0),(3.86,10.08),(2.22,10.08)]]
 prism('moseeg','DrejetTrin',pts,z-.165,.165)
 for r in [2.26,3.78]:
  u,v=radians(a),radians(a+10)
  p,q=CX+r*cos(u),CY+r*sin(u)
  cyl('guld','Trappestav',p,q,z-.05,.037,1.075)
  lines('guld','Trappegreb',p,q,CX+r*cos(v),CY+r*sin(v),z+.972,z+1.126,.052)
for j in range(26):
 a=radians(165+150*j/26);b=a+radians(150/26);r=3.98
 x,y=CX+r*cos(a),CY+r*sin(a)
 cyl('guld','Stav',x,y,3.49,.029,1.08)
 lines('guld','Messinggreb',x,y,CX+r*cos(b),CY+r*sin(b),4.56,4.56,.052)
for x in [36.35,41.84,47.7,53.2]:
 for y in [19.25,25.9,32.1]:cyl('loft','Bæresøjle',x,y,.28,.194,7.28)
for j in range(24):
 y=9.09+j*.36;z=3.52+(j+1)*4.17/24
 block('moseeg','Hovedtrin',37.24,y,z-.19,2.42,.37,.19)
 for q in (-1,1):
  x=37.24+q*1.16
  cyl('stal','Stav',x,y,z-.03,.025,1.024)
  lines('guld','Gelænder',x,y-.18,x,y+.18,z+.92,z+1.094,.04)
block('kant','Repose',37.24,18.48,7.43,2.42,1.86,.26)
for z in [7.48,11.44,15.4]:
 block('loft','Galleri',44.73,8.04,z-.24,18.57,2.32,.24)
 railing(44.7,9.12,z,18,step=.265)
# Indervægge ved trappen. Vinduesfag og trædøre løber under gallerierne.
box('trae','Trappeside',35.41,54.055,6.912,7.011,3.5,19.1)
for z in [3.52,7.48,11.44,15.4]:
 for x in [39.76,43.04,46.32,49.6,52.88]:
  block('eg','Dør',x,7.074,z,1.16,.112,2.38)
  block('guld','Dørgreb',x-.39,7.15,z+.97,.165,.04,.034)
  block('lys','Dørlampe',x-.858,7.11,z+2.01,.26,.23,.365)
for y in [10.33,14.61,18.89,23.17,27.45,31.73]:
 block('eg','Dør',54.02,y,3.52,.092,1.22,2.381)
 block('guld','Dørgreb',53.96,y-.427,4.52,.042,.163,.043)
 block('lys','Dørlampe',53.96,y-1.024,5.63,.19,.28,.372)
# Visuelt sammenhængende rådhusur i hallen
cyl('guld','Urkrans',35.4,19.2,9.46,.74,.19,axis=[-1,0,0])
cyl('trae','Halur',35.21,19.2,9.46,.701,.07,axis=[-1,0,0])
for j in range(12):
 a=radians(j*30)
 lines('guld','Timemærke',35.117,19.2+.49*sin(a),35.117,19.2+.65*sin(a),9.46+.49*cos(a),9.46+.65*cos(a),.018)
for a,l in [(60,.63),(-55,.51)]:
 lines('lys','Viser',35.1,19.2,35.1,19.2+l*sin(radians(a)),9.46,9.46+l*cos(radians(a)),.03)
# Byrådssal. To buer af borde, stole og lamper. Paneler med skematiske billedfelter.
record('raad','Byrådssalen')
bx,by=44.76,25.88
box('loft','Dæk',35.42,54.1,18.86,32.96,7.36,7.636)
box('taeppe','Bykort',35.58,53.94,19,32.86,7.636,7.69)
for s in [-1,1]:
 x=bx+s*9.24
 block('mahogni','Panel',x,25.91,7.64,.18,14.12,7.95)
 for y in [20.4,22.64,28.76,31.05]:
  block('guld','Ramme',x-s*.137,y,9.21,.094,1.14,1.5)
  block('port','Billedfelt',x-s*.19,y,9.29,.033,.98,1.34)
  block('skygge','Motiv',x-s*.218,y,9.38,.025,.59,.63)
  cyl('mark','Motiv',x-s*.21,y,10.22,.172,.037,axis=[-s,0,0])
 for y in [19.42,21.56,23.71,27.7,29.88,32.06]:
  cyl('guld','Væglampe',x-s*.11,y,10.29,.17,.19,axis=[-s,0,0])
  ball('hvid','Opalglas',x-s*.3,y,10.29,.127)
block('mahogni','Panel',bx,18.94,7.55,18.31,.18,8.04)
block('maling','Vægmaleri',bx,18.797,7.67,18.25,.105,7.73)
block('maling','Vægmaleri',35.38,23.77,7.57,.108,10.07,8.02)
for z in [7.6,11.44]:
 block('lys','Svalegang',34.57,21.67,z-.23,1.52,6.53,.23)
 railing(21.67,33.85,z,6.48,True)
block('mahogni','Panel',bx,32.926,7.64,18.32,.08,7.95)
for i in [38.72,44.78,50.83]:
 window(i,32.877,-1,7.77,3.21,4.33,trim='eg',mat='lysning',divider=True)
 block('eg','Tværpost',i,32.73,10.22,3.25,.08,.08)
for x in [37.4,40.31,44.33,47.41,51.57]:
 block('guld','Ramme',x,19.079,9.14,1.21,.077,1.67)
 block('port','Billedfelt',x,19.14,9.22,1.056,.058,1.51)
 block('skygge','Motiv',x,19.18,9.29,.57,.03,.69)
 cyl('mark','Motiv',x,19.19,10.25,.166,.035,axis=[0,1,0])
x=bx+7.82
block('eg','Borgmesterbord',x,by,8.41,1.17,4.03,.099)
block('trae','Bordfront',x-.51,by,7.69,.105,3.97,.72)
block('eg','Stol',x+.705,by,7.69,.68,.94,1.48)
cyl('trae','Ryg',x+1.062,by,9.26,.801,.16,axis=[1,0,0])
block('trae','Ryg',x+1.14,by,8.3,.16,1.6,.96)
for s in [-1,1]:
 x=bx+4.49*s
 a=[block('eg','Bordplade',x,by,8.415,.8,.898,.065),
    block('trae','Bordfront',x-.37*s,by,7.74,.048,.8,.67),
    block('stol','Sæde',x+.775*s,by,8.137,.52,.56,.091),
    block('stol','Ryglæn',x+1*s,by,8.27,.063,.563,.44),
    block('roed','Navneskilt',x-.283*s,by,8.481,.04,.32,.073)]
 for j in [-1,1]:
  a.extend([block('eg','Stoleben',x+s*u,by+j*.256,7.69,.041,.045,h) for u,h in [(.53,.46),(1,1.048)]])
  a.append(block('eg','Bordben',x,by+j*.385,7.69,.57,.039,.726))
 move(a,[bx,by,0],15)
 around(a,bx,by,15,150)
for x in (38.66,42.71,46.79,50.86):
 for y in (22.81,28.94):
  cyl('stal','Wire',x,y,11.48,.014,4.13)
  cyl('lys','Pendel',x,y,11.42,.51,.099,.24)
  cyl('hvid','Glas',x,y,11.18,.146,.24)
  cyl('guld','Bund',x,y,11.16,.11,.041)
# Tag over kontorer og sal, aftageligt for at kunne kigge ind
record('tag','Hovedfløjens tag')
box('granit','Indgangsbånd',35.42,54.1,26.09,32.95,15.59,19.86)
win(36.77,3.15,6,32.95,1,16.49,1.95,1.82)
box('loft','Hvidt loft',35.59,53.93,19.03,32.89,15.49,15.59)
mansard(32.05,16.475,64.1,32.95,19.86,b=2.58,rise=1.13,flat=False)
for xa,xb,ya,yb in [(2.5,61.6,2.52,7.04),(2.5,61.6,26,30.43),(2.5,6.93,7.04,26),(56,61.6,7.04,26)]:
 box('tag','Tagpap',xa,xb,ya,yb,19.85,20.87)
box('loft','Loft',.3,7,7.03,26.01,19.24,19.86)
box('loft','Loft',54.1,56.02,7.03,26.01,19.24,19.86)
box('loft','Loft',35.42,54.1,18.81,26.09,15.59,19.86)
for i in [11.77,18.22,24.67,31.12,56.31]:block('blik','Ventil',i,28.74,20.86,1.33,1.49,.18)
record('shed','Hallens fire hvælv')
for i in range(4):
 x=6.9+i*6.45
 # flade parabolske buer og lodrette overlys ved fagene
 top=[(16.52+.949*j,20.01+1.45*(1-(j/10)**2)) for j in range(-10,11)]
 vertical('tag','Hvælv',top+[(y,z-.23) for y,z in reversed(top)],x,6.45,True)
 for s in [-1,1]:
  block('loft','Rem',x+3.225,16.52+s*9.4,19.16,6.45,.18,.84)
 vertical('lysning','Buet lysning',[(7.03,19.22),(26.01,19.22)]+list(reversed(top)),x,.138,True)
 block('loft','Bjælke',x+.14,16.52,18.78,.44,19,.49)
 for j in range(-9,10):
  block('loft','Sprosse',x+.06,16.52+.949*j,19.23,.22,.076,.674+1.43*(1-(j/10)**2))
 for k in [0,3.2,6.35]:
  vertical('blik','Søm',[(y,z+.051) for y,z in top]+[(y,z-.013) for y,z in reversed(top)],x+k,.064,True)
vertical('loft','Afslutning',[(7.03,19.21),(26.01,19.21)]+list(reversed(top)),32.72,.16,True)
record('lys','Ovenlys ved trappen')
box('glasloft','Glastag',32.88,56,7.03,26.01,19.84,20.13)
for z in [19.8,20.13]:
 bays(block('stal','Sprosse',32.91,16.52,z,.093,19.06,.079),1.65,15)
 bays(block('stal','Sprosse',44.43,7.06,z+.003,23.24,.099,.078),1.35,15,True)
ring('blik','Indfatning',44.44,16.52,19.57,23.21,19.03,.21,1.14)
# Et udsnit af omgivelserne med det højere terræn ved indgangen og i parken.
record('sokkel','Modelplade')
box('bund','Plade',-12,76,-112,56,-2.2,-.18)
box('flise','Terræn',-12,76,-112,56,-.18,0)
record('park','Rådhusparken')
box('sand','Skråning',-12,35.36,-95.88,-.08,0,2.95)
box('graes','Plæne',-12,35.36,-95.88,-.08,2.95,3.04)
box('sand','Skråning',35.36,48.48,-95.88,-66.63,0,2.95)
box('graes','Plæne',35.36,48.48,-95.88,-66.63,2.95,3.04)
box('sti','Langs huset',32.51,35.36,-95.88,-.09,3.04,3.081)
box('sti','Langs huset',35.36,48.48,-69.15,-66.63,3.04,3.081)
box('sti','Langs huset',45.74,48.48,-95.88,-69.15,3.04,3.081)
for y in [-86,-48,-11.4]:
 box('grus','Sti',-12,32.51,y-1.42,y+1.42,3.04,3.072)
box('grus','Sti',2,5,-95.88,-.08,3.045,3.084)
for i in range(19):
 block('flise','Parktrappe',33.96,-95.88-.31*(i+.5),0,3.03,.319,3.036-.159*i)
for y in [-88.41,-83.66,-50.36,-45.64,-13.76,-9.04]:
 block('haek','Hæk',15.34,y,3.04,16,.91,.85)
def trae(x,y,r,z=3.04):
 cyl('eg','Stamme',x,y,z,.076*r,r*1.28)
 # Facetterede kroner med to afsatser, som i en arkitektmodel.
 prism('krone','Løv',poly(x,y,r,9),z+r*1.12,r*.61)
 loft('blade','Krone',poly(x,y,r,9),z+1.73*r,poly(x,y,.71*r,9),z+2.49*r)
 loft('birk','Top',poly(x,y,.71*r,9),z+2.49*r,poly(x,y,.27*r,9),z+2.67*r)
for x,y,r in [(-6,-9,4),(-4,-24,5.25),(11,-21,3.89),(26,-31.44,3.68),(-7,-41,3.84),(14,-40,2.91),(-5.3,-57,4.46),(24,-61,3.24),(9,-69,4.83),(-6,-78,4.42),(25,-79,3.43),(39,-81,3.87),(3,-90,3.44),(-6,-92,2.94),(41,-92,2.36)]:
 trae(x,y,r)
record('plads','Rådhuspladsen')
box('sand','Forplads',-12,64.11,32.96,56,0,2.86)
box('flise','Forplads',-12,64.11,32.96,56,2.86,3.02)
box('flise','Gavlplads',-12,-.01,-.08,32.96,0,3.02)
for i in range(6):
 block('sand','Fuge',26,34.59+3.45*i,3.019,75,.08,.019)
for x,y,r in [(-7,1.44,3.034),(-7.3,29,3.72),(2.3,50.43,2.62),(17.65,50.77,3.05),(30,50.61,2.57)]:
 trae(x,y,r,3.02)
# De stynede trærækker foran gavlen, med fri passage i midten
for y in [6.8,10,13.2,19.6,22.8,26]:
 x=-6.93
 cyl('eg','Stamme',x,y,3.02,.18,4.5,.122)
 for j in [-1,1]:
  lines('eg','Gren',x,y,x+.38*j,y+.57*j,6.68,8.31,.081)
  cyl('krone','Krone',x+.38*j,y+.57*j,8.23,.57,4.82,.38)
  cyl('blade','Top',x+.38*j,y+.57*j,13.049,.38,.48,.12)
for x in (-7.27,8.35,21.99,44.78):
 cyl('stal','Flagstang',x,54.24,3.02,.087,12,.038)
 ball('guld','Top',x,54.24,15.12,.1)
for i in range(19):block('sand','Trin',64.11+.307*(i+.5),51.06,0,.309,9.88,2.86-.15*i)
vertical('flise','Rampe',[(64.11,0),(75.99,0),(64.11,3.02)],32.96,13.16)
record('spring','Springvandet')
# Kun bassin, sokkel og stiliserede figurer. Ikke en afstøbning af skulpturen.
cyl('kvader','Bassin',58,-104.5,.001,4.71,.42)
cyl('vand','Vandspejl',58,-104.5,.42,4.38,.032)
cyl('kvader','Sokkel',58,-104.5,.44,1,.75)
for s in [-1,1]:
 x=58+.33*s
 lines('bronze','Figur',x,-104.5,x+s*.27,-104.54,1.14,2.47+s*.16,.243)
 ball('bronze','Figur',x+s*.27,-104.54,2.73+s*.16,.186)
 lines('bronze','Figur',x+s*.24,-104.54,58,-104.37,2.36,2.6,.083)
