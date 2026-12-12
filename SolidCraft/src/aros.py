from base import *
from colorsys import hsv_to_rgb
init('aros','ARoS',[65,24],'glas tag lys farver',[0,0,15.8],149,[48,31])
paint.update(brand='a34c39',glas='426277',himmel='9abcc1',facade='bc6349',mur='a7583b',ring='d5d9d4',tag='5a6468',lem='2b383c')
baseplate(78,66,0,0,.92,'flise')
# Curving museum street connects two opposite faces of the brick cube.
def street(x):return -5.9*sin((x+4.8)*.076)+1.4
xx=[-25.75+i*51.5/16 for i in range(17)]
def edge(s):return [(x,street(x)+s*6.49)for x in xx]
for s in [-1,1]:
 tag,name,t=('sale','Gallerierne',[-15,-26,1]) if s<0 else ('by','Byfløjen',[9,26,2])
 p(tag,name,t,[51 if s<0 else -118,15],[11,25.74*s,23])
 shape=edge(s)+[(25.75,25.72*s),(-25.75,25.72*s)]
 prism('brand','Tegl',shape,0,33.3)
 for e in [-1,1]:
  y=street(25.75*e)+s*6.49
  b('tegl',e*25.761,(y+s*25.72)/2,0,.04,abs(y-s*25.72),33.25,'Hjoerne')
 for j in range(6):
  z=8.05+4.19*j
  ac=edge(s);bc=[(x,y-s*1.52) for x,y in ac]
  prism('hvidt','Balkon',ac+bc[::-1],z,.43)
  prism('hvidt','Lysvaeg',ac+[(x,y-s*.08) for x,y in ac[::-1]],z+.43,3.8)
  for i in range(3):
   a=4+i*4
   q1,q2=bc[a],bc[a+1]
   line('staal',*q1,z+1.47,*q2,z+1.47,.05)
 for i in range(4):
  b('lem',12.46*s,25.77*s,22.72+1.57*i,13.93,.19,.68,'Lysbaand')
  b('brand',12.46*s,25.97*s,22.72+1.57*i,14.01,.36,.15,'Overligger')
 if s>0:
  for i in range(7):
   stripe('glas','Kontor',14.2,23.33,25.75,25.87,21.32+1.21*i,21.99+1.21*i,True)
 if s<0:
  b('lem',25.81,-18.48,1.56,.19,11.44,6.51,'Vindue')
  repeat(b('staal',25.94,-23.86,1.57,.14,.08,6.49),0,1.54,0,8)
p('gade','Museumsgaden',(0,-3,-5),[92,24],[25.5,street(25.75),10])
for z,h,m in [(0,7.99,'graa'),(7.99,.48,'kalk')]:prism(m,'Gade',edge(-1)+edge(1)[::-1],z,h)
for e in [-1,1]:
 y=street(25.75*e)
 b('graa',e*31.61,y,7.74,11.76,8.48,.71,'Bro')
 for side in (-1,1):
  b('staal',e*31.61,y+side*4.15,8.4,11.68,.093,1.05,'Vaern')
 for j in range(5):b('graa',e*37.81+e*j*.26,y,7.64-.19*j,.32,8.59,.78,'Trin')
 b('sokkel',e*34,y,0,1.35,5.62,7.76,'Bropille')
p('spiral','Spiraltrappen',(-31,5,0),[65,12],[0,-4,25])
for z in [8.52,12.71,16.9,21.09,25.28,29.47,33.66]:
 tube('hvidt','Repos',0,street(0),z,1.22,4.23,.36)
for i in range(30):
 t=i*2*pi/30;dz=4.19/30
 def wedge(ri,ro):
  return [(r*cos(a),street(0)+r*sin(a))for r,a in [(ri,t),(ro,t),(ro,t+pi/15),(ri,t+pi/15)]]
 o=prism('kalk','Trin',wedge(1.37,3.89),8.56+i*dz,.218)
 rail=prism('hvidt','Vaern',wedge(3.84,3.98),8.58+i*dz,1.27)
 repeat([o,rail],0,0,4.19,6)
p('glas','Glasfacaderne',(24,-4,2),[82,11],[25.9,-4,23.83])
for e in [-1,1]:
 y=street(25.75*e)
 b('glas',e*25.72,y,8.44,.15,12.99,24.99,'Glas')
 for j in range(7):
  b('lysmetal',e*25.85,y,8.57+j*4.08,.24,13.02,.16,'Daek')
 repeat(b('staal',e*25.84,y-6.46,8.4,.15,.082,25),0,12.92/7,0,8)
 b('sort',e*26,y,8.55,.42,5.42,3.05,'Dør')
 for j in [-1,1]:b('himmel',e*26.29,y+j*1.23,8.66,.25,2.29,2.76)
 b('lem',e*27.37,y,11.62,3.6,6.58,.22,'Halvtag')
p('tag','Tagterrassen',(3,-2,10),[52,49],[18,-14,33.8])
b('tag',0,0,33.26,51.58,51.58,.28,'Tagflade')
floorframe('lysmetal',0,0,33.53,51.62,51.62,.17,.43)
for j in range(12):
 y=-20.63+j*3.84
 if j>5:
  b('graa',0,y,33.52,44.82,3.72,.092,'Belægning')
 else:
  b('himmel',0,y,33.52,43.56,3.7,.26,'Ovenlys')
  repeat(b('lysmetal',-21.75,y,33.75,.081,3.77,.16),1.977,0,0,23)
b('glas',0,5.65,33.8,25.16,4.27,2.83,'Taghus')
b('graa',0,5.65,36.64,25.52,4.56,.16,'Dæk')
p('lys','Ringen på søjler',(2,1,16),[41,-10],[13,-20,36])
for i in range(24):
 t=pi*i/12
 cyl('staal','Søjle',24.46*cos(t),24.46*sin(t),33.57,.135,3.55)
tube('ring','Gulv',0,0,37.04,23,26,.36)
tube('ring','Loft',0,0,40.46,23,26,.26)
p('farver','Your rainbow panorama',(-3,0,24),[46,14],[18.39,-18.39,38.9])
# Two glass walls around the walkway, each with a continuous colour sequence.
N=96
for i in range(N):
 m='farve'+str(i)
 paint[m]=''.join(f'{round(c*255):02x}' for c in hsv_to_rgb((1-i/N+.62)%1,.86,.92))
 for r in [23.065,25.935]:
  pts=[(rr*cos(t*2*pi/N),rr*sin(t*2*pi/N))for rr,t in [(r-.065,i),(r+.065,i),(r+.065,i+1),(r-.065,i+1)]]
  prism(m,'Farveglas',pts,37.395,3.072)
main()
