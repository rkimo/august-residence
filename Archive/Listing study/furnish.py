# Loose furnishings follow the living 5 and dining 6 references and can be hidden by collection.
from mathutils import Euler
random.seed(813)
def weave(n,c,r=.79):
 p=grain(n,(480,480,480),[(t,tuple(k*v for v in c)) for t,k in [(.24,.44),(.49,.91),(.73,1.4)]],r,bump=.00071,detail=2)
 p.inputs['Sheen Weight'].default_value=.165
 return n
navy=weave('Midnight twill',(.018,.034,.071))
dove=weave('Herringbone',(.24,.243,.272))
saffron=weave('Ochre cotton',(.87,.452,.028))
ivory=weave('Flax',(.777,.68,.531))
slate=weave('Indigo',(.021,.043,.096))
linen=weave('Warm grey drapery',(.222,.189,.169))
mat('Ebony',(.019,.013,.011),.3)
mat('Walnut',(.205,.094,.042),.34)
mat('Soft brass',(.527,.29,.115),.31,.77)
grain('Oiled oak',(3.5,38,51),[(.27,(.2,.087,.034)),(.44,(.363,.181,.082)),(.62,(.51,.303,.157)),(.78,(.608,.396,.217))],.366,bump=.00029,detail=4,dist=.384)
def soft(n,center,dims,ma,rot=(0,0,0),power=.26,loose=0,welt=False):
 # Superelliptical profiles with slight compression at the seams
 R=Euler(tuple(radians(v) for v in rot)).to_matrix()
 def sp(x,k):return math.copysign(abs(x)**k,x)
 def point(t,p):
  x=sp(cos(p),power)*sp(cos(t),power); y=sp(cos(p),power)*sp(sin(t),power); z=sp(sin(p),power)
  if loose:
   x*=1+loose*(.049*sin(14*y+3*z)*abs(z)**6+.027*sin(21*z-3*y)*abs(y)**5-.086*(y*z)**4)
   z+=loose*(.021*cos(y*6+x*.78)*z**4+.115*y*y*z-.063*z+.028*sin(9*y)*abs(z)**6)
  return tuple(Vector(center)+R@Vector([x*dims[0]/2,y*dims[1]/2,z*dims[2]/2]))
 rows=[[point(2*pi*i/88,p) for i in range(88)] for p in [j*pi/48 for j in range(-24,25)]]
 ob=rings(n,rows,ma,cap=False)
 if welt:
  for p in (.49,-.49):tube('Piping',[point(2*pi*i/120,p) for i in range(120)],.052,ma,True)
 return ob
group='Option | Window coverings'
# lightweight translucent lining behind the lined side panels
sh=weave('Gauze',(.84,.805,.733));nt=M[sh].node_tree
mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.28
nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1]);nt.links.new(nt.nodes['Principled BSDF'].outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
def curtain(side,u,width,h,ma,depth,k,sign=1):
 def pt(t,v):
  s=t*k*2*pi
  p=u+sign*(width*(t-.5)*(1+v*.31)+v**1.2*(.75*sin(v*4.1)+.68*sin(7*t)))
  d=depth+1.13*cos(s+.5*sin(t*15)*v+.09*sin(v*6))+.29*sin(2*s+.59)+v*.65*sin(t*7+v*5)+v**3*1.03
  z=h-1-v*(h-1.61)+v**3*(.37*cos(s+.27)+.125*sin(14*t))
  return (east-d,-p,z) if side else (p,-d,z)
 nx=100;ny=39
 vv=[pt(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)]
 ob=mesh('Pinch pleat' if ma==linen else 'Sheer',vv,[(k,k+1,k+nx+2,k+nx+1) for k in range(ny*(nx+1)) if k%(nx+1)<nx],ma,smooth=True)
 for v in (1,.97,.016):tube('Sewn edge',[pt(i/nx,v) for i in range(nx+1)],.021,ma)
box('Living curtain track',.41,end-1,-3.37,-2,100.51,102,alu)
box('Dining curtain track',east-3.6,east-2.23,-near+1,-far-.21,ledge-1,ledge,alu)
for e,u,w,s in [(0,6.2,9.34,1),(0,joint,10,1),(0,end-5.78,8.4,-1),(1,far+6,9.34,1),(1,near-6,9.34,-1)]:
 h=ledge if e else 102
 curtain(e,u+3.1*s,w+2,h,sh,2.02,6,s)
 curtain(e,u,w,h,linen,4.25,6,s)
group='Option | Sectional'
for x,y in [(4,-9),(31,-10),(65,-10),(65,-34),(31,-81),(4,-81),(31,-39)]:
 cyl('Tapered foot',x,y,.03,3.2,1.13,'Ebony',.13,1.58)
box('Upholstered base',2,35.2,-84,-7,2.7,10.61,navy,1.02)
box('Chaise base',35,68.6,-37.4,-7,2.7,10.61,navy,1.02)
box('Low back',1.86,7.73,-84,-7,9,29.2,navy,1.72)
box('Side back',3.5,47,-12.6,-7,9.6,28.9,navy,1.74)
box('Square arm',2,35.65,-84.65,-79.81,3.4,24.17,navy,1.29)
for y in (-69.37,-48.12):soft('Seat pad',(21.45,y,13.88),(28.25,21.45,7.31),navy,power=.215,welt=True)
soft('Chaise cushion',(38.15,-22.37,13.86),(61.64,30.66,7.38),navy,power=.191,welt=True)
for y,w in [(-69.22,21.58),(-48,21.6),(-24.17,26.6)]:
 soft('Down back',(10.6,y,25.78),(8.22,w,19.51),navy,(0,-9,0),.32,.81)
soft('Corner cushion',(31.13,-14.8,26),(7.7,33.57,19.34),navy,(0,-9,-90),.29,.83)
soft('Sun pillow',(18.58,-30.31,25.02),(6.4,16.2,15.85),saffron,(9,-13,-21),.46,1.2)
soft('Front pillow',(25.44,-27,22.66),(5.81,13.67,12.23),ivory,(-8,-13,-51),.44,1.2)
soft('Pillow',(19.7,-74,23.18),(6.46,17.12,14.43),ivory,(8,-21,58),.44,1.2)
soft('Blue velvet',(21.88,-68.47,21.1),(5.12,12,11.3),slate,(7,-17,53),.42,1.28)
for j in range(3):
 soft('Folded throw',(59.05,-22,18.4+1.32*j),(11.9-.25*j,25.3,1.73),ivory,(0,0,-4),.25,.45,True)
group='Option | Artwork'
# Sample just the canvas from his own listing with a perspective-correct UV map.
from mathutils import Matrix
box('Stretched canvas',.22,1.44,-71,-19,42.8,92.8,'Walnut',.084)
artpts=[];artuv=[];artf=[]
for j in range(25):
 v=j/24
 for i in range(25):
  u=i/24
  w=u/(.767+.233*u)
  artpts.append((1.45,-71+52*u,92.8-50*v))
  X=(1-w)*(131+12*v)+w*(342+7*v)
  Y=(1-v)*(153+59*w)+v*(520-24*w)
  artuv.append((X/900,Y/1200))
  q=j*25+i
  if i<24 and j<24:artf.append((q,q+1,q+26,q+25))
picture('Listing canvas','refs/his*/03*_5.jpg',artpts,artuv,artf)
group='Option | Woven rug and ottoman'
for j,c in enumerate([(.418,.299,.182),(.65,.528,.36),(.51,.397,.265),(.316,.208,.127)]):weave('Jute '+str(j),c)
# Flattened racetrack braids
def loop(r,z):
 return [(52+r*cos(i*pi/60),-60+r*sin(i*pi/60),z) for i in range(61)]+[(52+r*cos(i*pi/60),-80+r*sin(i*pi/60),z) for i in range(60,121)]
cap('Rug foundation',[loop(21.4,.034),loop(21.4,.245)],'Jute 2')
for i in range(47):
 ob=tube('Coiled sisal',loop(.21+i*.462,.255),.247,'Jute '+str(random.choice([0,0,2,2,1,1,3])),True);ob.data.bevel_resolution=1
for x in (45.3,58.7):
 for y in (-81,-55):cyl('Walnut foot',x,y,.45,7.4,.49,'Walnut',.04,1.14)
box('Footstool',43.64,60.36,-83.28,-52.72,6.68,14.33,dove,.83)
soft('Piped ottoman',(52,-68,15.66),(17.24,31.07,3.72),dove,power=.216,welt=True)
for x in (47.72,56.28):
 for y in (-78,-58):cyl('Button',x,y,17.28,17.57,.46,'Graphite',.1)
box('Tray',46.5,57.5,-76,-60,17.54,18.23,'Walnut',.19)
for x in [46.48,57.05]:box('Tray rim',x,x+.48,-76,-60,18.22,18.84,'Oiled oak')
lathe('Brass votive',53,-64.34,[(1.7,18.28),(1.98,18.4),(2.06,20.93),(1.92,20.93),(1.77,18.64)],'Soft brass')
cyl('Wax',53,-64.34,18.63,20.42,1.84,'Linen')
lathe('Bud vase',51,-71,[(1.73,18.24),(2.17,19.32),(2.19,20.28),(.89,21.45),(.72,22.46)],'White splash')
group='Option | Television and cabinet'
mat('Green stain',(.089,.136,.101),.46)
box('Media chest',132.74,146,-42,-5,3.72,28.6,'Green stain',.17)
for x in (133.3,144.22):
 for y in (-41.63,-6.66):box('Square foot',x,x+1.31,y,y+1.31,.01,4.1,'Walnut',.087)
box('Overhanging top',132,146,-42.55,-4.48,28.51,29.61,'Oiled oak',.116)
for y in (-41.8,-23.35):
 box('Recessed panel',132.19,132.81,y,y+18.18,4,28.44,'Green stain',.078)
 for q in (y,y+17.08):box('Stile',132.06,132.48,q,q+1.1,4,28.44,'Walnut')
 rod('Brass loop',(132.24,y+9.08,24.01),(131.35,y+9.08,24.01),.41,'Soft brass')
box('TV bracket',144.66,edge,-33,-13,43,59,'Gasket')
box('Bezel',143.33,144.98,-42.57,-4.61,40.3,62.09,'Ebony',.23)
mat('Dark screen',(.008,.009,.012),.23,.38)
box('Screen',143.27,143.34,-42.24,-4.88,40.86,61.79,'Dark screen')
box('Sound bar',136,139.23,-37,-10,29.65,31.85,'Graphite',.43)
group='Option | Dining suite'
leather='Saddle leather'
grain(leather,(327,327,327),[(.2,(.18,.061,.021)),(.7,(.338,.148,.063))],.465,bump=.00022,detail=2)
oak='Oiled oak'
for i in range(6):
 box('Oak tabletop',94,146,-113.5+i*6,-107.51+i*6,28.56,30.31,oak,.049)
for x in (94.36,142.38):
 for y in (-113.11,-81.13):box('Oak leg',x,x+3.21,y,y+3.21,0,28.63,oak,.15)
 box('Short apron',x+.41,x+2.4,-110.21,-80.31,25.6,28.61,oak)
for y in (-112.17,-80.13):box('Long apron',96,144,y,y+1.27,25.66,28.66,oak)
for x,s in [(91,-1),(148.65,1)]:
 for y in (-104.32,-86.6):
  soft('Saddle seat',(x,y,17.97),(17.76,16.7,2.63),leather,power=.185,welt=True)
  for sign in [-1,1]:
   for d in [-1,1]:
    rod('Tapered leather leg',(x+7.85*d,y+7.49*sign,.06),(x+7.26*d,y+7.11*sign,17.26),.578,leather,.07,.83)
  soft('Upholstered back',(x+8.75*s,y,26.06),(1.94,16.72,17.21),leather,(0,s*6.5,0),.151)
# A pair of log stools either side of the dining table
grain('Bark',(74,74,4),[(.26,(.019,.012,.01)),(.45,(.066,.037,.021)),(.59,(.11,.059,.031)),(.73,(.35,.275,.196))],.86,bump=.006,dist=.5)
for y in [-58,-133.5]:
 cyl('Tree stool',144,y,0,16.91,7.79,'Bark',.17,7.41)
 cyl('End grain seat',144,y,16.87,17,7.28,'End grain',.064)
 for i in range(14):circle('Growth ring',144,y,17,.71+.434*i,.036,'Walnut')
# Small central dish
lathe('Black stoneware',121,-95.5,[(2.17,30.32),(2.5,30.53),(3.57,31.77),(3.51,31.89),(3.26,31.67),(2.07,30.75)],'Ebony')
group='Option | Pendant'
bx,by=129.2,-95.5
bronze='Blackened iron'
mat(bronze,(.036,.027,.019),.286,.734)
mat('Crystal',(.83,.85,.81),.102,.19).inputs['Transmission Weight'].default_value=.85
mat('Flame glass',(.923,.92,.901),.14,.08).inputs['Transmission Weight'].default_value=.69
cyl('Ceiling rose',bx,by,ledge-.78,ledge,2.65,bronze,.18,3.36)
for j in range(10):
 tube('Chain',[(bx+.39*cos(i*pi/12)*(j%2),by+.39*cos(i*pi/12)*(1-j%2),92.52-1.23*j+.83*sin(i*pi/12)) for i in range(24)],.083,bronze,True)
cyl('Stem',bx,by,66,81.42,.19,bronze)
lathe('Scrolled chandelier hub',bx,by,[(.24,63.25),(.73,64.2),(2.18,65.49),(1.67,65.76),(1.12,66.84),(.58,67.57),(.5,69.21),(1.39,70.46),(.36,71.54)],bronze)
for z in (75.7,80.2):cyl('Collar',bx,by,z,z+.54,1.13,bronze,.11)
def drop(x,y,z):
 rod('Drop',(x,y,z-1.96),(x,y,z-.92),.017,'Crystal',0,.404)
 rod('Crystal bead',(x,y,z-.92),(x,y,z),.404,'Crystal',0,.059)
for i in range(6):
 t=(i+.37)*pi/3
 def point(r,z,delta=0):return (bx+r*cos(t+delta),by+r*sin(t+delta),z)
 tube('Curved branch',[point(1.17+8.18*j/40,65.78+2.87*(j/40)**3-.96*sin(j*pi/40)) for j in range(41)],.147,bronze)
 tube('Wire spray',[point(6.5*sin(j*pi/60),80-14.83*j/40) for j in range(41)],.077,bronze)
 for j in [12,20,29,37]:drop(*point(6.5*sin(j*pi/60),80-14.83*j/40))
 x,y,z=point(9.34,68.6)
 lathe('Bobeche',x,y,[(.51,z-.43),(1.55,z+.08),(1.67,z+.3),(.746,z+.49)],bronze)
 cyl('Candle sleeve',x,y,69.02,72.04,.484,bronze)
 lathe('Candle bulb',x,y,[(.27,72),(.66,73.03),(.65,73.66),(.21,74.67),(.09,75.16)],'Flame glass')
 cyl('Filament',x,y,72.3,73.78,.086,'Nickel')
 for j in (0,6,12,18,24):
  drop(*point(9.22,68.66-2.5*sin(j*pi/30),j*pi/90))
 tube('Crystal strand',[point(9.22,68.66-2.5*sin(j*pi/30),j*pi/90) for j in range(31)],.052,bronze)
# Bring stool in closer to the sofa and shorten table to keep the route to the slider usable.
for o in a.col('Option | Woven rug and ottoman').objects:
 o.location+=Vector((-4.35,2.38,0))*inch
grain('Oak leg grain',(31,35,3.06),[(.27,(.241,.11,.052)),(.48,(.379,.205,.099)),(.73,(.546,.328,.162))],.41,bump=.000265,detail=4)
for o in a.col('Option | Dining suite').objects:
 x=(o.location.x-origin.x)/inch
 if o.name.startswith(('Oak tabletop','Long apron')):
  o.scale.x*=.923
  o.location.x+=2*inch
 elif o.name.startswith(('Oak leg','Short apron')):
  if x<120:o.location.x+=4*inch
  if 'leg' in o.name:o.data.materials[0]=M['Oak leg grain']
 elif o.name.startswith('Tapered leather') and x<120:o.location.x+=4*inch
 elif o.name.startswith(('Saddle seat','Upholstered back')) and min(p.co.x for p in o.data.vertices)<origin.x+120*inch:o.location.x+=4*inch
# Group individual pieces with local handles for rearranging each set.
def handle(collection,title,xyz,prefixes=()):
 c=a.col('Option | '+collection)
 oo=[ob for ob in c.objects if not prefixes or ob.name.startswith(prefixes)]
 e=bpy.data.objects.new(title,None);c.objects.link(e);e.location=pos(xyz);e.empty_display_size=.16
 for ob in oo:
  ob.parent=e;ob.matrix_parent_inverse=Matrix.Translation(-e.location)
handle('Sectional','Move sectional',(18,-45,0))
handle('Artwork','Move canvas',(0,-45,67))
handle('Woven rug and ottoman','Move rug',(47.65,-67.62,0),('Coiled','Rug foundation'))
handle('Woven rug and ottoman','Move ottoman',(47.65,-65.62,0),('Walnut foot','Footstool','Piped ottoman','Piping','Button','Tray','Brass votive','Wax','Bud vase'))
handle('Pendant','Move pendant',(bx,by,ledge))
handle('Dining suite','Move dining set',(122,-95.5,0),('Oak','Short apron','Long apron','Saddle','Upholstered back','Tapered leather','Black stoneware'))
handle('Television and cabinet','Move television',(146,-23,51),('Screen','Bezel','TV bracket'))
# Keep chair upholstery and its seams together. Move legs outboard of the tucked chairs.
for ob in a.col('Option | Dining suite').objects:
 if ob.name.startswith('Piping'):
  ob.parent=bpy.data.objects['Move dining set']
  ob.matrix_parent_inverse=Matrix.Translation(-pos((122,-95.5,0)))
  if ob.data.splines[0].points[0].co.x<origin.x+120*inch:ob.location.x+=4*inch
 if ob.name.startswith(('Long apron','Oak leg')):
  ob.location.y+=inch*(3.2 if ob.location.y>origin.y-95.5*inch else -3.2)
 if ob.name.startswith('Short apron'):ob.scale.y*=1.216
 if ob.name.startswith('Oak tabletop'):
  ob.location.y=origin.y+(ob.location.y-origin.y+95.5*inch)*1.18-95.5*inch
  ob.scale.y*=1.18
bpy.data.objects['Move ottoman'].location.x+=3.85*inch
bpy.data.objects['Move rug'].location.x+=2.85*inch
# Recess the trim buttons.
for ob in a.col('Option | Woven rug and ottoman').objects:
 if ob.name.startswith('Button'):ob.location.z-=.092*inch
