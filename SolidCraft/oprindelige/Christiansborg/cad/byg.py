from slot import *
record('kirke','Slotskirken')
kx=-113.2
block('kalk','Kirkemur',kx,-3.2,0,28.4,60,20.5)
for z,w,h,m in [(0,.25,1,'sokkel'),(11,.22,.33,'kant'),(19,.35,.42,'kant'),(20,.65,.56,'lys')]:
 block(m,'Baand',kx,-3.2,z,28.4+w,60+w,h)
hip('tag','Kirkevalm',kx,-3.2,20.56,28.85,60.5,3.98,.32,30)
for s in [-1,1]:
 x=kx+s*14.2
 for u,n in [(-29.6,3),(-14,1),(-8.1,3),(7.7,1),(14,3)]:
  row(u,4.75,n,x,s,3.2,1.9,4.05,True,False,3,rim='sokkel')
  if n!=3 or u!=-8.1:row(u,4.75,n,x,s,11.44,1.9,5.1,True,False,3,rim='sokkel')
 row(-3.2,0,1,x,s,11.45,7.3,4.1,True,True,1,rim='sokkel')
row(kx-10,5,5,-33.2,-1,3.2,2,4.05,detail=3,rim='sokkel')
row(kx-10,5,5,-33.2,-1,11.45,2,5.1,detail=3,rim='sokkel')
for i in range(6):block('sand','Kirketrappe',kx,30.2+.22*i,.2*i,14.4-.26*i,6.8-.62*i,.2)
row(kx,0,1,26.8,1,1.2,3.2,6.2,m='port',detail=3)
row(kx,0,1,26.8,1,9,3.7,2,arched=True,detail=1)
cols=[]
for z,r,h in [(1.2,.89,.34),(1.54,.8,.25),(1.79,.65,9.3),(11.09,.77,.44),(11.53,.92,.35)]:
 cols.append(cyl('lys','Jonisk' if z==1.79 else 'Kapitæl',kx-5.67,30.1,z,r,h))
repeat(cols,3.78,0,0,4)
for z,w,d,h,m in [(11.88,13.63,4.5,.4,'kant'),(12.28,13.3,4.2,1.58,'kalk'),(13.86,14.2,4.9,.45,'lys')]:
 block(m,'Portikus',kx,26.8+d/2,z,w,d,h)
vertical('kalk','Tempelgavl',[(kx-7.1,14.31),(kx+7.1,14.31),(kx,16.98)],26.8,4.83)
vertical('tag','Gavltag',[(kx-7.48,14.38),(kx,17.22),(kx+7.48,14.38),(kx+7.48,14.12),(kx,16.96),(kx-7.48,14.12)],26.8,5.12)
record('kuppel','Kirkekuplen')
ky=-3.6
cyl('kalk','Tambur',kx,ky,21.5,11.52,4.1)
cyl('sokkel','Gesims',kx,ky,25.32,11.79,.47)
cyl('tag','Fodring',kx,ky,25.79,11.88,.34)
spin('tag','Kalot',kx,ky,[(0,26.13),(11.65,26.13),(10.86,27.23),(9.63,28.37),(8.2,29.24),(6.5,30.01),(4.5,30.6),(2.28,31.0),(.86,31.14),(0,31.14)])
cyl('ir','Lanterne',kx,ky,31.14,1.04,.36)
cyl('guld','Top',kx,ky,31.5,.19,1.1)

# Shaft, open viewing gallery, octagonal lantern and three crowns.
record('taarn','Tårnet')
cmd('parameters.add',name='Topkote',expression='106 mm',comment='Øverste punkt på vindfløjen')
def portal(x,y,w,d,h,span,opening,m='granit',z=0):
 for s in (-1,1):
  box(m,'Murpille',x+s*span/2,x+s*w/2,y,y+d,z,z+h)
 door(m,'Hvælv',x,y,z,span,opening,h,d,False,span*.42)
portal(0,-8.6,18.4,17.2,33.6,5.4,8.2)
for s in [-1,1]:
 for x in [5.37,7.45]:
  block('kvader','Pilaster',x*s,-8.85,0,1.61,.62,32.8)
  for z,h in [(0,1.28),(7.7,.45),(21,.34),(31.8,1.19)]:
   block('sand','Kapitæl',x*s,-8.97,z,1.89,.8,h)
 box('sand','Portalben',s*2.7,s*3.93,-9.41,-8.6,0,6.1)
 block('kvader','Portalbase',s*3.3,-9.15,0,1.66,1.2,1.45)
 block('sand','Kragsten',s*3.3,-9.15,5.5,1.7,1.3,.57)
 for z in [13,23.5]:
  row(-5.4,5.4,3,s*9.2,s,z,2.1,3.54,True,True,2)
for z in [11,19,27]:
 row(0,0,1,-8.6,-1,z,2.5,3.7,detail=2)
 block('sand','Balkon',0,-9.22,z-.63,4.4,1.45,.57)
 block('kvader','Brystning',0,-9.83,z-.11,4.4,.28,.8)
vertical('sand','Portalbue',[(-3.9,8.7),(3.9,8.7)]+arc(0,7.8,5.8,2.48),-9.38,.8)
for z,w,h,m in [(32.75,18.96,.82,'kvader'),(33.57,19.65,1.02,'sand'),(34.59,19.1,1.5,'granit'),(36.09,20.2,.72,'kant'),(36.81,20.65,.43,'kvader'),(37.24,18.05,1.48,'sand'),(38.72,16.9,.46,'ir')]:
 block(m,'Taarnkrans',0,0,z,w,w,h)
for s in [-1,1]:
 for side in [False,True]:
  a=stripe('sand','Konsol',-8.99,-8.02,9.45*s,9.97*s,34.59,36.09,side)
  repeat(a,0 if side else 1.89,1.89 if side else 0,0,10)
tier('blik','Afsats',39.18,8.62,1.12,8.23)
tier('kobber','Liste',40.3,8.32,.62)
# central openings through both axes
for sx in [-1,1]:
 for sy in [-1,1]:
  pts=[(x*sx,y*sy) for x,y in [(2.15,2.15),(6.81,2.15),(6.81,5.45),(5.45,6.81),(2.15,6.81)]]
  prism('kobber','Udsigtspille',pts,40.92,15.46)
  ball('ir','Hjørnekugle',sx*6.37,sy*6.37,39.68,.81)
for s in [-1,1]:
 for side in [False,True]:
  door('kobber','Udsigtsbue',0,2.15 if s==1 else -6.81,40.92,4.3,11.44,15.46,4.66,side)
  stripe('blik','Værn',-2.15,2.15,s*6.8,s*6.61,42.01,42.24,side)
  a=stripe('kobber','Baluster',-1.94,-1.82,s*6.78,s*6.65,40.92,42.01,side)
  repeat(a,0 if side else .47,.47 if side else 0,0,9)
  for k in [-1,1]:
   for i in [3.32,4.94]:
    stripe('blik','Lisén',i*k-.51,i*k+.51,s*6.81,s*7.19,40.92,56.35,side)
    for z in [41,54.2]:
     stripe('ir','Baand',i*k-.69,i*k+.69,s*6.81,s*7.36,z,z+.52,side)
block('kobber','Dæk',0,0,54.4,4.3,4.3,1.98)
for z,r,h,r2,m in [(56.38,9.36,.74,None,'blik'),(57.12,9.55,.65,9.61,'kobber'),(57.77,9.1,1.42,7.8,'kobber'),(59.19,7.8,.5,None,'ir'),(59.69,7.55,3.68,6.79,'kobber'),(63.37,6.79,1.9,5.97,'kobber'),(65.27,5.97,1.59,4.73,'kobber'),(66.86,4.83,1.09,None,'blik'),(67.95,4.48,.57,None,'ir')]:
 tier(m,'Spirfod',z,r,h,r2)
around([cyl('sand','Okulus',0,-6.76,62.2,.92,.4,axis=[0,-1,0]),cyl('skygge','Okulusglas',0,-7.16,62.2,.64,.06,axis=[0,-1,0])],0,0,8)
around([cyl('kobber','Lanterneben',3.65,0,68.52,.59,7.5),cyl('ir','Lanternefod',3.65,0,68.52,.78,.62),cyl('blik','Lanternekant',3.65,0,75.2,.76,.82)],0,0,8)
cyl('kobber','Midterstok',0,0,68.52,.34,7.5)
for z,r,h,r2,m in [(76.02,4.68,.59,None,'ir'),(76.61,4.72,.47,None,'kobber'),(77.08,4.33,1.48,3.52,'kobber'),(78.56,3.52,1.58,3.24,'blik'),(80.14,3.68,.55,None,'ir'),(80.69,3.26,1.11,2.66,'kobber'),(81.8,2.69,2.76,None,'kobber'),(84.56,2.99,.64,None,'ir'),(85.2,2.91,1.28,1.48,'kobber')]:
 tier(m,'Lanternespir',z,r,h,r2)
cyl('ir','Kroneaksel',0,0,86.48,.21,16.02)
for j,(z,r) in enumerate([(86.48,2.59),(92.58,1.97),(97.37,1.56)]):
 cyl('guld','Krone',0,0,z,r*.72,r*.73,r)
 cyl('ir','Kronering',0,0,z+.7*r,r*1.03,r*.17)
 around([cyl('guld','Tak',r*.92,0,z+r*.86,r*.21,r*.56,r*.079),ball('guld','Perle',r*.92,0,z+r*1.43,r*.13)],0,0,8)
 ball('guld','Rigsæble',0,0,z+1.49*r,.32*r)
make('cylinder','guld','Vindfløj',base=[0,0,102.5],radius=.19,height='Topkote - 102.5 mm')
make('box','guld','Fane',corner=[-3.1,-.105,'Topkote - 2.7 mm'],length=3.1,width=.21,height=1.28)
make('cylinder','guld','Pil',base=[0,0,'Topkote - 2.1 mm'],radius=.105,height=3.3,axis=[1,0,0])
make('sphere','guld','Topkugle',center=[0,0,'Topkote - 0.27 mm'],radius=.27)

# Window rhythm after reference photos. Separate spandrels above open portals.
def front(u,step,n,v,sg,side=False,grand=False,window0=True):
 if window0:row(u,step,n,v,sg,3.04,2.14,3.52,side,True,2)
 if grand:
  row(u,step,n,v,sg,10.12,2.48,6.45,side,True,2)
  a=stripe('sand','Slutsten',u-.32,u+.32,v+sg*.03,v+sg*.34,16.54,17.26,side)
  repeat(a,0 if side else step,step if side else 0,0,n)
 else:
  row(u,step,n,v,sg,10.24,2.09,4.24,side,False,2)
  row(u,step,n,v,sg,15.95,1.81,1.63,side,False,1)
 row(u,step,n,v,sg,19.65,2.06,3.53,side,False,2)
 row(u,step,n,v,sg,.65,1.78,1.05,side)
def trim(u1,u2,v,s,side=False):
 for z,h,th,m in [(0,.51,.28,'kvader'),(2.16,.22,.21,'sand'),(8.34,.42,.49,'kvader'),(8.76,.46,.74,'sand'),(9.22,.19,.38,'kvader'),(18.48,.29,.26,'sand'),(24.68,.37,.31,'kvader'),(25.05,.51,.65,'sand'),(25.56,.24,.84,'kvader')]:
  stripe(m,'Facadebaand',u1,u2,v,v+s*th,z,z+h,side)
def pilasters(u,step,n,v,s,side=False):
 obs=[]
 for z,h,w,d,m in [(9.41,15.26,1.26,.36,'granit'),(9.41,1.1,1.74,.51,'kvader'),(23.37,.52,1.61,.53,'sand'),(23.89,.78,1.8,.56,'kvader')]:
  obs.append(stripe(m,'Pilaster',u-w/2,u+w/2,v,v+s*d,z,z+h,side))
 repeat(obs,0 if side else step,step if side else 0,0,n)
def dormer(u,step,n,v,s,side=False,z=25.8):
 # Dormer sills sit just behind the cornice. The little arched roofs
 # return far enough to touch even the shallower slope of the main wing.
 p=v-s*.12
 obs=[arch('blik','Kvist',u,min(p,p-4.45*s),z,2.65,3.37,4.45,side,1.12),
      arch('glas','Kvistglas',u,min(p,p+s*.11),z+.46,1.95,2.49,.11,side,.87),
      stripe('kobber','Kvistfod',u-1.42,u+1.42,p-s*.77,p+s*.22,z+.28,z+.46,side)]
 repeat(obs,0 if side else step,step if side else 0,0,n)
def chimney(x,y,z):
 block('kvader','Skorsten',x,y,z,2.09,2.09,2.1)
 block('sand','Skorstenskrave',x,y,z+1.93,2.55,2.55,.37)
 for s in [-1,1]:
  repeat(cyl('skygge','Rør',x+s*.52,y-.5,z+2.3,.28,.45),0,1,0,2)

record('kongeport','Slotspladsfløjen')
portal(0,8.6,68.8,17.2,25.8,5.4,8.2)
for s in [-1,1]:
 box('granit','Gaardmur',9.2*s,34.4*s,-1,8.6,0,25.8)
 trim(3.92*s,34.4*s,25.8,1)
 trim(9.2*s,34.4*s,-1,-1)
 front(s*6.12,5.25*s,6,25.8,1,grand=True)
 front(s*12.47,4.76*s,5,-1,-1)
 pilasters(4.23*s,5.14*s,3,25.8,1)
 dormer(6*s,5.25*s,6,25.8,1)
 dormer(12.6*s,4.8*s,5,-1,-1)
 for x in [3.65,5.27]:
  cyl('sand','Portsøjle',x*s,26.76,0,.65,8.29)
  for z in [0,7.53]:cyl('kvader','Base',x*s,26.76,z,.86,.81)
 block('sand','Portal',s*3.47,26.23,0,1.5,1.01,6)
vertical('sand','Portbue',[(-4.3,8.39),(4.3,8.39)]+arc(0,8.6,5.7,2.64),25.8,1.48)
for z,w,d,h,m in [(8.34,13.4,2.36,.63,'kvader'),(8.97,13.89,2.54,.47,'sand'),(9.44,14.18,2.75,.28,'kant'),(10.89,14.18,.32,.25,'sand')]:
 block(m,'Tronsalsbalkon',0,25.8+(d/2 if d>1 else 2.59),z,w,d,h)
repeat(block('granit','Baluster',-6.75,28.39,9.72,.23,.26,1.17),.54,0,0,26)
row(0,0,1,25.8,1,9.75,3.19,6.86,arched=True,detail=2)
row(0,0,1,25.8,1,19.65,2.2,3.5,detail=2)
loft('tag','Hovedtag',rect(0,12.42,68.8,28.08),25.8,rect(0,15.73,68.8,.4),37.66)
# parapet over the principal entrance
block('kvader','Fronton',0,25.13,25.8,18.3,1.32,1.21)
block('sand','Frontonliste',0,25.28,27.01,18.54,1.7,.32)
# A stylised cartouche below the ridge and mouldings above the piano nobile.
for s in [-1,1]:
 for j in range(6):
  xx=s*(6.12+5.25*j)
  block('sand','Gavlfod',xx,26.18,16.86,3.82,.85,.25)
  vertical('kvader','Vinduesgavl',[(xx-1.91,17.11),(xx+1.91,17.11),(xx,18.39)],25.8,.66)
 block('kvader','Balkonstøtte',s*1.98,26.24,9.71,.69,.82,8.29)
 block('sand','Portalfrise',s*1.98,26.31,18,.97,1.22,.55)
 block('kvader','Konsolfod',s*5.69,26.9,7.65,1.66,2.12,.69)
for j in range(5):block('sand','Kartouchefod',0,25.5,27.33+.31*j,9.4-1.56*j,1.05,.31)
cyl('kvader','Skjold',0,26.12,28.33,1.32,.36,axis=[0,1,0])
cyl('sand','Skjoldfelt',0,26.48,28.33,1.01,.12,axis=[0,1,0])
for s in [-1,1]:
 ball('sand','Vase',s*8.14,25.17,27.93,.66)
 chimney(s*24.9,15.73,36.64)

for s in [-1,1]:
 record('nord' if s<0 else 'syd','Kongefløjen' if s<0 else 'Folketingsfløjen')
 # Arch through the side wing along X
 outer=s*58;inner=s*34.4;mid=s*46.2
 gate=-27.2 if s>0 else -23.6
 for y1,y2 in [(-95.4,gate-2.35),(gate+2.35,25.8)]:
  box('granit','Langmur',inner,outer,y1,y2,0,25.8)
  trim(y1,y2,outer,s,True)
 door('granit','Sideport',gate,min(inner,outer),0,4.7,7.2,25.8,23.6,True)
 for q in [-1,1]:
  stripe('kvader','Portvange',gate+q*2.35,gate+q*4.68,outer,outer+s*1.1,0,8.44,True)
  for k in [3,4.04]:
   cyl('sand','Portstøtte',outer+s*1.39,gate+q*k,0,.46,7.75)
   ball('sand','Konsol',outer+s*1.49,gate+q*k,7.78,.6)
 for z,h,dep,w,m in [(8.41,.63,2.3,11.6,'kvader'),(9.04,.34,2.63,12.34,'sand'),(10.48,.22,2.6,11.6,'kant')]:
  stripe(m,'Balkon',gate-w/2,gate+w/2,outer,outer+s*dep,z,z+h,True)
 repeat(block('kvader','Rækværk',outer+s*2.48,gate-5.67,9.38,.26,.23,1.1),0,.54,0,22)
 # Long faces, outside and courtyard
 for a,b,n in [(-92.85,gate-6.1,13),(gate+6,23,10)]:
  step=(b-a)/(n-1)
  front(a,step,n,outer,s,True,False)
  dormer(a,step,n,outer,s,True)
 front(gate,0,1,outer,s,True,True,False)
 pilasters(gate-3.72,7.44,2,outer,s,True)
 for a,b,n in [(-57.8,gate-4.8,6),(gate+4.8,-3.7,5)]:
  front(a,(b-a)/(n-1),n,inner,-s,True,s<0)
  dormer(a,(b-a)/(n-1),n,inner,-s,True)
 trim(-60.4,gate-2.35,inner,-s,True);trim(gate+2.35,-1,inner,-s,True)
 # Projecting courtyard rooms with a balustraded flat roof
 box('granit','Trappehus',19*s,inner,-79.2,-60.4,0,25.8)
 for v,sign in [(-79.2,-1),(-60.4,1)]:
  front(s*21.6,4.94*s,3,v,sign)
  trim(s*19,s*34.4,v,sign)
 front(-75.9,5.84,3,19*s,-s,True)
 trim(-79.2,-60.4,19*s,-s,True)
 block('tag','FladtTag',s*26.7,-69.8,25.8,15.87,19.2,.42)
 for v in [-78.94,-60.66]:
  block('sand','Balustrade',s*26.7,v,27.27,15.49,.43,.27)
  repeat(block('kvader','Balustre',s*19.4,v,26.22,.22,.3,1.05),s*.695,0,0,22)
 block('sand','Balustrade',s*19.28,-69.8,27.27,.45,18.65,.27)
 repeat(block('kvader','Balustre',s*19.28,-78.32,26.22,.3,.22,1.05),0,.71,0,25)
 # Projecting end with five great bays toward the horse ground
 box('granit','Endefløj',28.4*s,inner,-95.4,-79.2,0,25.8)
 front(s*31.72,0,1,-95.4,-1)
 front(s*37.49,s*5.77,3,-95.4,-1,grand=True)
 front(s*54.8,0,1,-95.4,-1)
 # Raised centre bay and the three window hoods on each return
 block('kvader','Attika',s*43.2,-95.48,25.8,19.5,1.36,1.14)
 block('sand','Attikagesims',s*43.2,-95.54,26.94,19.91,1.59,.23)
 for x in [37.49,43.26,49.03]:
  xx=s*x
  vertical('kvader','Vinduesgavl',[(xx-1.89,17.04),(xx+1.89,17.04),(xx,18.3)],-96.01,.61)
  block('sand','Gavlfod',xx,-95.77,16.9,3.88,.84,.27)
 pilasters(s*34.2,s*5.98,4,-95.4,-1)
 trim(s*28.4,s*58,-95.4,-1)
 front(-91.4,4.08,3,28.4*s,-s,True)
 trim(-95.4,-79.2,28.4*s,-s,True)
 dormer(s*37.49,5.77*s,3,-95.4,-1,z=26.87)
 # Shallow convex front façade, five facets
 xx=[34.4,39.12,43.84,48.56,53.28,58];yy=[25.8,27.34,28.12,28.12,27.34,25.8]
 def bow(extra):
  return [(s*34.4,24.65),(s*58,24.65)]+[(s*x,y+extra) for x,y in reversed(list(zip(xx,yy)))]
 prism('granit','Buefacade',bow(0),0,25.8)
 for z,h,t in [(2.16,.2,.3),(8.34,.83,.62),(18.46,.39,.33),(25,.8,.69)]:
  prism('sand','Buegesims',bow(t),z,h)
 for i in range(5):
  x=s*(xx[i]+2.36);y=(yy[i]+yy[i+1])/2
  ang=degrees(atan((yy[i+1]-yy[i])/(4.72*s)))
  for z,h,w,rd in [(.69,1.05,1.8,False),(3,3.48,2.24,True),(10.12,6.55,2.46,True),(19.65,3.55,2.14,False)]:
   obs=row(x,0,1,y,1,z,w,h,False,rd,1)
   if abs(ang)>.1:move(obs,[x,y,0],ang)
 dormer(s*41.48,s*4.72,3,28.12,1)
 # Pitched copper roof and return hips.
 hip('tag','Mansardfod',mid,-34.5,25.8,24.68,122.99,4.87,19.5,117.81)
 hip('tag','Sidetag',mid,-34.5,30.67,19.69,118,7.04,.54,101.17)
 block('blik','Mansardliste',mid,-34.5,30.59,20.33,118.31,.27)
 block('blik','Gesimskant',s*43.2,-86.97,30.59,26.23,13.89,.27)
 hip('tag','Endemansard',s*43.2,-86.97,25.8,30.77,18.32,4.87,25.59,13.14)
 hip('tag','Valm',s*43.2,-86.97,30.67,25.78,13.33,7.01,8.74,.4)
 loft('tag','Hjørnetag',rect(mid,17.21,24.09,22.94),25.8,rect(mid,15.7,2.2,.29),37.67)
 loft('tag','Tilslutning',rect(s*40.49,12.42,12.3,28.08),25.8,rect(s*40.49,15.73,12.3,.4),37.66)
 for y in [-82,-43,-5,14]:chimney(mid,y,36.75)
 for k in [34.2,40.18,46.16,52.14]:
  cyl('kvader','Vasefod',s*k,-95.27,27.17,.58,.5)
  ball('sand','Tagvase',s*k,-95.27,27.88,.65)
  cyl('kvader','Vasetop',s*k,-95.27,28.46,.28,.6,.07)

# Løngange and lower cross connections
for s in [-1,1]:
 record('kirkgang' if s<0 else 'minister','Kirkeløngangen' if s<0 else 'Ministergangen')
 x=78.5*s
 # raised cross passage
 portal(x,7.42,41,12.94,13.58,7.36,7.46,'kalk')
 for q in (-1,1):
  for z,h,m in [(7.58,.36,'sokkel'),(12.83,.26,'kant'),(13.45,.49,'lys')]:
   if q==1:block(m,'Baand',x,13.89,z,41,13.63,h)
  v=20.36 if q==1 else 7.42
  row(x-17.5,4.375,9,v,q,8.55,2.14,3.37,detail=2,rim='kant')
  for k in (-1,1):
   row(x+k*7.9,k*4.29,3,v,q,2.85,2.06,3.43,arched=True,detail=1,rim='kant')
   block('sokkel','Portben',x+k*4.22,v+q*.17,0,1.08,.41,5.12)
 hip('ir','Løngangstag',x,13.89,13.94,41,13.66,1.22,29,.46)
 record('ret' if s<0 else 'passage','Højesterets indgang' if s<0 else 'Forbindelsesbygningen')
 end=69.7 if s<0 else 98
 y=-89.16
 # arches under low connection, separate spans
 if s==1:
  arcades(62,7.67,5,y,8.48,13.4,5.12,6.83,False)
  box('kalk','Gavl',58,59.44,y,y+8.48,0,13.4)
  for v,q in [(y,-1),(y+8.48,1)]:row(60.4,4.39,9,v,q,9.3,1.89,2.65,detail=2,rim='kant')
 else:
  portal(-64,y,12,12.86,13.4,6.7,7.38,'kalk')
  for v,q in [(y,-1),(y+12.86,1)]:row(-67.9,3.89,3,v,q,9.3,1.89,2.65,detail=2,rim='kant')
  block('kalk','Retsbygning',-77.32,-81.03,0,14.64,16.26,13.58)
  block('kant','Hovedgesims',-77.32,-81.03,13.58,15.3,16.87,.5)
  hip('ir','Retsbygningstag',-77.32,-81.03,14.08,14.6,16.3,1.03,1.2,2.6)
  for i in range(8):block('sand','Rets trappe',-77.32,-69.32-.22*i,.22*i,12.9-.33*i,7.16-.44*i,.22)
  row(-77.32,0,1,-72.9,1,1.76,3.75,6.52,arched=True,m='port',detail=2)
  for k in [-1,1]:
   for i in [3.2,5.25]:
    cyl('lys','Retsøjle',-77.32+k*i,-71.8,1.76,.52,8.49)
    cyl('sand','Kapitæl',-77.32+k*i,-71.8,9.77,.74,.54)
  block('kant','Overligger',-77.32,-71.77,10.25,13,2.6,1.4)
  vertical('lys','Tempelgavl',[(-83.98,11.65),(-70.66,11.65),(-77.32,14.58)],-72.9,2.58)
  row(-85.97,4.71,3,-84.64,-1,3.42,2.48,5.67,True,True,2)
 w=end-58;d=8.48 if s==1 else 12.86
 block('kant','Gesims',s*(58+w/2),y+d/2,13.4,w,d+.68,.48)
 block('morkir','Fladtag',s*(58+w/2),y+d/2,13.88,w,d+.27,.37)

# Riding school and theatre. Columns and archways enclose a deep arcade.
for s in [-1,1]:
 record('ridehus' if s<0 else 'teater','Ridehuset' if s<0 else 'Hofteatret og staldene')
 x=72.6*s
 box('kalk','Halmur',s*60.5,s*84.7,-206.4,-139.8,0,13.68)
 for z,h,w,m in [(0,1.1,24.42,'sokkel'),(7.21,.39,24.87,'sand'),(12.75,.41,24.89,'kant'),(13.24,.49,25.14,'lys')]:
  block(m,'Gesims',x,-173.1,z,w,67.1,h)
 hip('ir','Tagfod',x,-173.1,13.73,25.16,67.65,3.78,20.24,62.73)
 hip('ir','Kobbervalm',x,-173.1,17.51,20.49,63,7.08,.45,41.6)
 block('morkir','Tagryg',x,-173.1,24.59,.48,41.78,.24)
 for sg in (-1,1):
  v=60.5*s if sg==-s else 84.7*s
  row(-203.55,5.075,13,v,sg,8.28,2.69,3.91,True,True,3,rim='kant')
  row(-203.55,5.075,13,v,sg,1.28,2.51,4.77,True,True,2,rim='sokkel')
  pil=[]
  for z,h,w,d,m in [(0,1.33,1.4,.51,'sokkel'),(1.33,10.9,.98,.35,'kalk'),(12.23,.56,1.5,.51,'kant')]:
   pil.append(stripe(m,'Lisén',-201.06-w/2,-201.06+w/2,v,v+d*sg,z,z+h,True))
  repeat(pil,0,5.075,0,12)
 for v,q in [(-206.4,-1),(-139.8,1)]:
  row(x-9,4.5,5,v,q,8,2.32,3.74,False,True,1,rim='kant')
  row(x-9,4.5,5,v,q,1.6,2.54,4.5,False,True,1)
 for vv in [-193.35,-152.8]:
  block('morkir','Røgfang',x,vv,23.22,1.66,1.87,2.68 if s<0 else 3.42)
  block('kant','Røgkrave',x,vv,25.9 if s<0 else 26.64,1.98,2.13,.31)
 # Lower arcade with projecting centre bay
 arcades(-203.55,5.075,13,57.05 if s>0 else -58.2,1.15,6.12,3.76,5.66,True)
 for z,h,m in [(6.12,.17,'kant'),(6.29,.17,'sand'),(6.46,.14,'morkir')]:
  block(m,'Arkadegesims',s*58.61,-173.1,z,4.21,66.92,h)
 for y in [-204.9,-141.3]:
  block('kalk','Endeparti',s*58.78,y,0,3.46,2.8,6.12)
 record('nordstald' if s<0 else 'sydstald','Nordre stald' if s<0 else 'Søndre stald')
 # recessed shoulder of the wings
 box('kalk','Staldmur',s*69.65,s*84.7,-139.8,-89.16,0,10.36)
 block('kant','Staldgesims',s*77.175,-114.48,10.36,15.46,50.82,.47)
 hip('ir','Staldtag',s*77.175,-114.48,10.83,15.56,50.82,2.17 if s<0 else 2.72,.44,38.21)
 for sg,v in [(-s,s*69.65),(s,s*84.7)]:
  row(-136.63,4.92,10,v,sg,1.37,2.33,4.44,True,True,2,rim='kant')
  row(-136.63,4.92,10,v,sg,7.39,1.73,1.98,True,False,1,rim='kant')
 arcades(-137.25,4.8,10,65.86 if s>0 else -66.92,1.06,6.18,3.54,5.63,True)
 block('kant','Staldarkade',s*67.68,-114.45,6.18,4.72,50.7,.26)
 block('morkir','Arkadeblik',s*67.68,-114.45,6.44,4.72,50.7,.16)
 # quadrant fillet where the recessed stable meets the hall
 for z,h,m in [(0,6.18,'kalk'),(6.18,.26,'kant'),(6.44,.16,'ir')]:
  pts=[(s*57,-139.8),(s*67,-139.8),(s*67,-130.8)]
  pts+=[(s*(57+9*cos(i*pi/28)),-130.8-9*sin(i*pi/28)) for i in range(14)]
  prism(m,'Hjørnebue',pts,z,h)

for s in [-1,1]:
 record('buenord' if s<0 else 'buesyd','Nordre buegang' if s<0 else 'Søndre buegang')
 # Quarter-ring masonry and ridge carried around the canal end
 x=s*42.5;y=-206.4;a=180 if s==-1 else 270
 def quadrant(m,n,pts):
  return spin(m,n,x,y,pts,90,a+90)
 for z,h,lo,hi,m in [(0,6.42,22.94,42.2,'kalk'),(0,.84,22.83,42.41,'sokkel'),(6.42,.61,20.33,42.6,'kant'),(7.03,.47,20.6,42.47,'sand')]:
  quadrant(m,'Krumfløj',[(lo,z),(hi,z),(hi,z+h),(lo,z+h)])
 quadrant('ir','Buestaldstag',[(21.8,7.5),(42.43,7.5),(38.6,10.56),(32.5,13.32),(25,10.56)])
 quadrant('morkir','Rygning',[(32.21,13.18),(32.77,13.18),(32.77,13.52),(32.21,13.52)])
 # faceted colonnade built around the exact arc
 def cycle(obs,n):
  move(obs,[x,y,0],a+45/n)
  around(obs,x,y,n,90-90/n)
 cycle([door('kalk','Bue',y,x+20.71,0,3.37,5.93,6.42,1.19,True),
        block('kalk','Pille',x+21.33,y+2.06,0,1.28,.92,6.42),
        block('kant','Kragsten',x+21.33,y+2.06,4.01,1.63,1.16,.33),
        arch('skygge','Port',y,x+22.72,.05,3.06,5.3,.24,True)],8)
 cycle([arch('kant','Bueramme',y,x+42.14,1.0,2.52,4.47,.23,True),
        arch('glas','Rude',y,x+42.37,1.2,2.17,4.08,.055,True),
        block('sokkel','Lisén',x+42.23,y+2.56,.84,.38,.76,5.58)],13)
 # low return
 block('kalk','Overgang',39.5*s,-239.03,0,6.1,18.86,7.16)
 block('kant','Gesims',39.5*s,-239.03,7.16,6.35,19.37,.46)
 hip('ir','Overgangstag',39.5*s,-239.03,7.62,6.34,19.22,5.61,6.18,1.14)
 record('pavnord' if s<0 else 'pavsyd','Nordre pavillon' if s<0 else 'Søndre pavillon')
 x=7.85*s
 portal(x,-253.6,6.9,6.59,8.32,3.25,5.91,'kalk')
 for q in [-1,1]:
  for v in [-253.69,-247]:
   block('sokkel','Vange',x+q*2.39,v,0,1.27,.53,7.6)
   block('kant','Vangefod',x+q*2.39,v,.48,1.58,.65,.41)
 block('kant','Kronegesims',x,-250.3,7.65,7.19,7.01,.57)
 block('sokkel','Attika',x,-250.3,8.22,6.66,6.45,.69)
 hip('sand','Kartouche',x,-250.3,8.91,6.43,5.83,1.76,3.07,2.44)
 ball('kant','Våben',x,-250.3,10.84,1.25)
 for k in [-1,1]:
  ball('sand','Volut',x+k*1.63,-250.3,10.17,.77)
  ball('kant','Buste',x+k*1.4,-250.3,11.02,.41)
 cyl('guld','Topkrone',x,-250.3,12.01,.37,.57,.65)
 box('kalk','Fløj',11.3*s,36.57*s,-253.23,-238.8,0,6.99)
 for v,q in [(-253.23,-1),(-238.8,1)]:
  row(s*13.72,s*4.08,6,v,q,1.31,2.29,4.35,False,q==1,3,rim='kant')
  repeat(block('sokkel','Lisén',s*15.72,v,0,.68,.43,6.77),4.08*s,0,0,5)
 for z,h,w,m in [(0,.69,14.74,'sokkel'),(6.76,.49,15.05,'lys'),(7.25,.78,14.64,'sand'),(8.03,.24,14.87,'kant')]:
  block(m,'Baand',23.94*s,-246,z,25.32,w,h)
 hip('tag','Pavillontag',s*23.94,-246,8.27,24.78,14.4,.5,14.98,.5)
record('bro','Marmorbroen')
for v,w in [(-258.9,7.8),(-269.6,9.3),(-280.3,7.8)]:
 door('kalk','Brohvælv',v,-6.8,-3.65,w,3.12,3.44,13.6,True,2.32)
for y1,y2 in [(-255,-253.6),(-264.95,-262.8),(-276.4,-274.25),(-285.6,-284.2)]:
 box('sokkel','Bropille',-6.8,6.8,y1,y2,-3.65,-.21)
block('flise','Brodæk',0,-269.6,-.21,14.37,32,.31)
for s in [-1,1]:
 for z,h,w in [(.1,.23,.69),(1.04,.21,.76)]:
  block('kant','Brystning',6.67*s,-269.6,z,w,32,h)
 repeat(block('kalk','Baluster',6.67*s,-285.22,.33,.41,.26,.71),0,.576,0,55)
 for y in [-254.36,-263.98,-275.28,-284.87]:
  block('sand','Post',6.67*s,y,.23,.91,1.6,.96)
  cyl('kant','Medaljon',6.8*s,y,-1.34,.75,.22,axis=[s,0,0])
  cyl('sand','Profil',7.02*s,y,-1.34,.54,.11,axis=[s,0,0])

# Terraces, gardens, and representative equestrian monuments
record('gaard','Indre Slotsgård')
block('flise','Gaard',0,-46.8,-.25,68.79,91.6,.27)
for s in [-1,1]:
 for x in [4.51,13.81,23.26]:
  for z,w,h,m in [(0,2.2,.72,'kvader'),(.72,1.75,4.44,'granit'),(5.16,2.11,.45,'sand'),(5.61,1.68,.37,'kvader')]:
   block(m,'Gitterpille',s*x,-87,z,w,w,h)
  ball('sand','Stenkugle',s*x,-87,6.5,.58)
 for aa,bb in [(5.47,12.85),(14.77,22.3),(24.17,28.36)]:
  for z in [.26,3.51,3.88]:box('skygge','Skinne',aa*s,bb*s,-87.08,-86.92,z,z+.16)
  n=round((bb-aa)/.33)
  repeat(block('skygge','Gitter',s*aa,-87,0,.105,.1,4.34),s*(bb-aa)/n,0,0,n)
 for k in [9.58,18.64]:block('sti','Langs',s*k,-36,.02,1.3,63,.02)
 for y in [-13,-32,-51]:block('sti','Tværs',s*16.57,y,.04,32.96,1.25,.016)
 block('sti','Tværs',s*9.39,-70,.04,18.6,1.25,.016)
def statue(y,s):
 # simple bronze equestrian silhouette, front legs and turned neck
 for z,w,d,h,m in [(0,4.85,7.1,.41,'sand'),(.41,4.04,6.31,.55,'kvader'),(.96,3.37,5.48,2.86,'granit'),(3.82,3.7,5.96,.29,'sand'),(4.11,2.52,4.76,.18,'bronze')]:
  block(m,'Sokkel',0,y,z,w,d,h)
 profile=[(-2.51,4.84),(-1.93,6.56),(-1.65,6.81),(.77,6.94),(1.63,8.34),(2.32,8.25),(2.94,7.52),(2.68,7.27),(1.94,7.47),(1.48,6.13),(.98,5.86),(-1.55,5.78),(-2.09,4.66)]
 vertical('bronze','Hest',[(y+t*s,z) for t,z in profile],-.46,.92,True)
 for q in [-1,1]:
  for j in [-1,1]:
   b=block('bronze','Ben',q*.37,y+j*1.25,4.29,.21,.22,1.83)
   move(b,[0,y+j*1.25,6.04],q*j*8,[1,0,0])
  block('bronze','Stigbøjle',q*.56,y+.03,5.8,.26,.35,1.34)
 cyl('bronze','Rytter',0,y,6.94,.37,1.01,.47)
 ball('bronze','Hoved',0,y,8.31,.36)
 cyl('bronze','Hat',0,y,8.58,.44,.17)
record('bane','Ridebanen')
# curved sand field
def arena(z,x,y,w,d,r,th,m):
 pts=[]
 for i,(dx,dy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  for j in range(7):
   t=pi/2*(i+j/6)
   pts.append((x+dx*(w*.5-r)+r*cos(t),y+dy*(d*.5-r)+r*sin(t)))
 prism(m,'Ridebane',pts,z,th)
arena(-.12,0,-184,94,83,17,.19,'sti')
arena(.07,0,-184,89.4,78.4,15,.07,'grus')
for s in [-1,1]:
 block('grus','Fold',s*24.4,-131.42,-.07,38.39,17.92,.17)
 for v in [-122.61,-140.16]:
  repeat(block('morkir','Hegn',s*5.33,v,.1,.18,.18,1.54),s*2.37,0,0,17)
  for z in [.64,1.32]:block('morkir','Lægte',s*24.34,v,z,38.1,.11,.14)
 for x in [5.33,43.25]:
  repeat(block('morkir','Hegn',s*x,-137.65,.1,.18,.18,1.54),0,2.5,0,6)
  for z in [.64,1.32]:block('morkir','Lægte',s*x,-131.37,z,.11,17.65,.14)
 for y,d in [(-180,50),(-136.6,22)]:
  block('haek','Hæk',s*48.4,y,0,1.6,d,2.08)
 for y in [-119,-229]:
  block('haek','Hæk',s*24.34,y,0,34,1.46,1.58)
 for y in [-201,-190,-179,-168,-157,-147,-136,-125]:
  cyl('trae','Stamme',s*50.5,y,0,.21,2.24)
  cyl('haek','Stynet træ',s*50.5,y,2.18,1.85,3.2,1.6)
  cyl('haek','Løv',s*50.5,y,5.38,1.6,.59,1.03)
statue(-109,-1)
record('plads','Slotspladsen')
# Semi-elliptical forecourt
pts=[(75*cos(t*pi/40),26+51*sin(t*pi/40)) for t in range(41)]
prism('flise','Slotsplads',pts,-.36,.37)
statue(67,1)
for s in [-1,1]:
 for i in range(24):
  t=.105+i*.059
  x=s*71.8*cos(t);y=26+48.2*sin(t)
  cyl('sokkel','Granitkuglebase',x,y,0,.73,.11)
  ball('granit','Granitkugle',x,y,.69,.66)

record('sokkel','Terræn')
# contoured exhibition base
pts=[(-135,36),(-134,-37),(-94,-37),(-94,-207)]
pts+=[(-42-52*cos(i*pi/32),-207-51*sin(i*pi/32)) for i in range(1,17)]
pts +=[(-20,-258),(-16,-253.6),(16,-253.6),(20,-258),(42,-258)]
pts+=[(42+52*sin(i*pi/32),-207-51*cos(i*pi/32)) for i in range(1,17)]
pts +=[(94,-98),(102,-96),(102,30),(81,36)]
pts +=[(81*cos(i*pi/32),36+47*sin(i*pi/32)) for i in range(1,17)]
prism('bund','Grund',pts,-4.06,3.09)
prism('sti','Belægning',pts,-.97,.94)
for s in [-1,1]:
 block('flise','Forplads',s*76.08,-35,-.06,35.87,88,.045)
 for j in range(5 if s>0 else 0):
  for k in range(1):
   x=87.65+6.27*k; y=-4-j*10.48
   cyl('trae','Stamme',s*x,y,0,.23,2.6)
   block('haek','Lind',s*x,y,2.6,3.78,4.32,4.57)

# Open section models. Separate from the building, using local coordinates.
def light(x,y,z):
 cyl('guld','Ophæng',x,y,z,.045,10-z)
 cyl('guld','Bæger',x,y,z,.38,.98,.14)
 for r,h in [(.69,.06),(.47,.71)]:
  around([ball('hvid','Prisme',x+r,y,z+h,.14),cyl('guld','Arm',x+r,y,z+h-.24,.046,.2)],x,y,8)
  cyl('guld','Ring',x,y,z+h-.23,r,.05)
 ball('hvid','Glas',x,y,z-.41,.27)
record('ridder','Riddersalen')
block('loft','Marmorgulv',0,0,-.31,40.8,14.8,.31)
# black & white floor pattern
for i in [-1,1]:
 for y in range(3):
  b=block('skygge','Marmor',-18.7,i*(.94+y*2.08),.001,1.26,1.26,.018)
  repeat(b,2.079,0,0,19)
 block('kvader','Frise',0,6.54*i,.001,39.58,.22,.022)
 block('kvader','Kant',19.66*i,0,.001,.21,13.3,.022)
for v,sg in [(7,-1),(-7,1)]:
 block('lys','Langvæg',0,v-sg*.2,0,40.8,.4,10)
 for z,h,d,m in [(.05,.24,.14,'sokkel'),(5.83,.24,.22,'kant'),(6.07,.21,.6,'hvid'),(7.23,.1,.76,'bronze'),(9.53,.2,.3,'kant'),(9.73,.27,.54,'hvid')]:
  block(m,'Kaminfrise',0,v+sg*d/2,z,40,d,h)
 repeat(block('bronze','Balustre',-19.8,v+sg*.52,6.28,.101,.1,.95),.312,0,0,128)
 for x in ([-17.2,-11.46,-5.73,0,5.73,11.46,17.2] if sg==1 else [i*4.4 for i in range(-4,5)]):
  block('eg','Gallerifelt',x,v+sg*.08,6.33,5.09 if sg==1 else 3.95,.16,3.03)
  if sg==-1:
   block('guld','Ramme',x,v+sg*.07,1.19,3.98,.14,4.38)
   block('roed','Gobelinfelt',x,v+sg*.16,1.26,3.84,.06,4.24)
  else:
   row(x,0,1,v,sg,.54,2.84,4.94,arched=True,detail=2,rim='kant')
   row(x,0,1,v+sg*.16,sg,7.44,2.46,1.72,detail=1,rim='kant')
  for xx in ([x-2.6,x+2.6] if sg==1 else [x-2.2]):
   block('hvid','Pilaster',xx,v+sg*.13,.09,.33,.31,5.64)
for s in [-1,1]:
 block('lys','Endevæg',s*20.2,0,0,.4,14,10)
 row(0,0,1,s*20,-s,.12,2.05,3.49,True,False,3,m='eg',rim='kant')
 for y in [-5.64,-3.16,3.16,5.64]:
  block('guld','Ramme',s*19.93,y,1.23,.14,2.34,4.38)
  block('roed','Gobelinfelt',s*19.84,y,1.3,.08,2.19,4.24)
 for y in [-4.16,4.16]:
  block('eg','Gallerifelt',s*19.88,y,6.33,.16,5.14,3.02)
 block('hvid','Balkon',s*19.67,0,6.07,.66,14,.21)
 block('bronze','Håndliste',s*19.37,0,7.23,.12,14,.1)
 repeat(block('bronze','Balustre',s*19.37,-6.8,6.28,.108,.103,.95),0,.308,0,45)
 block('hvid','Gesims',s*19.7,0,9.76,.6,14,.24)
for x in [-15,-5,5,15]:light(x,0,6.41)

record('salen','Folketingssalen')
block('stol','Tæppe',0,0,-.38,24,24,.38)
for s in [-1,1]:
 block('trae','Panel',s*11.74,0,0,.52,24,5.63)
 block('lys','Stuk',s*11.74,0,5.63,.52,24,7.62)
 for z in [4.57,7.26]:
  block('eg','Balkon',s*10.86,0,z,1.73,23.54,.21)
  block('trae','Balkonbrystning',s*10.12,0,z+.21,.26,23.54,.91)
  block('guld','Håndliste',s*10.12,0,z+1.12,.34,23.78,.09)
  repeat(block('trae','Loger',s*10.23,-10.59,z+1.21,.36,.33,1.46),0,3.53,0,7)
 for y in [-9.7,-6.47,-3.23,0,3.23,6.47,9.7]:
  block('eg','Spejl',s*11.41,y,.16,.17,2.88,4.23)
  block('trae','Panel',s*11.28,y,.37,.11,2.54,3.81)
  row(y,0,1,s*11.48,-s,9.42,1.79,2.77,True,True,1,rim='kant')
block('trae','Panelvæg',0,11.75,0,23,.5,6.1)
block('lys','Stukvæg',0,11.75,6.1,23,.5,7.15)
for x in [-8.41,-4.21,0,4.21,8.41]:
 row(x,0,1,11.5,-1,1.52,2.78,7.32,False,True,2,rim='loft')
 row(x,0,1,11.5,-1,9.69,2.42,2.4,detail=1,rim='kant')
for x in [-10.54,-6.33,-2.11,2.11,6.33,10.54]:
 block('eg','Pilaster',x,11.21,0,.79,.64,6.1)
 block('hvid','Pilaster',x,11.2,6.1,.83,.68,6.46)
 block('kant','Kapitæl',x,11.13,12.27,1.13,.91,.56)
for s in [-1,1]:
 block('trae','Ramme',s*6.28,10.77,4.2,3.14,.47,2.3)
 block('tavle','Skærm',s*6.28,10.51,4.34,2.86,.11,2)
block('eg','Podium',0,8.8,.02,8.26,4.24,.69)
for i in range(3):block('trae','Trin',0,5.78+i*.33,i*.24,3.2,.36,.24)
for x in [-2.7,0,2.7]:
 block('trae','Pult',x,7.38,.71,2.14,1.28,1.18)
 block('eg','Bordplade',x,7.38,1.89,2.23,1.39,.12)
 block('stol','Formandsstol',x,8.79,1.09,.79,.67,.29)
 block('trae','Ryglæn',x,9.11,1.09,.88,.18,1.65)
block('eg','Talerstol',2.4,5.79,0,1.39,1.28,1.24)
block('trae','Kant',2.4,5.79,1.24,1.56,1.42,.19)
# Open horseshoe with central aisle and green chairs
for i in range(6):
 r=2.84+i*1.155
 for start in [-4,-94]:
  spin('trae','Skrivepult',0,2.6,[(r,0),(r+.12,0),(r+.12,.73),(r+.45,.73),(r+.45,.82),(r-.055,.82),(r-.055,.73),(r,.73)],82,start)
  n=5+2*i
  obs=[block('stol','Stolesæde',r+.83,2.6,.39,.59,.56,.14),block('stol','Ryg',r+1.09,2.6,.43,.13,.56,.64),cyl('trae','Fod',r+.83,2.6,0,.116,.39)]
  move(obs,[0,2.6,0],start-78)
  around(obs,0,2.6,n,74)
  sg=1 if start==-4 else -1
  block('trae','Sidepult',sg*r,4.71,.69,.52,4.12,.13)
  block('trae','Pultfront',sg*(r-.19),4.71,.02,.12,4.12,.67)
  repeat([block('stol','Stolesæde',sg*(r+.61),3.2,.39,.58,.56,.14),block('stol','Ryg',sg*(r+.86),3.2,.43,.13,.56,.64),cyl('trae','Fod',sg*(r+.61),3.2,0,.116,.39)],0,.88,0,5)
for x in [-6,0,6]:
 light(x,2,8.31)
 cyl('guld','Lænke',x,2,10,.04,3.18)
for v in [8.14,-7.55]:
 for s in [-1,1]:
  block('trae','Galleripille',s*10.15,v,5.69,.45,.48,1.58)
# Removable gallery and ceilings are visible only at eye level in the viewer.
record('salluk','Folketingssalen · loft og bagvæg')
block('loft','Loft',0,0,13.25,24,24,.34)
block('trae','Bagvæg',0,-11.72,0,23,.54,8.3)
block('lys','Bagvæg',0,-11.72,8.3,23,.54,4.95)
for z in [4.57,7.26]:
 block('trae','Balkon',0,-10.9,z,22.72,1.69,.21)
 block('eg','Værn',0,-10.21,z+.21,20,.26,1)
 block('guld','Liste',0,-10.21,z+1.21,20,.3,.06)
 repeat(block('trae','Galleripille',-9.78,-10.19,z+1.27,.34,.36,1.42),3.26,0,0,7)
row(-8.56,4.28,5,-11.45,1,.1,2.52,3.88,detail=2,m='port',rim='eg')
row(-8.56,4.28,5,-11.45,1,9.42,2.2,2.77,arched=True,detail=2,rim='kant')
for j in range(7):
 repeat(block('kant','Kassette',-9,-9+3*j,13.16,2.88,2.86,.09),3,0,0,7)
 repeat(block('lys','Loftfelt',-9,-9+3*j,13.08,2.61,2.64,.08),3,0,0,7)
record('ridderluk','Riddersalen · loft')
block('loft','Stukloft',0,0,10,40.8,14.8,.31)
for j in range(3):
 repeat(block('kant','Kassette',-17.5,4.4*(j-1),9.87,4.78,4.19,.13),5,0,0,8)
 repeat(block('hvid','Stuk',-17.5,4.4*(j-1),9.81,4.59,4.02,.06),5,0,0,8)
 repeat(block('lys','Loftfelt',-17.5,4.4*(j-1),9.78,4.1,3.51,.03),5,0,0,8)
for x in [-15,-5,5,15]:
 cyl('guld','Roset',x,0,9.48,.76,.22,1.1)
 cyl('loft','Rosetkrans',x,0,9.70,1.23,.12)
if __name__=='__main__':build()
