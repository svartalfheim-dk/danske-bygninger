from base import *
init('oesterlars','Østerlars Rundkirke',[-36,22],'tag loft ova hvaelv',[1,0,9.7],62,[-22,27])
paint.update(skifer='474746',spaen='565351',kalk='f8f6e8',rod='934e36')
x,y=1,2.25
baseplate(37,34,2,0,.66,'graes')
cyl('grus','Kirkesti',x,y,0,13,.033)
cyl('graes','Graes',x,y,.033,11.87,.033)
b('grus',1.45,-13,.001,4.5,8,.084,'Sti')
for i in [-1,1]:
 for j in range(5):
  b('haek',1.3+6.01*i,-10-j*1.1,.05,1.92,.93,.29)
  b('granit',1.4+5.9*i,-10-j*1.1,.23,1,.26,.57)
p('rum','Rundskibet',(-13,0,0),[-52,29],[-4.7,-3.92,5.08])
cyl('flise','Gulv',x,y,.06,8.52,.23)
# Hollow shell with a passage towards the choir.
for a,t in [(106,310)]:
 spin('kalk','Kampestensmur',x,y,[(6.63,.19),(8.45,.19),(8.42,6.12),(6.63,6.12)],t,16)
tube('kalk','Korbue',x,y,4.31,6.62,8.46,1.88)
for a in [18,-10,-54,-100,-161,144,167]:
 obs=pane(x,y-8.42,1.64,1.12,2.42,trim='lys',archway=True)
 angleobs(obs,a,x,y)
 qray('himmel',x,y,6.60,a,1.65,1.11,.073,2.38)
 qray('lys',x,y,6.54,a,1.65,.093,.043,2.41)
 qray('lys',x,y,6.54,a,2.91,1.11,.043,.09)
for a in [2,180]:
 angleobs([arch('graa','Dørbue',x,y-8.59,.18,2,3.15,.42),arch('port','Dør',x,y-8.63,.18,1.67,2.87,.09)],a,x,y)
p('daab','Dåbskapellet',(1,-3,6),[-28,8],[.45,-.58,2])
for t in range(0,360,60):
 obs=[b('kalk',x+1.24,y-2.13,.3,1.08,1.15,2.75,'Soejle'),door('kalk','Bue',x,y-2.86,.28,1.69,2.99,3.11,1.03)]
 angleobs(obs,t,x,y)
tube('kalk','Midterring',x,y,3.29,1.89,3.00,2.36)
for z in [3.42,3.92,4.62]:tube('rod','Kalkmaleribaand',x,y,z,2.996,3.023,.072)
for j in range(18):
 qray('korn',x,y,3.01,j*20,4.07,.46,.046,.33)
 qray('rod',x,y,3.027,j*20,4.03,.21,.057,.52)
cyl('granit','Doebefont',x,y,.31,.31,.68)
cyl('sandsten','Kumme',x,y,.98,.33,.32,.61)
cyl('guld','Daabsfad',x,y,1.3,.51,.035)
for t in [10,-30,-70,-110,-150,170,130]:
 for r in [4.23,5.14,6.04]:
  qray('trae',x,y,r,t,.66,1.95,.36,.076,'Baenk')
  for s in [-1,1]:angleobs(b('tavl',x+.82*s,y-r,.3,.084,.42,.78),t,x,y)
p('hvaelv','Det ringformede hvælv',(-21,-2,9),[37,-25])
# Revolved profile around the central pier.
spin('kalk','Toendehvaelv',x,y,[(3,5.86),(6.625,5.86)]+arc(4.8125,3.625,3.86,1.87,18))
p('ova','De øvre etager',(3,-1,11),[140,18],[1,-6,11.2])
for z,h,r in [(6.12,3.49,8.43),(9.61,3.66,8.32)]:
 tube('kalk','Etage',x,y,z,6.77,r,h)
 tube('kalk','Kerne',x,y,z,1.93,2.84,h)
 tube('graa','Gulv',x,y,z,2.74,7.23,.17)
for t in range(0,360,30):
 angleobs(arch('hul','Loftsvindue',x,y-8.394,11.26,.51,1.15,.12),t+1,x,y)
 for r in range(3):qray('hul',x,y,8.317,t+6+6*r,11.5,.1,.036,.15)
 if t%90==0:qray('hul',x,y,8.435,t,7.45,.34,.044,.69)
tube('graa','Gesims',x,y,13.19,7.93,8.69,.2)
p('piller','Støttepillerne',(-5,-21.5,0),[-81,16],[-8.23,-1.34,6.82])
for a,l,w,h in [(-146,3.64,2,9.42),(-98,3.08,1.79,9.48),(-68,2.54,1.67,9.19),(-46,2.57,2.04,9.37),(-22,3.04,2.48,9.47),(29,3.46,3.38,8.83),(44,4.12,3.48,9)]:
 v=y-8.02
 obs=[vertical('kalk','Stoette',[(v,.05),(v-l,.05),(v-l+.19,h-3.1),(v-.02,h)],x-w/2,w,True),vertical('skifer','Pilletag',[(v-l+.11,h-3.11),(v,h),(v,h+.31),(v-l+.15,h-2.76)],x-w/2-.078,w+.156,True)]
 angleobs(obs,a,x,y)
p('kor','Rundkor og apsis',(15,4,0),[107,16],[15,1,6])
cx=x+9.34
y+=1
spin('kalk','Kor',cx,y,[(4.27,.18),(5.15,.18),(5.15,6.66),(4.27,6.66)],248,-124)
cyl('flise','Korgulv',cx,y,.1,5.14,.28)
vertical('kalk','Korgavl',[(y-5.31,6.58),(y+5.31,6.58),(y,10.48)],cx-3.17,7.1,True)
for s in [-1,1]:
 v=y+s*5.61
 vertical('spaen','Kortag',[(v,6.54),(y,10.5),(y,10.69),(v,6.76)],cx-4.9,9.19,True)
 pane(cx,y+s*5.11,1.69,1.47,2.71,trim='lys',archway=True,s=s)
cyl('kalk','Apsis',cx+3.06,y,.05,3.49,4.44)
cyl('spaen','Apsistag',cx+3.06,y,4.49,3.68,2.36,.19)
for j in range(10,171,20):qray('lys',cx+3.06,y,3.48,j,.21,.21,.22,4.14)
for a in [50,90,130]:angleobs(pane(cx+3.06,y-3.45,1.87,.65,1.71,trim='kalk',archway=True),a,cx+3.06,y)
y-=1
p('vaaben','Våbenhuset',(9,-12,0),[32,13],[1.5,-13.1,3])
for s in [-1,1]:b('kalk',1.44+s*3.1,-9.6,.02,.56,7.1,4.88)
b('kalk',1.44,-12.87,.01,6.91,.54,4.86)
arch('graa','Bue',1.44,-13.18,.12,2.45,3.36,.16)
arch('port','Indgang',1.44,-13.27,.15,2.07,3.08,.12)
join('kalk',1.44,-9.66,6.95,7.44,4.83,3.79,.16,'skifer')
b('hul',1.44,-13.47,5.31,.53,.17,1.17)
p('tag','Spåntaget',(0,0,21),[41,18],[0,-4,18])
spin('spaen','Kegletag',x,y,[(8.42,13.28),(9.03,13.5),(.12,24.26),(.12,23.91)])
obs=[line('skifer',x,y-9.01,13.5,x,y-.12,24.23,.039,'Søm')]
angleobs(obs,0,x,y);around(obs,x,y,60)
cyl('skifer','Top',x,y,24.04,.36,.68,.095)
cyl('sort','Stang',x,y,24.7,.05,.79)
ball('guld','Knop',x,y,24.94,.127)
main()
