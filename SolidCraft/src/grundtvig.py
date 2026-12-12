from base import *
init('grundtvig','Grundtvigs Kirke',[38,19],'tag taarn hvaelv',[0,0,17],150,[40,26])
paint.update(gulsten='d6bd93',pille='e6d1aa',klink='ba9a6f',mur='d3b88a',rodtag='ac563b',tag='97442c',glas='35404b',hvidt='fff7de')
baseplate(48,90,0,1.3,1,'graes')
b('flise',0,-.8,0,38.95,76,.08,'Kirkesti')
b('grus',0,-38.99,0,24,9,.14,'Forplads')
for s in [-1,1]:
 for j in range(5):b('graa',s*14.18,-31+j*1.25,.04,3.8,1.32,.08+j*.077)
 for y in [21,29,36]:
  cyl('trae','Stamme',s*20.55,y,.01,.23,3.09);cyl('haek','Løv',s*20.55,y,2.58,2.38,4,1.69);cyl('krone','Løv',s*20.55,y,6.53,1.69,1.99,.23)
# The relief is formed from high and low strips of pale brick.
def kam(u,v,w,z,h,step,side=False,sg=-1,ribs=True):
 d=.86
 n=round(w/step)
 if n%2==0:n+=1
 interval=w/n
 for j in range(n):
  pos=u+interval*(j-(n-1)/2); t=1-abs(j-(n-1)/2)/((n+1)*.5)
  a=pos-interval/2;z1=z+t*h
  stripe('gulsten','Kamtak',a,a+interval,v,v+sg*d,z-.1,z1,side)
  stripe('pille','Kantdækning',a-.025,a+interval+.025,v-sg*.04,v+sg*(d+.09),z1,z1+.116,side)
  if ribs:
   stripe('klink','Blænding',a+.095,a+interval-.095,v+sg*d,v+sg*(d+.041),z+.14,max(z+.23,z1-.24),side)
   stripe('pille','Ribbe',pos-.091,pos+.091,v+sg*(d+.039),v+sg*(d+.28),z-.01,max(z+.16,z1-.36),side)
def lancet(u,v,z,w,h,side=False,s=-1):
 obs=pane(u,v,z,w,h,side,trim='klink',archway=True,s=s)
 for j in range(1,8):
  t=z+j*h/8
  obs.append(stripe('granit','Sprosse',u-w/2,u+w/2,v+s*.137,v+s*.17,t,t+.039,side))
 return obs
p('vest','Vestfacaden',(-3,-21,0),[6,10],[1.04,-30.37,36.63])
b('gulsten',0,-29.12,.1,23.39,1.29,31.98,'Taarnmur')
b('graa',0,-29.26,.1,23.54,1.54,1.42)
for side in [-1,1]:
 b('gulsten',side*9.21,-29.69,1.5,4.76,.83,26.8,'Lisén')
 for j in range(6):
  x=side*(6.35+j*.89)
  b('klink',x,-30.13,19.5+j*.87,.68,.19,11.44-j*1.47,'Fals')
  b('glas',x,-30.25,19.93+j*.87,.35,.15,10.36-j*1.43,'Lydglug')
  b('pille',x+side*.37,-30.16,18.42+j*.9,.2,.39,12.76-j*1.41,'Ribbe')
# Proportions of the three rising gables taken from the western elevation.
for x,w,h0,peak in [(-8.66,6.42,32,41.96),(0,11.72,37,48.88),(8.66,6.42,32,41.96)]:
 b('gulsten',x,-29.57,31.76,w,1.32,h0-31.56,'Gavlfod')
 kam(x,-29.8,w,h0,peak-h0,.792)
 for j in range(-round(w*.44),round(w*.44)+1):
  xx=x+j*.892;zz=(34.11 if x==0 else 28.62)-abs(j)*.963
  ztop=h0+(peak-h0)*max(.036,(1-abs(xx-x)*1.99/w))
  b('klink',xx,-30.62,zz,.57,.125,ztop-zz-.37,'Blænding')
  b('pille',xx+.318,-30.74,zz-.29,.162,.26,ztop-zz-.06,'Ribbe')
  if abs(j)<w*.41:b('glas',xx,-30.71,zz,.291,.14,4.84 if not x else 3.61,'Lydglug')
for r,m,y in [(2.14,'klink',-30.04),(1.83,'pille',-30.24),(1.57,'gulsten',-30.36)]:
 cyl(m,'Cirkel',0,y,24.5,r,.55,axis=[0,1,0])
p('indgang','De tre portaler',(-15,-32,0),[15,9],[0,-35.13,7])
b('gulsten',0,-32,.16,20.72,4.35,3.02,'Vaabenhus')
join('gulsten',0,-32.04,20.8,4.42,3.11,12.04,.21,'rodtag')
kam(0,-33.95,21.13,3.06,12.94,.76)
for x,w,h in [(-7.3,1.89,3.08),(0,4.46,4.53),(7.3,1.89,3.08)]:
 for j,m in enumerate(['pille','gulsten','klink','bord']):
  arch(m,'Indgang',x,-35.07-j*.12,.16,w+1.02-.37*j,h+.41-.19*j,.35,False,w*.31)
 b('sort',x,-35.456,.2,.081,.055,h-.74)
p('taarn','Tårnkirken',(0,-3,18),[107,19],[11.56,-24.46,36])
b('gulsten',0,-22.81,.1,23.34,11.82,31.98,'Taarn')
for x,w,h0,peak in [(-8.66,6.22,32,41.51),(0,11.49,37,48.36),(8.66,6.22,32,41.51)]:
 if h0>32:b('gulsten',x,-22.81,31.98,w,11.88,5.02)
 join('gulsten',x,-22.79,w,11.82,h0,peak-h0,.21,'rodtag')
 kam(x,-17.29,w,h0,peak-h0,.78,False,1)
for s in [-1,1]:
 x=11.66*s
 for j in [-1,1]:
  y=-22.85+j*2.83
  for z,w,h in [(1.26,1.32,1.13),(4.5,1.58,7.23),(16.9,1.43,2.99),(25,1.68,3.13),(29.06,1.61,2.51)]:
   pane(y,x,z,w,h,True,trim='klink',archway=True,s=s)
 for z in [13.42,22.29,28.61,31.73]:b('klink',x,-22.82,z,.36,11.91,.24,'Baand')
 prism('gulsten','Trappetaarn',poly(x,-22.83,2.31),0,27.39)
 loft('rodtag','Taekning',poly(x,-22.83,2.42),27.39,poly(x,-22.83,.12),30.18)
 for z in [4.1,8.35,12.6,16.86,21.1,25.25]:pane(-22.8,x+2.07*s,z,.43,1.19,True,trim='pille',s=s)
p('skib','Midterskibet',(0,0,1),[155,23],[0,9,1.3])
b('klink',0,4,.09,23.57,42.85,.78,'Gulv')
for sign in [-1,1]:
 for j in range(8):
  x=sign*5.64;y=-16.04+j*5.54
  b('pille',x,y,.85,1.31,1.35,16.56,'Soejle')
  for s in [-1,1]:
   b('gulsten',x+s*.76,y,.83,.26,.81,15.77,'Pille')
   b('pille',x,y+s*.76,.82,.59,.22,14.93)
  if j<7:
   v=y+2.77
   vertical('gulsten','Spidsbue',[(v-2.28,21.12),(v+2.28,21.12),(v+2.28,13.27),(v+1.79,15.71),(v+.95,17.1),(v,18.16),(v-.95,17.1),(v-1.79,15.71),(v-2.28,13.27)],x-.56,1.12,True)
 b('gulsten',sign*11.18,20.93,.89,.68,8.48,15.56,'Skib')
 for yy in (19.41,23.32):lancet(yy,sign*11.52,4.14,1.81,10.46,True,sign)
p('stole','Stolene i kirkerummet',(-25,-8,2),[8,42],[2,-10,2])
for s in [-1,1]:
 for j in range(6):
  x=s*(1.7+j*.55);y=-14.16
  obs=[b('eg',x,y,1.28,.49,.43,.09,'Saede'),b('trae',x,y-.21,1.36,.5,.067,.47,'Ryg'),b('bord',x,y,.86,.27,.25,.42,'Stel')]
  repeat(obs,0,1.27,0,23)
for s in [-1,1]:
 p('syd' if s>0 else 'nord','Søndre sideskib' if s>0 else 'Nordre sideskib',(s*24,3,2),[s*69,17],[16.53*s,.42,12])
 for j in [-1,0,1]:
  y=j*11.37;v=16.09 if j==0 else 14.19
  b('gulsten',s*(v-.37),y,.08,.75,11.31,15.89,'Sideskib')
  b('klink',s*(v-2.52),y,.15,5.08,11.4,.74,'Gulv')
  for pos in (-1,1):
   yy=y+pos*2.83
   lancet(yy,s*v,4.17,1.94,10.35,True,s)
   pane(yy,s*v,1.31,1.66,1.72,True,trim='klink',archway=True,s=s)
   b('himmel',s*(v-.73),yy,4.17,.085,1.88,9.78,'Lys')
  for a in [-1,0,1]:
   dy=y+a*5.48
   b('gulsten',s*(v+.16),dy,.28,1.94,.72,15.65,'Stræbepille')
   b('klink',s*(v+.16),dy,.16,2.11,1.02,1.29,'Fod')
   b('pille',s*(v+.16),dy,15.87,2.08,.82,.35)
  kam(y,s*(v-.43),11.23,15.68,6.52,.62,True,s)
  for a in [-1,1]:
   yy=y+2.74*a
   vertical('gulsten','Tvaerloft',[(yy-3,15.94),(yy,21.89),(yy+3,15.94)],(5.87 if s>0 else -v),v-5.87,True)
   for e in [-1,1]:
    vertical('rodtag','Tvaertag',[(yy,21.98),(yy+e*3.04,15.88),(yy+e*3.04,16.16),(yy,22.26)],(5.85 if s>0 else -v),v-5.85,True)
  if j:
   for end in (-1,1):b('gulsten',s*12.61,y+end*5.41,.4,3.98,.42,15.49)
  else:
   for end in (-1,1):b('gulsten',s*14.77,y+end*5.46,.4,3.3,.42,15.49)
p('hvaelv','De spidse hvælv',(-7,1,24),[-31,-8],[0,0,21.8])
prof=[(-5.65,14.61),(-5.33,16.26),(-4.52,18.08),(-3.33,19.65),(-1.86,21.04),(0,22.84),(1.86,21.04),(3.33,19.65),(4.52,18.08),(5.33,16.26),(5.65,14.61)]
vertical('pille','Kappe',prof+[(5.65,23.09),(-5.65,23.09)],-16.93,42.02)
for j in range(7):
 y=-16.04+j*5.54
 for (x,z),(q,u) in zip(prof,prof[1:]):
  for s in [-1,1]:line('gulsten',x,y+2.77+(x*s/5.65)*2.77,z,q,y+2.77+(q*s/5.65)*2.77,u,.13,'Ribbe')
 for s in [-1,1]:
  b('pille',s*8.81,y+2.77,14.27,5.75,5.54,.69,'Sidehvaelv')
p('kor','Koret',(0,17,1),[128,24],[3,36.25,12.53])
platform=[(-11.56,24.53),(11.56,24.53),(11.56,27.56),(7.13,30.23),(6.88,34.41),(2.55,39.46),(-2.55,39.46),(-6.88,34.41),(-7.13,30.23),(-11.56,27.56)]
prism('klink','Korgulv',platform,.07,1.28)
for (x1,y1),(x2,y2) in zip(platform[1:],platform[2:]):
 xm=(x1+x2)/2;ym=(y1+y2)/2
 l=dist([x1,y1],[x2,y2]);a=degrees(atan2(y2-y1,x2-x1))
 h=19.34 if abs(xm)<8 else 16.37
 obs=[b('gulsten',xm,ym,.89,l+.1,.87,h,'Korvæg'),b('himmel',xm,ym+.45,4.48,1.9,.13,h-6.02)]
 obs+=lancet(xm,ym-.43,4.46,2.1,h-5.91)
 angleobs(obs,a,xm,ym)
 if abs(x1)<9:
  r=hypot(x1,y1-31)
  line('gulsten',x1*1.16,31+(y1-31)*1.10,.61,x1, y1,19.82,.76,'Straebepille')
  angleobs(b('pille',x1,y1-.5,1.31,1.32,1.83,18.11,'Pille'),a,x1,y1)
b('kant',0,27.25,1.35,4.76,1.76,1.25,'Alter')
b('pille',0,27.25,2.6,4.86,1.88,.18)
b('guld',0,28.61,2.05,.14,.15,2.81,'Kors')
b('guld',0,28.61,4.13,1.48,.15,.13)
p('tag','Tegltaget',(5,5,39),[51,36],[2,11,28])
# Six planar facets over the polygonal end of the church.
roof('rodtag',0,4.39,23.49,42.65,16.48,13.35,.245)
b('tag',0,4.39,29.88,.44,42.69,.34,'Rygning')
for s in [-1,1]:
 vertical('gulsten','Lukning',[(s*5.62,14.66),(s*11.66,16.50),(s*5.62,23.03)],-16.83,42.6)
 for j in range(31):
  line('tag',s*.14,-16.81+j*1.4,29.97,s*11.64,-16.81+j*1.4,16.84,.041)
end=[(-11.75,25.72),(-11.71,28.24),(-7.38,34.78),(-2.79,39.84),(2.79,39.84),(7.38,34.78),(11.71,28.24),(11.75,25.72)]
m=(0,25.68)
for a,c in zip(end,end[1:]):
 # Triangular sectors taper to a small central polygon.
 def point(u,v):return (m[0]+u[0]*v,m[1]+(u[1]-m[1])*v)
 def tri(f):return [point(a,f),point(c,f),point(c,f*.98),point(a,f*.98)]
 loft('rodtag','Korfelt',tri(1),19.71,tri(.024),30.04)
for s in [-1,1]:
 b('gulsten',s*11.39,25.96,15.99,.64,3.82,3.82)
 vertical('rodtag','Skotrende',[(s*11.78,16.56),(s*11.78,19.84),(s*8.6,20.06)],24.91,2.77)
main()
