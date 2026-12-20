from PIL import Image, ImageDraw, ImageFont
from math import cos,sin,pi,hypot
from pathlib import Path
S=8
ink='#263e39';muted='#61716b';floor='#fcfaf5';paper='#edece5';faint='#d6dad2';blue='#406e81';green='#d2dfce';oak='#edc79a';brown='#99603b';terra='#a3442c'
def p(x,y):return (round((x-95)*S),round((y+19)*S))
def rect(x,y,w,h,c,edge=None,r=0,t=.32):
 d.rounded_rectangle([p(x,y),p(x+w,y+h)],int(r*S),fill=c,outline=edge,width=round(t*S))
def line(x,y,X,Y,c=ink,t=.32):
 d.line([p(x,y),p(X,Y)],c,max(1,round(t*S)))
def dash(x,y,X,Y,c,t=.45):
 n=max(1,round(hypot(X-x,Y-y)/3))
 for i in range(n):
  a=i/n;b=(i+.56)/n
  line(x+(X-x)*a,y+(Y-y)*a,x+(X-x)*b,y+(Y-y)*b,c,t)
def text(x,y,s,h=3.2,c=ink,b=False):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',round(h*S))
 d.text(p(x,y),s,font=f,fill=c,anchor='mm')
def dot(x,y,r,c,edge=None):d.ellipse([p(x-r,y-r),p(x+r,y+r)],c,edge,width=3)
def chair(x,y,side):
 rect(x-8.75,y-8.75,17.5,17.5,green,ink,3)
 if side=='W':rect(x-9,y-8.5,2.2,17,muted,None,1)
 else:rect(x-8.5,y+(-9 if side=='N' else 6.8),17,2.2,muted,None,1)
def module(x,y,w,arm,flip):
 z=93/2.54
 rect(x,y,z,w,'#d3c2ab',ink,3)
 rect(x+.9,y+.95,z-1.8,w-1.9,'#f1e3cf','#b5a28e',2.6)
 rect(x+(z-8.5 if flip else .55),y+.55,8,w-1.1,'#dfcdb5','#8d7c6b',2.2)
 if arm:rect(x+8.6,y+(.55 if arm==1 else w-8.55),z-9.2,8,'#dfcdb5','#8d7c6b',2)
def dim(x,a,b):
 line(x,a,x,b,terra);line(x-1.5,a,x+1.5,a,terra);line(x-1.5,b,x+1.5,b,terra)
 rect(x-7,(a+b)/2-2.6,14,5.2,floor)
 text(x,(a+b)/2,str(round((b-a)*2.54))+' cm',3.05,terra,True)
def make(i,extra):
 global d
 im=Image.new('RGB',(245*S,200*S),paper);d=ImageDraw.Draw(im)
 d.polygon([p(*q) for q in [(166,0),(313,0),(313,45),(328,45),(328,147),(287,147),(287,181),(243,181),(243,165),(165,165),(165,128),(102,128),(102,86),(166,86)]],floor)
 text(130,42,'BEDROOM',3.5,muted,True)
 text(130,67,'projector wall' if i==2 else 'partition',3.4,blue)
 text(254,-10,'BALCONY  /  SLIDER',3.5,blue,True)
 text(128,154,'POWDER',3.3,muted,True)
 text(265,173,'ENTRY',3.4,ink,True)
 text(309,162,'CLOSET',3.1,muted,True)
 text(124,108,'Hall',3.4,muted)
 rect(163.68,-2,2.32,88.78,ink);rect(102,84.48,64,2.3,ink)
 rect(100,126,42.4,2.55,ink);rect(137,128,5.4,53,ink)
 rect(102,126,30.6,2.55,'#b9c1b9')
 rect(290.4,-2,24,2.6,ink);rect(313,0,14.6,44.64,ink)
 rect(287,147.48,41,2.6,ink);rect(287,148,2.5,33,ink)
 rect(238.3,164.7,5,16.3,ink)
 for x,X in [(166,219.6),(219.6,255),(255,290.4)]:
  rect(x,-1.7,X-x,2.15,'#c1d9e0',blue)
 for y in [44.64,95.4]:rect(327,y,2,51.8,'#c1d9e0',blue)
 rect(142.4,128.1,24.9,54,'#dfded5',muted)
 rect(142.4,167.7,96,14,'#dfded5',muted)
 rect(213.5,164.7,24.8,17,'#d0d3ce',muted)
 rect(193,172,17,9,'#f3f4ef',muted,1.6)
 for a in (149,160):
  for b in (146,157):dot(a,b,4,None,muted)
 text(167,174,'KITCHEN',3.1,muted,True)
 text(226,173,'Fridge',3,muted)
 text(197,145,'Kitchen aisle',3.3,muted)
 # bedroom-side passage, range end to sofa end
 if i<2:
  y=5 if i==0 else 3.5
  for cm,arm in ([(93,1),(93,2)] if i==0 else [(93,1),(71,0),(71,0)]):
   module(168,y,cm/2.54,arm,False);y+=cm/2.54
  dim(171,y,128.1)
  if i==0 and extra:
   rect(204.8,13.6,71/2.54,71/2.54,'#edddc6',brown,3)
   text(218.8,27.6,'Pouf',3.6,brown)
  dash(270,14,270,84,blue,.75)
  text(238,64,'Screen',3.3,blue,True)
  line(246,64,251,64,blue);line(259,64,269,64,blue)

  if i==0: text(189,28,'186 cm',3.7,ink,True)
  else:text(189,54,'235 cm',3.7,ink,True)
 else:
  for j in range(2):module(219,34+j*71/2.54,71/2.54,0,True)
  text(233,48,'142 cm',3.6,ink,True)
  dash(167,6,167,82,blue,.9)
  dim(232,1,34);dim(227,34+142/2.54,164.65)
  text(193,60,'Projection',3.5,blue,True)
  line(182,66,172,66,blue);line(172,66,175,64,blue);line(172,66,175,68,blue)
 x=307;y=[91,95,96][i];diam=[70,80,65][i];r=diam/5.08
 chair(x,y-r-8,'N')
 if i==0:chair(x-r-8,y,'W')
 else:chair(x,y+r+8,'S')
 dot(x,y,r,oak,brown);text(x,y,'Ø '+str(diam),3.8,ink,True)
 if i==0 and extra:
  rect(298,147.48-28/2.54,70/2.54,28/2.54,oak,brown,1)
  text(311.8,142,'Coffee',3.2,brown,True)
  dim(305,y+r,147.48-28/2.54)
 text(306,52,'Dining',3.2,muted)
 # route from entry to active slider
 u=[255,255,273][i]
 for a,b in [((265,164),(265,134)),((265,134),(u,113)),((u,113),(u,12)),((u,12),(273,5))]:
  dash(*a,*b,'#649784',.64)
 line(273,5,269.5,5.2,'#649784',.6);line(273,5,273,9,'#649784',.6)
 text(130,-11,'Layout '+ 'ABC'[i],4.2,ink,True)
 line(110,9,149.37,9);line(110,8,110,10);line(149.37,8,149.37,10);text(129.7,4,'1 metre',3.1)
 im.resize((1470,1200),Image.Resampling.LANCZOS).save('Plan '+('ABC'[i] if i or extra else 'A simple')+'.png')
for i in range(3):make(i,True)
make(0,False)
