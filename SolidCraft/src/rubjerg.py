from base import *
init('rubjerg','Rubjerg Knude Fyr',[32,15],'mur doer galleri lanterne hat',[0,0,10.8],42,[38,24])
paint.update(kalk='efe4c9',fyrr='a34a39',grus='e3cc99',kyst='cfaf78',sand='eed7ac',puds='d1bd9e')
baseplate(17,14,depth=.99)
for i,(x,y,rx,ry,h) in enumerate([(-4.3,4,3.8,2.4,.74),(2.6,4.7,5.3,1.8,.56),(5.85,-.35,2.2,3.6,.41),(-6,-2.8,2.2,2.7,.45),(4.5,-4.8,3.7,1.6,.24),(-.8,-5.7,4.1,1.25,.13)]):
 def iso(s):return [(x+rx*s*xx,y+ry*s*yy)for xx,yy in poly(0,0,1,10)]
 loft('sand' if i%2 else 'bund','Klit',iso(1),-.04,iso(.38),h)
p('fod','Fundamentet',(-8,-3,-1),[40,30])
for z,d,h,m in [(0,6.65,.42,'graa'),(.42,6.3,.52,'puds'),(.94,6.14,.18,'lys')]:b(m,0,0,z,d,d,h,'Fundament')
for i in range(3):b('graa',0,-3.3-.29*i,.0,1.76,.36,.63-.21*i,'Trin')
p('mur','Den hvide tårnkrop',(6,4,0),[34,14],[1.3,-2.67,13.2])
# A hollow square tapered shaft. Inner faces keep the staircase clear.
for t in range(4):
 def end(w):return [(-w,-w),(w,-w),(w-.44,-w+.44),(-w+.44,-w+.44)]
 angleobs(loft('kalk','Mur',end(2.94),1.12,end(2.44),17.84),90*t)
 for z in [4.75,9.12,13.46,16.91]:
  if t in (1,3) and z in (4.75,13.46):z-=1.46
  if t==2 and z==9.12:continue
  top=z>=16
  height=.69 if top else 1.48
  r=2.94-.5*(z-1.12)/16.72
  obs=[b('puds',0,-r,z-.055,.83,.09,height+.11,'Fals'),b('hul',0,-r-.055,z,.65,.06,height,'Glug'),b('kalk',0,-r-.074,z-.09,.94,.18,.09,'Baenk')]
  if not top:obs.append(b('eg',0,-r-.092,z+height*.62,.66,.03,.046))
  angleobs(obs,t*90)
for z,w,h,m in [(15.65,5.25,.13,'puds'),(15.78,5.47,.15,'lys'),(15.93,5.22,.18,'kalk'),(17.82,5.14,.18,'kalk')]:floorframe(m,0,0,z,w,w,.47,h)
p('doer','Døren i klitten',(-3,-8,0),[20,8],[0,-3.17,2])
arch('sandsten','Portbue',0,-3.12,.51,1.64,2.9,.27)
arch('port','Doer',0,-3.18,.61,1.19,2.55,.09)
for i in range(-3,4):b('trae',.145*i,-3.236,.62,.126,.05,2.03)
for z in [1.01,2.29]:b('sort',0,-3.27,z,1.07,.049,.091)
b('kant',0,-3.26,2.65,1.28,.115,.07)
p('trappe','Trappen i tårnet',(-7,1,2),[-34,19],[0,0,13])
# Schematic stair study for the lifted wall view.
for j in range(4):
 x=1.02 if j%2==0 else -1.02;s=1 if j%2==0 else -1
 z=1.12+4.2*j
 dt=.19
 ob=b('staal',x,-s*1.41,z,1.06,dt+.016,.092,'Trappetrin')
 repeat(ob,0,s*dt,.2625,16)
 b('staal',0,1.73*s,z+4.08,3.24,.62,.12,'Repos')
 for q in (-.48,.48):
  line('graa',x+q,-1.47*s,z-.07,x+q,1.55*s,z+4.1,.068)
  line('staal',x+q,-1.47*s,z+.88,x+q,1.55*s,z+5.05,.044)
  ob=b('staal',x+q,-s*1.38,z,.056,.055,1)
  repeat(ob,0,s*.57,.7875,6)
p('galleri','Altanen og gesimsen',(2,-3,4),[31,-14],[1.7,-2.93,18.64])
for a in range(4):
 for j in range(-3,4):
  angleobs(vertical('puds','Konsol',[(-2.39,17.2),(-2.39,18.18),(-2.95,18.18)],j*.75-.126,.25,True),a*90)
for z,d,h,m in [(18,5.48,.12,'puds'),(18.12,5.91,.16,'lys'),(18.28,6.02,.16,'kalk'),(18.44,6.1,.08,'graa')]:b(m,0,0,z,d,d,h,'Gesims')
for i in range(4):
 for j in range(-5,5):angleobs(b('staal',j*.576,-2.88,18.49,.052,.054,1.08,'Vaern'),90*i)
for z in (18.68,19.,19.50):floorframe('staal',0,0,z,5.83,5.83,.061,.055)
p('lanterne','Lanternens glas',(-3,1,7),[23,10],[0,-1.66,20.52])
for z,r,h,m in [(18.52,1.93,.19,'fyrr'),(18.71,1.73,.79,'fyrr'),(19.50,1.83,.09,'mork'),(19.59,1.65,1.86,'glas'),(21.45,1.78,.11,'fyrr')]:cyl(m,'Lanterne',0,0,z,r,h)
around(b('fyrr',0,-1.66,19.55,.071,.085,1.96,'Post'),0,0,16)
for z in (19.69,21.32):tube('fyrr','Liste',0,0,z,1.64,1.71,.053)
b('fyrr',-1,1,18.5,1.47,1.63,2.99,'Udbygning')
join('fyrr',-1,1,1.53,1.65,21.49,.5,.1,'mork')
p('hat','Det røde tag',(2,1,9.8),[33,14],[.5,-1,22])
cyl('mork','Kant',0,0,21.56,1.97,.11)
cyl('fyrr','Tag',0,0,21.67,1.96,1.14,.49)
cyl('mork','Udluftning',0,0,22.81,.38,.32)
cyl('fyrr','Haette',0,0,23.13,.53,.27,.12)
cyl('sort','Spids',0,0,23.4,.053,1.23)
ball('sort','Kugle',0,0,23.56,.116)
main()
