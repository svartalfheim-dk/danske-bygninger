from base import *
init('legohouse','LEGO House',[31,33],'klods lys zoner terrasser',[1,0,9],180,[34,35])
paint.update(plade='f9f9ef',legoRod='e64736',legoGul='f3bd24',legoBlaa='3268b8',legoGroen='399979',legoLys='93bf69',legoOrange='ef8236',glas='365462',kant='e8ebea',graa='969f9e')
baseplate(118,94,2,0,1.1,'flise')
for x,y in [(-50,30),(-47,-21),(41,-26),(30,31),(-38,-31),(34,21),(37,-29),(-34,35)]:
 cyl('grus','Bed',x,y,0,2.77,.12);cyl('trae','Stamme',x,y,.11,.21,2.21);cyl('haek','Løv',x,y,1.71,1.65,2.13,2.14);cyl('krone','Løv',x,y,3.84,2.14,1.99,.58)
p('torv','Det overdækkede torv',(0,-6,-5),[14,27],[0,-30,.2])
b('kalk',0,0,.03,50,40,.22,'Plads')
for y in [-27,27]:
 for x in [-20,-10,0,10,20]:
  b('graa',x,y,.01,.17,14,.019,'Markering')
for x,y in [(-21,-14),(19,13),(-15,15),(22,-12)]:
 b('trae',x+2.7,y,.27,3.05,.82,.59,'Bænk')
# 8 lower volumes, 8 at intermediate height, 4 upper volumes and the keystone.
def unit(i,x1,x2,y1,y2,z,h,m,gl=False):
 x=(x1+x2)/2;y=(y1+y2)/2;w=x2-x1;d=y2-y1
 def shade(zz,hh):
  b('glas',x,y,zz,w-.32,d-.32,hh,'Glasparti')
  for s in [-1,1]:
   n=round(w/1.82)
   repeat(b('staal',x1+.31,y+s*(d/2-.138),zz,.079,.12,hh,'Post'),(w-.62)/n,0,0,n+1)
   n=round(d/1.82)
   repeat(b('staal',x+s*(w/2-.138),y1+.31,zz,.12,.079,hh,'Post'),0,(d-.62)/n,0,n+1)
 if gl:
  shade(z,3.46);z+=3.46
 else:
  shade(z,.94);z+=.94
 b('plade',x,y,z,w,d,h-z-.46,'Volumen'+str(i))
 floorframe('hvidt',x,y,h-.46,w,d,.38,.55)
 b(m,x,y,h-.46,w-.75,d-.75,.21,'Tagterrasse')
 for side in (-1,1):b('kant',x,y+side*(d/2),z-.003,w+.04,.07,.092,'Drypkant')
def ladder(a,x1,x2,y1,y2,c):
 # stepped outer access on the two ends of the building
 for j in range(25):
  x=(x1 if a==1 else x2)+a*(j+.5)*abs(x2-x1)/25
  t=(j+1)*.31
  b(c,x,(y1+y2)/2,t-.25,abs(x1-x2)/25+.01,y2-y1,.23,'Trin')
  b('hvidt',x,(y1+y2)/2,0,abs(x1-x2)/25+.01,y2-y1,t-.245,'Trinfront')
  for r in [-1,1]:
   y=(y1+y2)/2+r*(y2-y1)/2
   b('kant',x,y,0,abs(x1-x2)/25,.22,t+.41,'Vange')
 for f in [.125,.25,.375,.5,.625,.75,.875]:
  line('graa',x1,y1+f*(y2-y1),.87 if a==1 else 8.53,x2,y1+f*(y2-y1),8.53 if a==1 else .87,.071)
p('vest','De gule terrasser',(-35,0,2),[-46,30],[-35,6,7.8])
unit(1,-38.1,-19,-18.4,-1.4,.02,7.67,'legoGul',True)
unit(2,-37,-20,2.53,21,.02,7.81,'legoGul',True)
ladder(1,-48.8,-37,2.53,21,'legoGul')
p('nord','De grønne terrasser',(-8,41,4),[153,32],[8,33,7.71])
unit(3,-16.4,.5,20,39.88,.02,7.83,'legoGroen',True)
unit(4,.8,16.7,18.3,36.98,.02,7.91,'legoLys',True)
p('oest','Den blå trappe',(33,8,3),[77,29],[46,10,3.7])
unit(5,18,44.1,-16.17,-1.14,.02,7.92,'legoBlaa',True)
unit(6,19.5,35,3.2,17.8,.02,7.78,'legoBlaa',True)
ladder(-1,35,53.9,3.2,17.8,'legoBlaa')
p('syd','De røde terrasser',(7,-25,2),[15,33],[11,-35,7.92])
unit(7,-17.1,-3.5,-38.5,-18,.02,7.77,'legoRod',True)
unit(8,.44,18.02,-39.72,-17,.02,7.91,'legoRod',True)
for i in range(3):
 for j in range(2):
  x,y=4.02+5.33*i,-36.79+j*5.25
  cyl('legoOrange','Ring',x,y,7.69,1.56,.84)
  cyl('legoRod','Felt',x,y,8.52,1.11,.05)
p('terrasser','Det forskudte lag',(0,-2,21),[38,40],[25,-22,13.3])
for i,u in enumerate([(-33.6,-14,-7.3,8.01,15.48,'legoGul'),(-29,-14.5,-25.3,-10.01,13.42,'legoGul'),(-28.13,-14,16.8,31.2,13.35,'legoGroen'),(-8.5,8.68,15.23,32.33,15.16,'legoLys'),(10.03,28.96,12.41,26.36,13.84,'legoBlaa'),(14.06,36.15,-7.28,8.74,15.35,'legoBlaa'),(14.68,28.99,-26.44,-10,13.35,'legoOrange'),(-9.85,9.98,-29.03,-12.9,16.41,'legoOrange')]):
 unit(9+i,*u[:4],7.96,*u[4:])
# The common ceiling over the open square, abstracting its support grid.
b('plade',0,0,14.23,39.2,38.72,.53,'Loft')
for i in range(-4,5):
 for j in [False,True]:
  u,v=(i*4.25,0) if j else (0,i*4.25)
  b('kant',u,v,13.8,.22 if j else 39.19,38.7 if j else .22,.43,'Drager')
for x in [-6.38,6.38]:
 for y in [-10.63,-2.13,6.38]:
  cyl('lys','Loftsfelt',x,y,14.19,1.08,.04)
p('zoner','Fire farvefelter',(0,2,39),[22,57],[12,-17,18.4])
for i,u in enumerate([(-20.58,-.87,-18.58,-1.19,'legoGul'),(2.42,20.56,-17.63,-1.12,'legoRod'),(2.88,20.89,2.87,22.07,'legoBlaa'),(-21.11,-2.62,3.09,21.15,'legoGroen')]):
 unit(17+i,*u[:4],14.76,18.46,u[-1])
b('himmel',-9.17,-11.3,18.27,10.05,9,.24,'Ovenlys')
for i in range(4):
 b('kalk',-14.15+3.32*i,-11.3,18.49,.14,9.03,.14)
 b('kalk',-9.17,-15.71+2.94*i,18.49,10.05,.14,.14)
# Abstract markers for the outdoor play surfaces.
for i in range(5):
 for j in range(3):
  b('legoGroen',-18.7+3.43*i,12.76+2.61*j,18.22,1.51,1.91,.54+((j+i)%3)*.51,'Tagleg')
for j in range(6):
 cyl('legoBlaa','Tagleg',5.56+j*2.7,16.71+.84*(-1)**j,18.21,.86,.54+.8*(j%3))
p('klods','Masterpiece Gallery',(0,0,52),[32,30],[2,-5.24,21])
# Keystone formed by four walls, with a removable ceiling.
b('flise',.42,1.71,17.79,27.56,13.73,.82,'Gulv')
floorframe('plade',.42,1.71,18.61,27.56,13.73,.45,3.62)
for i in range(4):
 for j in range(2):cyl('kalk','Podium',-9.82+i*6.86,-1.52+j*6.45,18.61,1.31,.82)
p('lys','Otte ovenlys',(0,0,65),[28,38],[10,-1.64,23.01])
# Roof between the eight skylights. The centre of each ring is a separate pane.
for i in range(4):
 for j in range(2):
  x,y=-9.82+i*6.86,-1.52+j*6.45
  # Two half-panels per bay. The underside reveals the circular light wells.
  x0=x-3.43 if i else -13.36
  x1=x+3.43 if i<3 else 14.20
  for sign,yedge in [(-1,-5.155 if j==0 else 1.705),(1,1.705 if j==0 else 8.575)]:
   points=[(x0,y),(x0,yedge),(x1,yedge),(x1,y)]
   points.extend((x+1.92*cos(a*pi/32),y+sign*1.92*sin(a*pi/32)) for a in range(33))
   prism('hvidt','Lysning',points,22.23,.17)
  tube('plade','Ovenlys',x,y,22.39,1.92,2.25,.78)
  tube('graa','Lysring',x,y,22.14,1.90,2.07,.09)
  cyl('himmel','Lysindfald',x,y,22.57,1.912,.065)
  cyl('glas','Glas',x,y,22.64,1.94,.12)
  cyl('himmel','Refleks',x,y,22.76,1.73,.027)
main()
