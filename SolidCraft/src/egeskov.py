from base import *
init('egeskov','Egeskov Slot',[52,20],'tage spir gavle vest trappe',[0,0,12.4],113,[44,26])
paint.update(mur='b06348',tegl='9a4e39',brand='a65a42',glat='525453',trae='78543e',tag='7e4935',taek='ad5737',ir='679788',morkir='426757',vand='789d99',vold='8e9b71')
baseplate(59,63,0,0,1.05,'vand')
prism('vold','Slotsholm',[(-29.5,-25),(-24,-17),(-21,-1),(-23,13),(-29.5,23)],.0,.62)
prism('vold','Bred',[(29.48,-17),(29.48,24),(26.53,13),(24.12,2.4),(24.8,-7.42)],.01,.71)
prism('grus','Oeststi',[(29.48,-1.23),(29.48,3.8),(24.45,3.05),(24.82,-.45)],.71,.19)
prism('grus','Slotsplads',[(-29.5,-13),(-25,-8),(-22,0),(-24,7),(-29.5,13)],.62,.08)
def wind(u,v,z,w,h,side=False,s=1,mat='sandsten'):
 return pane(u,v,z,w,h,side,trim=mat,s=s,archway=True)
def frieze(x,v,z,step,num,sign,side=False):
 y=min(v,v+.25*sign)
 obs=[arch('tavl','Frise',x,y,z,step*.91,.72,.28,side),arch('brand','Frise',x,y-(.028 if sign<0 else 0),z,step*.73,.57,.327,side)]
 repeat(obs,0 if side else step,step if side else 0,0,num)
def peaks(x,v,d,w,z,h,side=False):
 # High gables made of five blind arcades, each crowned by a narrow finial.
 for j in range(-2,3):
  u=x+j*w/5
  hh=h*(1-abs(j)*.24)
  for a,h0 in [(-.5,.51),(.5,.51)]:
   stripe('brand','Tinde',u+a*(w/5-.17)-.115,u+a*(w/5-.17)+.115,v,v+d*.78,z,z+hh+h0,side)
  stripe('mur','Trappegavl',u-w/10,u+w/10,v,v+d*.56,z,z+hh,side)
  for a in [-1,1]:
   t=u+.39*a
   arch('tavl','Blænding',t,min(v+d*.55,v+d*.635),z+.34,.72,hh-1.11,abs(d)*.085,side)
   arch('brand','Blænding',t,min(v+d*.62,v+d*.68),z+.31,.58,hh-1.29,abs(d)*.06,side)
  if abs(j)<2:
   for zz in ([1.04,3.94] if j==0 else [1.32]):
    stripe('hul','Loftsluge',u-.31,u+.31,v+d*.65,v+d*.72,z+zz,z+zz+.78,side)
for s in [-1,1]:
 if s==-1:p('vest','Det vestre langhus',(-21,-6,2),[-46,20],[-10,-11,11])
 else:p('oest','Det østre langhus',(15,4,0),[54,14],[9.1,-11,10.44])
 x=-.44+s*4.99
 b('granit',x,0,0,9.43,38.67,.75,'Kampestenssokkel')
 b('mur',x,0,.7,9.32,38.48,15.57,'Munkesten')
 b('tegl',x,0,15.79,9.54,38.74,.61,'Gesims')
 for z in [4.1,4.41,9.58,14.01]:
  b('brand' if z>5 else 'sandsten',x,0,z,9.51,38.69,.13 if z<5 else .22,'Baand')
 for e in [-1,1]:
  for z,w,h in [(1.37,.91,1.36),(5.16,1.23,2.77),(10.28,1.23,2.43),(14.53,.61,.8)]:
   a=wind(x-2.37,19.24*e,z,w,h,s=e,mat='sandsten' if z<14 else 'tavl')
   repeat(a,4.74,0,0,2)
  for z in [8.78,13.29]:frieze(x-4.1,19.24*e,z,1.17,8,e)
 v=x+s*4.66
 for z,w,h in [(1.35,.93,1.28),(5.2,1.32,2.62),(10.35,1.29,2.24),(14.59,.66,.82)]:
  for start,n in (([(-13.78,8)] if s>0 else [(-16.09,3),(8.3,3)])):
   repeat(wind(start,v,z,w,h,True,s,mat='sandsten' if z<13 else 'tavl'),0,3.94,0,n)
 for z in [8.86,13.26]:frieze(-18.64,v,z,1.165,33,s,True)
 if s==-1:
  for q in [-1,1]:
   b('mur',-.93,q*10,.14,.39,18.42,16.1,'Dobbeltmur')
p('midte','Dobbeltmuren og brønden',(0,0,8),[-73,39],[.1,1,16.56])
for e in [1]:
 for q in [-1,1]:
  b('brand',-.44+e*.49,q*10,.14,.39,18.42,16.1,'Dobbeltmur')
tube('granit','Broendring',-.44,0,.22,.59,.886,16.27)
cyl('vand','Vandspejl',-.44,0,13.93,.586,.04)
for i in [-1,1]:
 repeat(b('sandsten',-.44,i*2,.68,.67,.289,.207,'Loentrappe'),0,i*.282,.211,32)
 line('bord',-.75,i*1.98,.65,-.75,i*10.86,7.27,.079,'Vange')
 b('sandsten',-.44,i*12.69,7.19,.67,3.48,.21,'Repos')
p('tage','De to tagrygge',(0,7,26),[38,30],[4,-9,21.21])
for s in [-1,1]:
 x=-.44+s*4.99
 join('tegl',x,0,9.91,38.71,16.40,6.12,.21,'taek')
 b('tegl',x,0,22.58,.22,38.76,.18,'Rygning')
 for y in [-12,11.86]:
  b('mur',x,y,21.99,.98,1.06,2.61,'Skorsten')
  b('brand',x,y,24.53,1.15,1.23,.31)
 for i in [-2,-1,1,2]:
  # Dormers to each outside roof slope
  y=i*6.37
  xx=x+s*4.34
  b('brand',xx,y,16.79,1.84,1.77,1.86,'Kvist')
  b('glas',xx+s*.939,y,17.05,.078,1.33,1.39)
  for sign in [-1,1]:
   vertical('tag','Kvisttag',[(y,19.73),(y+sign*1.03,18.54),(y+sign*1.03,18.72),(y,19.91)],xx-1.16,2.33,True)
p('gavle','De kamtakkede gavle',(-4,-24,10),[17,8],[-4.86,-19.67,21.2])
for q in [-1,1]:
 for s in [-1,1]:
  peaks(-.44+s*4.99,q*18.96,q*1.11,9.78,16.4,8.48)
p('taarne','De runde hjørnetårne',(31,-3,0),[82,14],[12,-22.81,10.31])
for j,y in enumerate([-19.04,19.61]):
 x=11.04
 for z,r,h,m in [(0,4.78,.74,'granit'),(.74,4.62,13.14,'mur'),(13.88,4.76,3.44,'mur'),(17.32,4.92,.31,'tegl')]:cyl(m,'Taarn',x,y,z,r,h)
 for z in (4.11,4.42,9.67,13.89,17.06):
  tube('sandsten' if z<5 else 'brand','Gesims',x,y,z,4.57,4.81,.145)
 for z,w,h in [(1.54,.59,.97),(5.35,1.21,2.34),(10.43,1.13,2.11),(14.78,1.09,1.48)]:
  around(wind(x,y-(4.719 if z>14 else 4.603),z,w,h,s=-1,mat='tavl' if z>14 else 'sandsten'),x,y,6)
 around([arch('tavl','Rundbue',x,y-4.78,13.26,1.04,.71,.24),arch('brand','Frisefelt',x,y-4.81,13.25,.84,.59,.14)],x,y,24)
p('spir','Kobberspirene',(34,0,18),[73,15],[11.3,-21.6,22.44])
for y in [-19.04,19.61]:
 x=11.04
 cyl('morkir','Kant',x,y,17.6,5.04,.26)
 cyl('ir','Spir',x,y,17.86,5,8.12,.28)
 for j in range(18):
  a=j*pi/9
  line('morkir',x+5*cos(a),y+5*sin(a),17.91,x+.28*cos(a),y+.28*sin(a),25.98,.039)
 cyl('morkir','Top',x,y,25.89,.32,.88,.09)
 cyl('sort','Stang',x,y,26.65,.061,1.86)
 ball('guld','Knop',x,y,27.28,.202)
 for a in (0,90,180):
  obs=[b('morkir',x,y-3.54,18.91,1.47,1.06,1.99),b('glas',x,y-4.104,19.08,1.11,.12,1.58),cyl('ir','Kvist',x,y-3.55,20.86,1.21,1.71,.04)]
  angleobs(obs,a,x,y)
p('trappe','Trappetårnet',(-36,4,0),[-114,14],[-16.97,-.4,8.2])
b('mur',-13.35,1.37,.09,7.49,8.57,16.39)
for z in [4.27,9.5,13.77,16.24]:b('brand',-13.35,1.37,z,7.66,8.84,.22)
peaks(1.37,-16.73,-1.03,8.69,16.4,8.51,True)
for z in [3.3,7.2,11.47,14.61]:
 repeat(wind(-1.07,-17.07,z,.91,1.37,True,-1),0,2.43,0,3)
arch('sandsten','Portbue',-13.51,-3.23,.75,3.56,5.32,.45)
arch('bord','Port',-13.51,-3.33,.75,2.95,4.78,.21)
prism('morkir','Ottekantrum',poly(-8.67,1.37,1.45),16.33,6.84)
loft('ir','Taarntag',poly(-8.67,1.37,1.87),23.17,poly(-8.67,1.37,.19),32.18)
cyl('guld','Top',-8.67,1.37,32.13,.064,1.91)
ball('guld','Kugle',-8.67,1.37,32.78,.18)
p('bro','Broerne',(-6,-18,-4),[-56,26],[-18,-4,2.26])
for s in [-1,1]:
 x=-16.83 if s==-1 else 18.61;y=-5.38 if s==-1 else 1.24
 b('graa',x,y,.67,17.74,3.81,.47,'Brodaek')
 for i in range(-8,9):
  for j in [-1,1]:
   b('sort',x+i*1.06,y+j*1.86,1.14,.083,.086,1.12,'Stolpe')
 for j in [-1,1]:
  b('sort',x,y+j*1.86,2.21,17.76,.104,.103)
  for xx in [-4,4]:cyl('graa','Pille',x+xx,y+j*1.58,0,.27,.68)
main()
