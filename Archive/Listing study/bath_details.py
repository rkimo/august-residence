# Textiles and shelf are separately removable.
group='B | Shower curtain'
fabric='Ivory jacquard'
cloth=grain(fabric,(315,315,315),[(.22,(.59,.544,.476)),(.45,(.778,.747,.697)),(.7,(.88,.853,.791))],.81,bump=.00176,detail=3,dist=.67)
cloth.inputs['Sheen Weight'].default_value=.29
# Light through cotton
nt=M[fabric].node_tree
tr=nt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.8,.77,.704,1)
mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.11
nt.links.new(cloth.outputs[0],mix.inputs[1]);nt.links.new(tr.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
A=1.85; pitch=5.12
for i in range(12):
 x=A+pitch*i
 tube('Chrome hook',[(x,28.69+.94*cos(t*pi/32),78.51+1.71*sin(t*pi/32)) for t in range(64)],.062,chrome,True)
 tube('Reinforced eyelet',[(x+.167*cos(t*pi/18),28.77,76.91+.167*sin(t*pi/18)) for t in range(36)],.044,'Nickel',True)
def drape(u,v):
 t=(u*58.76+1.16-A)/pitch
 f=t*2*pi
 shift=v*(.67*sin(2.8*t)+.27*sin(1.37*t)+.46*sin(10*v+2.4*t))
 x=1.16+u*58.76+shift
 y=28.69+sin(f+.63*v*sin(1.7*t+3.6*v))*(1.174+.25*cos(2.8*t)-.21*v)+.14*sin(f*2+v*3)+.045*sin(5*f+v*5)
 y+=4.16*(v**1.06)+v*(.61*sin(1.27*t+v*2)+.27*cos(3*t+v*7))
 z=77.75-73.67*v-(1-v)*.35*sin(t*pi)**2+v**4*(.38*cos(f)+.67*sin(t*1.2+2.42)+.19*sin(t*2.76))
 return (x,y,z)
nu,nv=336,110
pts=[drape(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]
ob=mesh('Cotton curtain',pts,[(i,i+1,i+nu+2,i+nu+1) for i in range(nv*(nu+1)) if i%(nu+1)!=nu],fabric,smooth=True)
for v in [0,.022,.989,1]:tube('Hem',[drape(i/nu,v) for i in range(nu+1)],.027 if v in (0,1) else .012,fabric)
for u in [0,1]:tube('Selvedge',[drape(u,j/nv) for j in range(nv+1)],.034,fabric)
group='B | Listing decor'
grain('Oatmeal cotton',(293,269,27),[(.14,(.23,.15,.092)),(.4,(.392,.313,.249)),(.57,(.565,.495,.415)),(.72,(.72,.64,.58))],.86,bump=.0021)
mat('Cotton thread',(.625,.546,.476),.92)
mat('Linen shadow',(.327,.257,.194),.91)
def matting(x,y,w,h):
 box('Loop pile rug',x,x+w,y,y+h,.32,.52,'Oatmeal cotton',.092)
 for i in range(int(w*6)):
  p=x+i/6+.08
  tube('Warp',[(p,y+.105,.523),(p,y+h-.105,.523)],.037,random.choice(['Oatmeal cotton','Cotton thread','Oatmeal cotton','Linen shadow']))
 for j in range(int(h*2)):
  q=y+.24+j*.5
  tube('Weft',[(x+.06+w*i/120,q,.544+.04*sin(i*pi*.5+j*pi)) for i in range(121)],.042,'Cotton thread')
 for q in [y+.08,y+h-.08]:rod('Bound edge',(x,q,.52),(x+w,q,.52),.084,'Oatmeal cotton')
 for u in [x+.086,x+w-.086]:rod('Bound edge',(u,y,.52),(u,y+h,.52),.085,'Oatmeal cotton')
matting(26.89,30.46,29,14.1)
matting(23.1,63.73,15.56,26)
# Triangular frame shelf
mat('Antiqued metal',(.085,.063,.049),.261,.83)
shelf='Antiqued metal'
for x in [.62,6.58]:
 tube('Triangular upright',[(x,yc-10.74,43),(x,yc,78.46),(x,yc+10.74,43),(x,yc-10.74,43)],.121,shelf)
for z,h in [(43,10.75),(54.86,7.14),(66.5,3.68)]:
 box('Metal ledge',.49,6.72,yc-h,yc+h,z-.12,z+.119,shelf,.06)
 for y in [yc-h,yc+h]:rod('Shelf rail',(.45,y,z),(6.76,y,z),.113,'Nickel')
rod('Top tie',(.15,yc,78.46),(6.62,yc,78.46),.146,shelf)
# Paired metallic skull ornaments with recessed eyes and sculpted brows
grain('Aged brass',(208,208,208),[(.19,(.072,.03,.018)),(.41,(.299,.15,.072)),(.55,(.681,.51,.296)),(.75,(.784,.568,.29))],.2,.82,.00135,4)
def skull(y,z,s):
 def P(x,b,h):return (3.7+s*(.8*x-.6*b),y+s*(.6*x+.8*b),z+s*h)
 head=[]
 for h,x,w,d in [(0,.81,.96,.87),(.16,.97,1.16,.88),(.55,.94,1.17,.96),(.83,.8,1.01,.91),(1.18,.43,1.23,1.46),(1.53,.14,1.61,1.91),(1.91,.05,1.75,2.13),(2.12,0,1.65,2.18),(2.73,-.22,1.73,2.09),(3.19,-.12,1.94,2.28),(3.7,-.21,1.87,2.18),(4.2,-.32,1.63,1.86),(4.6,-.38,1.19,1.28),(4.88,-.41,.5,.57),(4.91,-.41,.07,.09)]:
  head.append([P(x+d*cos(i*pi/48),w*sin(i*pi/48),h) for i in range(96)])
 cap('Curio',head,'Aged brass')
 for b in (-.83,.83):
  X,Y,Z=P(1.58,b,2.58)
  eye=cap('Eye hollow',[ellipse(X,Y,.56*s*sin(i*pi/16),.56*s*sin(i*pi/16),Z+.57*s*cos(i*pi/16)) for i in range(1,16)],'Gasket')
  tube('Eye rim',[P(1.94-.33*abs(b+.636*cos(t*pi/24)),b+.636*cos(t*pi/24),2.53+.59*sin(t*pi/24)) for t in range(48)],.072*s,'Aged brass',True)
 tube('Nose',[P(2.21,0,2.2),P(2.19,-.19,1.7),P(2.19,.19,1.7)],.095*s,'Gasket',True)
 for i in range(-4,5):
  b=i*.214;x=1.96-.44*b*b
  rod('Tooth',P(x,b,.62),P(x,b,1.12),.093*s,'Gold',.028)
skull(38.8,43.15,1.06)
skull(46.46,55,.56)
