from base import *
init('rundetaarn','Rundetaarn',[23,19],'mur portal rebus platform stjerner',[0,0,20],72,[32,24])
paint.update(mur='b28c6d',stribe='cfaf85',gulv='bd7f52',skrift='f0bc44',gotik='382f2a',glas='39434c')
baseplate(23,21,0,-.8,.74,'flise')
for y in [-9,-9.6,-10.2,-10.8]:b('sokkel',0,y,0,18,.052,.025)
p('mur','Den ydre cylinder',(16,5,0),[23,10],[3.4,-7.35,27])
# Overlapping masonry segments around a full-height clear well.
tube('granit','Fod',0,0,0,6.1,7.88,.84)
tube('mur','Murværk',0,0,.84,6.1,7.68,32.35)
for z,r,h in [(1.31,7.83,.19),(1.54,7.74,.22),(32.4,7.83,.29),(33.14,7.89,.43)]:tube('stribe','Baand',0,0,z,6.1,r,h)
obs=[]
for s in [-1,1]:
 obs+=[b('mur',s*.34,-7.71,1.52,.62,.34,31.29,'Lisén'),b('stribe',s*.32,-7.81,31.41,.63,.36,.15,'Kapitæl')]
angleobs(obs,22.5);around(obs,0,0,8)
for i in range(8):
 t=45*i
 obs=[]
 for level in range(8):
  z=2.3+level*3.74+((i+4)%8-4)*.43
  if i==0 and (level<2 or level>=4):continue
  if i==4 and level<6:continue
  obs+=pane(0,-7.66,z,1.39,2.4,mat='glas',trim='gotik',archway=True)
  obs.append(b('eg',0,-7.861,z+.81,1.4,.061,.061))
  for s in [-1,1]:obs.append(b('mur',s*.94,-7.62,z,.34,.215,1.76,'Fals'))
 if obs:angleobs(obs,t)
obs=[arch('hul','Loftsvindue',0,-7.79,31.3,.73,.92,.19)]
angleobs(obs,11.25);around(obs,0,0,16)
p('portal','Portalen',(-12,-7,-1),[22,6],[1.68,-7.91,3.8])
arch('sandsten','Portbue',0,-8.07,.04,4.87,5.88,.82)
arch('kant','Karm',0,-8.17,.06,3.97,5.21,.17)
arch('hul','Port',0,-8.22,.04,3.45,4.92,.1)
for e in [-1,1]:
 for j in range(7):b('sandsten' if j%2 else 'sand',e*2.235,-8.025,.17+j*.48,.86,.63,.438,'Kvadre')
 b('lys',e*2.21,-8.11,3.51,1.19,.84,.21,'Kragsten')
 b('eg',e*1.52,-8.3,.06,.33,.2,3.32,'Portblad')
for i in range(-5,6):
 ob=b('lys' if i%2 else 'kant',0,-8.23,5.21,.51,.22,.73,'Buen')
 if i:move(ob,[0,-8.23,3.38],i*15.3,[0,1,0])
b('sandsten',0,-7.96,5.96,2.98,.59,.63)
p('rebus','Kongens rebus',(-8,-14,4),[7,10],[0,-7.91,23])
# Raised symbolic lettering on a series of curved bands, with heart and C4.
glyph=dict(D='110101101101110',O='111101101101111',C='111100100100111',T='111010010010010',R='110101110101101',I='111010010010111',N='101111111111101',A='010101111101101',M='101111111101101',E='111100111100111',G='111100101101111')
for label,z in [('DOCTRINAM',30.41),('ET',28.86),('DIRIGE',25.41),('IN',22.96)]:
 for idx,ch in enumerate(label):
  for col in range(3):
   for j in range(5):
    if glyph[ch][j*3+col]=='1':
     qray('skrift',0,0,7.782,((idx-(len(label)-1)*.5)*4+col-1)*.96,z+.184*(4-j),.121,.13,.179,'Skrift')
for z in [30.18,25.17,21.21,17.4]:
 spin('gotik','Baand',0,0,[(7.67,z),(7.81,z),(7.81,z+.107),(7.67,z+.107)],35,-107.5)
b('guld',0,-7.8,26.88,2.77,.12,.17)
b('guld',.71,-7.81,26.51,.1,.13,.88)
vertical('flag','Hjerte',[(-.92,21.1),(-1,21.65),(-.6,22.19),(0,21.92),(.6,22.19),(1,21.65),(.92,21.1),(0,20.28)],-7.86,.24)
for s in [-1,1]:
 for i in range(2):b('skrift',s*(.24+i*.41),-7.85,19.36,.25,.13,.35+i*.13)
b('skrift',0,-7.853,19.21,1.42,.16,.23)
for i in range(16):
 a=(i+2)*pi/10
 line('skrift',1.31*cos(a),-7.791,18.3+.74*sin(a),1.31*cos(a+pi/10),-7.791,18.3+.74*sin(a+pi/10),.075)
b('skrift',0,-7.86,17.43,.107,.116,1.37)
b('skrift',0,-7.86,17.91,1.18,.117,.125)
line('skrift',-.59,-7.86,17.91,.03,-7.86,18.83,.063)
p('kerne','Den hule kerne',(-13,10,0),[20,35],[0,-1.96,22])
tube('kalk','Kernemur',0,0,.01,1.42,1.95,29.3)
tube('sandsten','Kant',0,0,29.31,1.42,1.98,.17)
cyl('glas','Glas',0,0,29.37,1.42,.07)
p('snegl','Sneglegangen',(1,-4,2),[36,20],[0,-4,13])
def snit(i):
 a=-pi/2+i*pi/15
 z=.13+3.74*i/30
 return sketch([(1.95,z-.22),(6.1,z-.22),(6.1,z),(1.95,z)],dict(origin=[0,0,0],x_dir=[cos(a),sin(a),0],y_dir=[0,0,1]))
s=snit(0)
for i in range(30):
 t=snit(i+1)
 o=make('loft','gulv','Rampe',sections=[dict(sketch=s),dict(sketch=t)])
 repeat(o,0,0,3.74,8 if i<9 else 7)
 if i<29:s=snit(i+1)
for i in range(28):
 # Transition to the upper stairs. Slab positions illustrate the last ascent.
 qray('trae',0,0,3,108+i*7,27.35+i*.14,.51,1.98,.157,'Trætrin')
for i in range(31):qray('sandsten',0,0,2.96,304+i*6,31.25+i*.111,.45,1.78,.154,'Stentrin')
p('platform','Udsigtsplatformen',(-3,4,8),[35,27],[0,-7.85,34.65])
for z,r,h,m in [(33.57,7.92,.14,'stribe'),(33.71,8.05,.23,'granit'),(33.94,8.16,.22,'kant'),(34.16,8.26,.28,'granit'),(34.44,8.38,.22,'kant'),(34.66,8.13,.14,'graa')]:cyl(m,'Gesims',0,0,z,r,h)
around(b('granit',0,-7.79,32.89,.37,.45,.96,'Konsol'),0,0,48)
around(b('sort',0,-7.93,34.8,.078,.078,1.91,'Vaern'),0,0,128)
for z in [34.9,35.6,35.94,36.69]:tube('sort','Gitter',0,0,z,7.88,7.98,.065)
for i in range(0,360,10):
 a=radians(i)
 ball('guld','Knop',7.94*cos(a),7.94*sin(a),35.97,.097)
p('stjerner','Observatoriet',(7,-4,17),[34,17],[0,-3.07,38])
for z,r,h,m in [(34.8,3.2,.27,'morkir'),(35.07,3,3.63,'bronze'),(38.7,3.23,.25,'morkir')]:cyl(m,'Tromle',0,0,z,r,h)
around(pane(0,-3,35.94,.72,1.44,trim='ir'),0,0,10)
spin('ir','Kuppel',0,0,[(.06,38.94),(3.1,38.94)]+[(3.1*cos(i*pi/32),38.94+2.86*sin(i*pi/32)) for i in range(1,16)]+[(.06,41.8)])
obs=[]
for j in range(10):
 a=j*pi/20;c=a+.157
 obs.append(line('morkir',0,-3.1*cos(a),38.94+2.86*sin(a),0,-3.1*cos(c),38.94+2.86*sin(c),.047))
around(obs,0,0,16)
cyl('ir','Top',0,0,41.73,.41,.13)
b('morkir',0,2.96,34.8,2.75,2.37,2.71,'Trappehus')
cyl('lysmetal','Flagstang',-4.1,.8,34.8,.069,10.15)
b('flag',-3.13,.8,43.32,1.94,.025,1.28,'Dannebrog')
b('hvidt',-3.13,.8,43.89,1.945,.041,.161)
b('hvidt',-3.39,.8,43.32,.152,.04,1.28)
main()
