from base import *
init('dybboel','Dybbøl Mølle',[24,14],'hat vinger rose krop',[9,0,10],76,[24,23])
paint.update(moelle='893d32',skifer='4a4b4d',kalk='f9f6ec',græs='97a478',tag='373538',bark='5d3930')
baseplate(47,25,9,0,.91,'graes')
prism('grus','Gaardsplads',[(-9,-7),(0,-9),(22,-9),(30,-6),(32,5),(21,9),(3,9),(-10,5)],0,.032)
for x,y in [(-11,1),(-9,6.8),(26,8.5),(30,8),(32,-4)]:
 cyl('trae','Stamme',x,y,0,.25,2.2);cyl('haek','Krone',x,y,1.3,1.65,2.1,1.27);cyl('krone','Krone',x,y,3.4,1.27,1.3,.32)
p('hus','Magasinbygningen',(11,5,0),[18,17],[18,-2.36,3.3])
# The two buildings touch below the gallery.
b('kalk',17.55,2,.05,25.9,8.6,2.95,'Magasin')
b('sokkel',17.55,2,.04,26.01,8.72,.33,'Sokkel')
hip('skifer','Valmtag',17.55,2,3,26.88,9.23,3.38,20,.14)
for side in [-1,1]:
 for j in range(5):
  x=10.6+3.46*j
  pane(x,2+side*4.3,1.17,1.03,1.08,trim='moelle',s=side)
  b('moelle',x,2+side*3.49,3.61,1.53,1.26,.91,'Kvist')
  b('glas',x,2+side*4.13,3.70,1.16,.045,.67,'Rude')
  b('moelle',x,2+side*4.17,3.7,.065,.044,.67)
  join('moelle',x,2+side*3.49,1.74,1.36,4.52,.5,.093,'skifer')
 b('moelle',7,2+side*4.37,.07,1.9,.16,2.21,'Port')
for y in [-.45,3.92]:pane(y,30.5,1.04,1.04,1.16,True,trim='moelle',s=1)
p('bund','Undermøllen',(-7,6,-1),[38,10],[.3,-4.76,2.62])
cyl('graa','Sokkel',0,0,0,5.08,.38)
cyl('kalk','Mur',0,0,.38,4.98,4.15,4.67)
around(pane(0,-4.825,1.28,1.04,1.14,trim='bark'),0,0,6)
for a in (-46,46):
 angleobs([b('bark',0,-4.99,.05,1.35,.19,2.41,'Doer'),b('moelle',0,-5.11,.16,1.073,.1,2.12,'Fyldning')],a)
p('galleri','Omgangen',(-1,-14,4),[24,25],[3,-6,4.84])
ring=poly(0,0,7.23,8,7.4)
for a,(x,y) in enumerate(ring):
 xx,yy=ring[(a+1)%8]
 prism('bord','Gangbro',[(x,y),(xx,yy),(xx*.62,yy*.62),(x*.62,y*.62)],4.49,.18)
 for z in [4.45,4.62,5.07,5.55]:line('bark',x,y,z,xx,yy,z,.09 if z<5 else .069)
 for f in [0,.333,.666]:
  vx=x+(xx-x)*f;vy=y+(yy-y)*f
  b('moelle',vx,vy,4.51,.115,.115,1.13,'Gelaender')
  line('bark',vx*.684,vy*.684,1.44,vx*.97,vy*.97,4.49,.097,'Stiver')
p('krop','Møllekroppen',(7,0,3),[34,14],[.5,-3.6,9.34])
spin('kalk','Møllekegle',0,0,[(4.12,4.55),(4.65,4.55),(2.81,13.63),(2.35,13.63)])
for z,r,h in [(4.66,4.64,.18),(13.50,2.96,.29)]:tube('graa','Kant',0,0,z,r-.55,r,h)
for i in range(4):
 for j,(z,r,w,h) in enumerate([(4.7,4.51,1.12,2.17),(8.3,3.83,.69,1.05),(11.3,3.19,.67,.91)]):
  a=[b('bark',0,-r,z,w,.16,h,'Aabning'),b('port' if j==0 else 'glas',0,-r-.09,z+.09,w-.16,.06,h-.19,'Felt')]
  move(a,[0,-r,z],-11.35,[1,0,0]);angleobs(a,i*90)
p('hat','Den drejelige hat',(2,0,13),[35,14],[1.2,-2.6,15.2])
cyl('sort','Krans',0,0,13.79,3.24,.3)
spin('tag','Hætte',0,0,[(.06,14.08),(3.3,14.08),(3.17,14.61),(2.62,15.57),(1.86,16.18),(.76,16.57),(.06,16.64)])
cyl('sort','Top',0,0,16.5,.18,.38)
for t in range(0,360,20):
 a=radians(t)
 line('skifer',3.24*cos(a),3.24*sin(a),14.18,2.67*cos(a),2.67*sin(a),15.54,.043)
b('bark',0,-2.65,14.16,1.97,1.75,1.29,'Akselhus')
b('skifer',0,-2.68,15.45,2.28,1.96,.25)
cyl('sort','Aksel',0,-4.31,14.83,.31,5.44,axis=[0,1,0])
p('vinger','De fire vinger',(-15,-12,7),[14,9],[0,-4.44,14.86])
z=14.83
cyl('bark','Nav',0,-4.61,z,.62,.65,axis=[0,1,0])
cyl('graa','Navkappe',0,-4.73,z,.26,.16,axis=[0,1,0])
for i in range(4):
 obs=[b('moelle',0,-4.33,z,.28,.35,11.98,'Vingebjaelke'),b('bark',-1.42,-4.27,z+2.56,.082,.14,9.38,'Ramme'),b('moelle',.38,-4.29,z+2.23,.035,.086,9.73,'Forkant')]
 obs+=[b('kalk',-.72,-4.3,z+2.85+j*.457,1.24,.075,.384,'Klap') for j in range(20)]
 obs+=[b('moelle',-.49,-4.275,z+2.63+j*.465,1.86,.125,.061,'Laegte') for j in range(21)]
 obs+=[b('bord',-.65,-4.356,z+2.6,.03,.063,9.32,'Liste')]
 move(obs,[0,0,z],42+i*90,[0,1,0])
p('rose','Vindrosen',(6,8,8),[139,9],[.34,5.64,16.1])
for s in [-1,1]:
 line('moelle',s*1.1,2,14.02,s*.35,5.94,15.23,.117)
 line('bark',s*1.1,1.6,15.37,s*.35,5.94,15.23,.095)
cyl('moelle','Nav',-.52,5.94,15.23,.24,1.04,axis=[1,0,0])
for i in range(12):
 obs=[b('moelle',0,5.94,15.23,.067,.071,1.59,'Ege'),vertical('maling','Vindblad',[(5.93,15.87),(6.13,15.88),(6.42,16.77),(5.93,16.84)],-.056,.079,True)]
 if i:move(obs,[0,5.94,15.23],30*i,[1,0,0])
p('kvaern','Kværnen',(-11,1,6),[30,32],[0,-1.16,6.26])
cyl('bord','Daek',0,0,4.52,4.04,.18)
cyl('trae','Kasse',0,0,4.7,1.51,.49)
for z in [5.19,5.59]:cyl('graa','Kvaernsten',0,0,z,1.38,.36)
for z in [5.24,5.78]:tube('sort','Baand',0,0,z,1.37,1.41,.054)
for x in [-1.25,1.25]:b('bark',x,0,4.76,.17,.22,2.36)
b('bord',0,.12,6.91,2.72,.19,.15,'Bro')
hip('trae','Tragt',0,0,6.26,.29,.26,1.24,1.59,1.34)
b('korn',0,0,7.5,1.38,1.16,.02)
cyl('bark','Aksel',0,0,7.48,.175,6.44)
main()
