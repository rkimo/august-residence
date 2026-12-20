"""Build on the kitchen scene without overwriting its outputs.
Run Blender -b --factory-startup -P bathroom.py -- finish
Coordinates are inches from the back corner of the tub, x toward door hinge, y toward hall.
"""
from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'kitchen.py').read_text().split("exec((D/'kitchen_render.py')")[0])
exec((D/'kitchen_render.py').read_text().split("if 'plan' in sys.argv:")[0])
from footprint import WALLS
origin=a.to_bl(0,WALLS['bath bottom'][1],0)
W=12*WALLS['bath right'][0]
L=12*(WALLS['bath bottom'][1]-WALLS['bath right'][1])
H=a.H['bulkhead']*12
for ob in list(sc.objects):
 if ob.name.startswith(('Tub','Shower curtain','Vanity','Bath mirror','Bath toilet','Bath door','Bath exhaust','Tile floor 2','Sprinkler 9 ','Ceiling light 3')):
  bpy.data.objects.remove(ob,do_unlink=True)
group='B | Room'
por='Bone china'
mat(por,(.85,.838,.79),.17)
mat('Glaze',(.82,.83,.81),.155)
mat('Mortar',(.115,.092,.079),.83)
mat('Bronze',(.118,.079,.044),.26,.88)
mat('Oil rubbed',(.052,.035,.022),.32,.72)
mat('Silvered glass',(.908,.95,.92),.019,1)
mat('Pearl light',(1,.807,.582),.23,0,9)
grain('Warm white paint',(130,130,130),[(.24,(.759,.756,.732)),(.72,(.81,.803,.781))],.76,bump=.00013)
grain('Limestone',(9,9,9),[(.25,(.555,.482,.387)),(.5,(.61,.536,.456)),(.79,(.656,.591,.513))],.385,bump=.00022)
grain('Vanity ash',(3,3,48),[(.24,(.278,.209,.165)),(.445,(.37,.299,.25)),(.57,(.411,.339,.287)),(.77,(.457,.379,.335))],.38,bump=.00021,detail=5)
stone='Ivory marble'
grain(stone,(8.9,5.4,8),[(.27,(.47,.396,.318)),(.35,(.72,.67,.576)),(.415,(.84,.815,.729)),(.48,(.716,.672,.579)),(.507,(.627,.585,.52)),(.517,(.21,.191,.18)),(.523,(.656,.616,.55)),(.55,(.85,.817,.756)),(.67,(.77,.704,.627)),(.75,(.38,.317,.268))],.205,bump=.000071,detail=6,dist=.58)
box('Wall behind vanity',0,.1,30,L,0,H,'Warm white paint',0)
box('Close closet back',0,26,L,L+2.3,0,H,'Plaster')
box('Wall behind door',W-.09,W,30,L,0,H,'Plaster')
box('Tile substrate',0,W,0,L+.9,-.2,.16,'Mortar',0)
for ix in range(7):
 for iy in range(6):
  x,y=ix*12,30+iy*12
  box('12 inch porcelain',x+.071,min(W,x+11.929),y+.071,min(L+.84,y+11.929),.155,.308,'Limestone',.043)
box('Bath threshold',30.8,61.68,L+.77,L+2.47,.02,.326,'Nickel',.08)
box('Right skirting',.1,.48,30,59.6,.3,3.63,'Limestone')
box('Left skirting',W-.49,W-.1,30,L,.3,3.63,'Limestone')
box('Pipe chase',60.73,W,0,30,0,H,'Plaster')
box('Chase base',60.73,W,30,30.44,.3,3.63,'Limestone')
# Door panel is open into the room as in the closet hall reference
for x in [30.84,61.68]:
 box('Jamb',x-.36,x+.36,L-.12,L+2.45,.3,80,'Ceramic')
 for y in [L-.71,L+2.42]:
  u=x-.38 if x>40 else x-2.63
  box('Casing',u,u+3,y,y+.6,.2,82.7,'White splash',.08)
  box('Outer bead',u+.17,u+2.83,y-.06,y+.68,.25,82.35,'Ceramic',.05)
for y in (L-.71,L+2.42):box('Head trim',28.21,64.3,y,y+.6,80,82.7,'Ceramic')
box('Bath door open',59.84,61.28,L-29.75,L,.78,79.7,'White splash',.077)
for x,d in [(59.85,-1),(61.28,1)]:
 y=L-27.12
 rod('Escutcheon',(x,y,36.55),(x+d*.39,y,36.55),1.23,'Nickel',.058)
 rod('Lever hub',(x+d*.3,y,36.55),(x+d*2.13,y,36.55),.406,chrome,.055)
 box('Lever',x+2.13*d-.44,x+2.13*d+.44,y-.45,y+4.28,36.31,36.78,'Nickel',.087)
for z in (10,40,72):cyl('Hinge',61.36,L-.25,z,z+3.4,.184,'Nickel')
# Ceiling details
box('Fan flange',13,24,55,66,H-.23,H,'Ceramic')
box('Fan inset',13.45,23.55,55.45,65.55,H-.29,H-.22,'Ring')
for i in range(29):box('Louvre',13.47,23.53,55.49+i*.35,55.7+i*.35,H-.4,H-.28,'White splash')
for dx in [-1,1]:rod('Vent brace',(18.5+dx*5,55.48,H-.45),(18.5-dx*5,65.54,H-.45),.15,'Ceramic')
cyl('Sprinkler base',26,35,H-.31,H,1.61,'Ceramic')
cyl('Sprinkler',26,35,H-1.57,H-.28,.41,'Nickel')
for r,z in [(1.48,H-.4),(1,H-2.11)]:circle('Safety cage',26,35,z,r,.055,'Ceramic')
for t in range(6):
 v=Vector((sin(t*pi/3),cos(t*pi/3),0))
 rod('Cage wire',Vector((26,35,H-.4))+v*1.48,Vector((26,35,H-2.11))+v,.052,'Ceramic')
def ellipse(x,y,rx,ry,z,num=96):
 return [(x+rx*cos(i*2*pi/num),y+ry*sin(i*2*pi/num),z) for i in range(num)]
def cap(n,rows,m):
 ob=rings(n,rows,m)
 for p in ob.data.polygons:
  if len(p.vertices)>4:p.use_smooth=False
 return ob
group='B | Tub and tile'
# White 8 x 12 tile with a subtle embossed finish
grain('Ripple glaze',(48,48,48),[(.2,(.81,.82,.82)),(.76,(.876,.88,.87))],.155,bump=.0016,detail=1)
for j in range(9):
 z=17+j*8.125
 for i in range(5):
  x=.31+i*12.02
  box('Back wall tile',x+.028,x+11.992,.02,.42,z+.03,z+8.095,'Ripple glaze',.044)
 for i in range(3):
  y=.416+i*12
  for x in (0,60.32):
   box('End wall tile',x,x+.41,y+.03,min(30,y+11.97),z+.03,z+8.095,'Ripple glaze',.04)
box('Tile edge',.01,.43,29.96,30.15,17,H,'Ceramic')
# Continuous basin, deck and apron
profile=[(30.36,15.13,60.51,29.77,.18,.28),(30.36,15.13,60.51,29.77,16.89,.28),(30.36,15.13,60.48,29.73,17.28,.39),(30.36,15.13,60.22,29.5,17.49,.54),(30.36,15.13,59.91,29.21,17.54,.64),(30.4,15.14,54.88,23.9,17.56,4.1),(30.4,15.14,54,23,17.36,4.47),(30.4,15.14,53.62,22.65,16.94,4.59),(28.6,15.14,47.5,19.9,5.7,6.3),(28.6,15.14,46,19,4.87,6.3),(28.6,15.14,44.5,18,4.54,6.3),(28.6,15.14,43,17,4.5,6.35)]
cap('Soaking tub',[rect(*row) for row in profile],por)
box('Apron foot',.19,60.62,29.69,30.08,.3,1.86,'Glaze',.086)
cyl('Plug',9,15,4.45,4.73,1.41,chrome,.105)
for z,r,d in [(13.45,1.54,4.45),(22.5,1.39,.75),(31.47,3.31,.78),(80.7,1.15,.62)]:
 rod('Escutcheon',(.39,15,z),(d,15,z),r,chrome,.129)
rod('Diverter spout',(.65,15,22.5),(6.31,15,22.16),1.08,chrome,.17,.84)
cyl('Spout mouth',5.55,15,21.07,22,.72,chrome)
cyl('Diverter',5.66,15,22.85,23.88,.16,chrome)
cyl('Diverter cap',5.66,15,23.73,23.99,.359,chrome)
rod('Valve',(.65,15,31.47),(3.04,15,31.47),1.27,chrome,.18)
rod('Handle',(3.12,15,31.47),(3.38,14.84,27.86),.32,chrome,.16)
tube('Shower arm',[(.5,15,80.7),(2.5,15,80.7),(3.1,15,80.56),(5.35,15,79)],.43,chrome)
rod('Shower rose',(5.25,15,79),(7.51,15,77),.71,chrome,.19,2.15)
rod('Spray plate',(7.48,15,77),(7.65,15,76.84),2.04,'Ring',.08)
for i in range(25):
 t=2*pi*i/25
 p=Vector((7.65+1.05*cos(t),15+1.58*sin(t),76.84+1.19*cos(t)))
 rod('Jet',p,p+Vector((.115,0,-.11)),.081,'Mark',0)
rod('Curtain rod',(.3,28.69,79.3),(60.5,28.69,79.3),.56,'Nickel')
for x in (.41,59.02):rod('Pole cup',(x,28.69,79.3),(x+1.31,28.69,79.3),.78,'Nickel',.07)
group='B | Sanitary fixtures'
# Washdown pedestal, trap and china tank
yc=44.21
def oval(n,rows,m=por):
 return cap(n,[ellipse(x,yc,rx,ry,z) for x,rx,ry,z in rows],m)
oval('Pedestal',[(12.1,10.48,5.05,.31),(12.1,10.52,5.09,.44),(12.1,10.46,5.08,.69),(12.1,10.28,4.96,.96),(12.1,10.28,4.97,1.14),(15.1,6.65,4.13,6.38),(16.1,5.45,4.08,8.67),(16.5,5.41,4.27,10.91)])
tube('Glazed trap',[(7.6, yc,1.63),(7.62,yc,6.4),(8.13,yc,7.37),(9.2,yc,7.92),(10.25,yc,7.55),(12.5,yc,5.3),(15.3,yc,4.98)],1.88,por)
box('Flush channel',2,16,yc-4.9,yc+4.9,12.42,15.61,por,1.22)
oval('Bowl',[(17.54,3.69,3.34,6.19),(17.61,5.24,4.38,6.95),(17.61,6.64,5.29,8.33),(17.61,8.14,6.49,10.49),(17.61,8.96,6.99,12.48),(17.61,9.14,7.19,14.47),(17.61,9.15,7.19,15.32),(17.61,9.01,7.09,15.58),(17.61,8.84,6.96,15.63)])
oval('Seat',[(17.69,8.67,6.73,15.78),(17.69,8.91,6.98,15.88),(17.69,8.92,7,16.33),(17.69,8.79,6.91,16.45)])
oval('Lid',[(17.7,8.96,7.09,16.57),(17.7,9.07,7.14,16.64),(17.7,9.08,7.15,16.89),(17.7,8.79,6.96,17.14),(17.7,8.33,6.57,17.21),(17.7,6.41,5,17.25)])
for z,Z,w,d,r,n in [(15.41,29.58,7.8,17.14,1.45,'Cistern'),(29.61,30.99,8.24,17.81,1.62,'Tank lid')]:
 cap(n,[rect(4.83,yc,w*f,d*f,h,r*f) for h,f in [(z,.925),(z+.085,.963),(z+.25,.985),(Z-.41,1),(Z-.19,.996),(Z-.065,.981),(Z,.942)]],por)
rod('Trip lever socket',(8.67,yc-6.06,27.64),(9.41,yc-6.06,27.64),.673,chrome)
rod('Trip lever',(9.38,yc-6.06,27.64),(9.46,yc-8.22,27.75),.315,por,.165)
# Scale the bowl projection to a compact elongated profile
for o in a.col(group).objects:
 if o.name in ('Pedestal','Bowl','Seat','Lid'):
  o.scale.x=1.049
group='B | Vanity'
y0=L-35.76
cy=(y0+L)/2
box('Toe kick',.22,19.85,y0+.58,L-.38,.31,4.38,'Vanity ash')
box('Case shadow',.28,21.8,y0+.45,L-.3,4.19,24.2,'Gasket')
box('Vanity end',.15,22.12,y0+.17,y0+.95,4.15,33,'Vanity ash')
box('Sink rail',20.66,21.88,y0+.22,L-.09,26,33,'Vanity ash')
for y,Y in [(y0+.29,cy-.059),(cy+.059,L-.22)]:
 box('Horizontal grain door',21.83,22.6,y,Y,4.14,32.89,'Vanity ash',.064)
 for v in [(y+Y)/2-3.14,(y+Y)/2+3.14]:
  box('Handle standoff',22.58,23.61,v-.17,v+.17,30.31,31.11,'Bronze')
 box('Rectangular bar pull',23.42,23.98,(y+Y)/2-3.37,(y+Y)/2+3.37,30.26,31.16,'Bronze',.056)
# Four continuous surfaces around the oval opening
cx=12.28
# Include the exact corners by sampling a rectangular perimeter at corresponding angles.
outer=[(x,y) for x,y,z in rect(11.72,cy,23.16,35.64,0,.165)]
def border(z):
 out=[]
 for (x,y),(X,Y) in zip(outer,outer[1:]+outer[:1]):
  N=24 if abs(x-X)+abs(y-Y)>2 else 1
  out.extend([(x+(X-x)*j/N,y+(Y-y)*j/N,z) for j in range(N)])
 return out
def bore(z):
 out=[]
 for x,y,_ in border(z):
  t=math.atan2((y-cy)/9,(x-cx)/6.85)
  out.append((cx+6.85*cos(t),cy+9*sin(t),z))
 return out
rows=[border(34.1),bore(34.1),bore(33),border(33)]
k=len(rows[0])
mesh('Veined stone top',sum(rows,[]),[(j*k+i,j*k+(i+1)%k,((j+1)%4)*k+(i+1)%k,((j+1)%4)*k+i) for j in range(4) for i in range(k)],stone,.076)
box('Splash',.11,.86,y0,L-.1,34.1,38.07,stone,.067)
box('Side splash',.85,23.27,L-.86,L-.09,34.1,38.07,stone,.065)
rings('Inset oval china',[ellipse(cx,cy,r,r*1.31,z) for r,z in [(7.09,33.06),(7.06,32.3),(6.71,30.44),(5.87,29.15),(4.38,28.21),(2.51,27.8),(1.15,27.64)]],por,cap=False)
cyl('Drain flange',cx,cy,27.59,27.79,1.22,chrome,.079)
cyl('Pop up drain',cx,cy,27.8,27.96,.89,chrome,.071)
lathe('Tap body',3.42,cy,[(1.33,34.12),(1.36,34.31),(1.15,34.4),(.94,36.08),(.91,40.41),(.87,40.5)],chrome)
rod('Mixer spout',(3.45,cy,39.13),(8.12,cy,37.45),.75,chrome,.15,.59)
rod('Flow restrictor',(8.05,cy,37.49),(8.26,cy,37.05),.525,'Ring')
cyl('Cartridge',3.42,cy,40.53,41.74,.864,chrome,.069)
box('Mixer lever',3.07,6.4,cy-.548,cy+.548,41.46,41.78,chrome,.144)
box('Mirror backing',.11,.52,y0+.28,L-.93,38.12,77.28,'Ring')
box('Polished mirror',.51,.77,y0+.22,L-.88,38.09,77.35,'Silvered glass',.06)
box('Sconce plate',.12,2.19,cy-12.5,cy+12.5,79.76,84.65,'Nickel',.11)
box('Opal glass sconce',2.18,3.33,cy-14.71,cy+14.71,79.26,85.41,'Pearl light',.19)
for y in [cy-10.4,cy+10.4]:box('Sconce clip',2.19,3.46,y-.15,y+.15,79.17,85.48,'Satin',.05)
for x in (10.2,23.8):
 box('Switch plate',x-1.42,x+1.42,L-.23,L,42,46.5,'Ceramic',.11)
 box('Switch insert',x-.67,x+.67,L-.39,L-.21,42.82,45.68,'White splash')
exec((D/'bath_details.py').read_text())
group='B | Lights'
area('Vanity light',(4.4,cy,82),(38,43,26),28,5,130,(1,.593,.263))
area('Ceiling reflection',(29,58,86),(24,43,4),33,26,7,(1,.75,.516))
area('Hall daylight',(41,122,50),(37,26,27),25,65,50,(.465,.647,1))
area('Under door spill',(44,102,79),(43,51,11),17,11,3,(1,.88,.72))
for lamp in a.col(group).objects:
 if lamp.type=='LIGHT' and lamp.name!='Vanity light':lamp.visible_glossy=False
sc.view_settings.exposure=-1.54
sc.view_settings.look='AgX - Very High Contrast'
sc.cycles.diffuse_bounces=5
sc.cycles.max_bounces=9
doorcam=cam('03 | Main bath',(49.2,115,55),.269,.249,25.5)
wide=cam('04 | Vanity and tub',(57.34,92.1,54),.821,.084,15.5)
wide.data.shift_y=-.017
plan=a.camera('05 | Bathroom plan',pos((37,48,51)),pos((37,48,0)),ortho=109*inch)
sc.camera=doorcam
def stripped():
 for name in ('B | Shower curtain','B | Listing decor'):
  if name in a.COLS:a.col(name).hide_render=True
 # Neutral light for inspecting surfaces without the warm lamp cast.
 bpy.data.lights['Vanity light'].color=(1,.84,.675)
 bpy.data.lights['Vanity light'].energy=104
 sc.camera=wide
if 'white' in sys.argv:
 stripped()
 sc.cycles.samples=32
 sc.cycles.adaptive_threshold=.03
 render('White bathroom',1200,900)
elif 'finish' in sys.argv:
 sc.cycles.samples=42;sc.cycles.adaptive_threshold=.029
 sc.render.resolution_x=990;sc.render.resolution_y=1320
 sc.render.filepath='//renders/August - Bathroom.png'
 bpy.context.preferences.filepaths.save_version=0
 for screen in bpy.data.screens:
  for ar in screen.areas:
   if ar.type=='VIEW_3D':
    ar.spaces.active.region_3d.view_perspective='CAMERA'
    ar.spaces.active.overlay.show_overlays=False
    ar.spaces.active.shading.color_type='MATERIAL'
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'August Kitchen and Bath.blend'))
 bpy.ops.render.render(write_still=True)
 stripped()
 sc.cycles.samples=40
 render('Bath fixtures',1200,900)
else:
 if 'plan' in sys.argv:
  sc.camera=plan;sc.cycles.samples=4;render('Bath plan',436,545)
 sc.cycles.samples=7
 sc.camera=doorcam;render('Bath proof',414,552)
 stripped();render('Fixtures proof',552,414)
