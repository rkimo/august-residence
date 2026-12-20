"""Blender 5, run in background with -P kitchen.py -- preview or -- final.
Local inches from the inside kitchen corner. +X to fridge, +Y to hall.
Proportions inferred from listing and standard appliance sizes, pending site survey.
"""
from pathlib import Path
import sys,math,random
from math import sin,cos,pi,radians
import bpy,bmesh
from mathutils import Vector,Matrix
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
# Use the original shell functions without triggering the old export and preview loop.
from types import ModuleType
a=ModuleType('shell')
a.__file__=str(D/'build_apartment.py')
exec(Path(a.__file__).read_text().rsplit('\nmain()',1)[0],a.__dict__)
a.reset()

a.setup_materials()
for fn in [a.build_shell,a.build_bulkheads,a.build_windows,a.build_doors,a.build_bedroom_closet,a.build_baths,a.build_ceiling_details,a.build_balcony,a.setup_scene]:fn()
sc=bpy.context.scene
for o in list(sc.objects):
 if o.type=='LIGHT' or o.name.startswith(('Floor ','Bulkhead - kitchen','Sprinkler 5 ','Wall - entry left')):
  bpy.data.objects.remove(o,do_unlink=True)
 elif o.type=='MESH' and o.data.materials[0].name=='Glass':o.visible_shadow=False
inch=.0254
wall=a.WALLS['powder right']
origin=a.to_bl(wall[0]+wall[2],a.WALLS['core wall (behind kitchen)'][1],0)
def pos(p):return origin+Vector(p)*inch
M=a.MATS
def mat(n,c,r=.4,m=0,emit=0):
 if isinstance(c,(int,float)):c=(c,c,c)
 b=a.mat(n,c,r,m).node_tree.nodes['Principled BSDF']
 if emit:
  b.inputs['Emission Color'].default_value=(*c,1)
  b.inputs['Emission Strength'].default_value=emit
 return b
def grain(n,axes,colors,r=.4,m=0,bump=0,detail=3,dist=.12):
 b=mat(n,colors[len(colors)//2][1],r,m)
 t=M[n].node_tree
 def node(kind,x,y):
  u=t.nodes.new('ShaderNode'+kind);u.location=(x,y);return u
 def link(u,k,v,j):t.links.new(u.outputs[k],v.inputs[j])
 g=node('NewGeometry',-1200,400)
 s=node('VectorMath',-1000,400);s.operation='MULTIPLY';s.inputs[1].default_value=axes
 link(g,'Position',s,0)
 noise=node('TexNoise',-770,400);noise.noise_dimensions='4D'
 noise.inputs['Scale'].default_value=1;noise.inputs['Detail'].default_value=detail;noise.inputs['Distortion'].default_value=dist
 rn=node('ObjectInfo',-1000,100);link(rn,'Random',noise,'W');link(s,0,noise,'Vector')
 ramp=node('ValToRGB',-510,380);els=ramp.color_ramp.elements
 for i,(p,c) in enumerate(colors):
  e=els[i] if i<2 else els.new(p);e.position=p;e.color=(*c,1)
 link(noise,0,ramp,0);link(ramp,0,b,'Base Color')
 if bump:
  bumpnode=node('Bump',-400,40);bumpnode.inputs['Distance'].default_value=bump;bumpnode.inputs['Strength'].default_value=.32
  link(noise,0,bumpnode,'Height');link(bumpnode,0,b,'Normal')
 return b
grain('Driftwood',(32,32,2.6),[(.23,(.369,.305,.25)),(.42,(.47,.403,.352)),(.57,(.522,.456,.402)),(.76,(.59,.536,.48))],.42,bump=.00032,detail=5)
grain('Salt and pepper',(194,194,194),[(.29,(.035,.027,.023)),(.418,(.085,.064,.05)),(.46,(.28,.23,.19)),(.54,(.58,.52,.46)),(.62,(.82,.79,.72)),(.74,(.41,.35,.29))],.23,bump=.00009,detail=2)
for i,f in enumerate([.78,.93,1,1.12,1.25]):
 grain('Smoked oak'+str(i),(39,4.9,30),[(p,tuple(.67*f*v for v in c)) for p,c in [(.24,(.056,.036,.025)),(.42,(.096,.067,.056)),(.53,(.122,.089,.079)),(.72,(.157,.121,.099))]],.405,bump=.00055,detail=5,dist=.84)
for n,axis in [('Inox',(3,4,1780)),('Satin',(1420,1420,2))]:
 grain(n,axis,[(.1,(.433,.441,.47)),(.52,(.56,.58,.62)),(.88,(.679,.692,.71))],.224,.95,.000006,2,0)
mat('Nickel',(.48,.43,.365),.265,.86)
mat('Mirror steel',(.73,.75,.77),.105,1)
mat('Black enamel',(.009,.008,.012),.23,.3)
mat('Gasket',.008,.55)
mat('Obsidian',(.006,.008,.012),.093,.24)
mat('Oven glass',(.009,.013,.016),.165,.43)
frost=mat('Reed glass',(.58,.63,.61),.285,.06)
tree=M['Reed glass'].node_tree
tint=tree.nodes.new('ShaderNodeBsdfTransparent');tint.inputs[0].default_value=(.868,.902,.91,1)
mix=tree.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.645
tree.links.new(frost.outputs[0],mix.inputs[1]);tree.links.new(tint.outputs[0],mix.inputs[2])
tree.links.new(mix.outputs[0],tree.nodes['Material Output'].inputs[0])
mat('Ceramic',(.84,.85,.86),.235)
mat('Plaster',(.84,.81,.73),.8)
mat('Mark',.55,.38)
mat('Ring',.095,.28,.57)
mat('LED',(.06,.75,.025),.3,0,1.2)
mat('Ash',(.22,.15,.11))
mat('Grout',(.68,.675,.66))
mat('White splash',(.8,.81,.82),.32)
mat('Linen',(.78,.76,.71),.81)
mat('Graphite',(.039,.032,.044),.88)
mat('End grain',(.46,.214,.068),.46)
mat('Gold',(.76,.395,.09),.28,.84)
mat('Dusk',(.255,.087,.123),.29,.69)
mat('Lens',.93,.2,0,.45)
random.seed(29)
group='K | Shell'
def obj(n,data,ma):
 o=bpy.data.objects.new(n,data);a.col(group).objects.link(o);data.materials.append(M[ma]);return o
def bevel(o,b):
 if b:
  md=o.modifiers.new('Soft edges','BEVEL');md.width=b*inch;md.segments=4;md.harden_normals=True;md.limit_method='ANGLE'
  md=o.modifiers.new('Face normals','WEIGHTED_NORMAL');md.keep_sharp=True
 return o
def mesh(n,verts,faces,ma,b=0,smooth=False):
 me=bpy.data.meshes.new(n)
 me.from_pydata([pos(p) for p in verts],[],faces);me.update()
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
 if smooth:
  for p in me.polygons:p.use_smooth=True
 return bevel(obj(n,me,ma),b)
def box(n,x,X,y,Y,z,Z,ma,b=.045):
 size=Vector((X-x,Y-y,Z-z))
 assert min(size)>0,(n,size)
 me=bpy.data.meshes.new(n)
 bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.transform(Matrix.Diagonal((*[k*inch for k in size],1)));bm.to_mesh(me);bm.free()
 o=obj(n,me,ma);o.location=pos(((X+x)/2,(Y+y)/2,(Z+z)/2));return bevel(o,min(b,min(size)*.47))
def rod(n,p,q,r,ma,b=.015,r2=None):
 v=Vector(q)-Vector(p);me=bpy.data.meshes.new(n)
 bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=48,radius1=r*inch,radius2=(r2 if r2!=None else r)*inch,depth=v.length*inch)
 for f in bm.faces:f.smooth=len(f.verts)==4
 bm.to_mesh(me);bm.free();o=obj(n,me,ma);o.location=(pos(p)+pos(q))/2;o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
 return bevel(o,b)
def cyl(n,x,y,z,Z,r,ma,b=.025,r2=None):return rod(n,(x,y,z),(x,y,Z),r,ma,b,r2)
def tube(n,pts,r,ma,loop=False):
 cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r*inch;cu.bevel_resolution=4;cu.use_fill_caps=True
 s=cu.splines.new('POLY');s.points.add(len(pts)-1);s.points.foreach_set('co',[c for p in pts for c in (*pos(p),1)]);s.use_cyclic_u=loop
 return obj(n,cu,ma)
def circle(n,x,y,z,r,d,ma):return tube(n,[(x+r*cos(i*pi/48),y+r*sin(i*pi/48),z) for i in range(96)],d,ma,True)
def label(txt,x,y,z,h,ma='Mark',side=True):
 cu=bpy.data.curves.new('Controls','FONT');cu.body=txt;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=h*inch;cu.extrude=.00002
 o=obj('Controls',cu,ma);o.location=pos((x,y,z));o.rotation_euler=(pi/2,0,pi/2 if side else pi)
def rings(n,rows,ma,b=0,cap=True,smooth=True):
 k=len(rows[0]);N=k*len(rows)
 faces=[(i,i-i%k+(i+1)%k,i-i%k+(i+1)%k+k,i+k) for i in range(N-k)]
 if cap:faces.extend([tuple(range(k)),tuple(range(N-k,N))])
 return mesh(n,sum(rows,[]),faces,ma,b,smooth)
def rect(x,y,w,d,z,r):
 return [(x+i*(w/2-r)+r*cos(t),y+j*(d/2-r)+r*sin(t),z) for l,(i,j) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for t in [l*pi/2+u*pi/20 for u in range(11)]]
def lathe(n,x,y,profile,ma):
 return rings(n,[[(x+r*cos(t*pi/48),y+r*sin(t*pi/48),z) for t in range(96)] for r,z in profile],ma)
# Soffit depth estimated by matching the visible return corner.
# Photo estimate, shared with the adjoining door alcove.
hall_z=88 if 'height-study' in sys.argv else 84 if 'lower-hall' in sys.argv else 90
box('Back soffit',0,98.88,0,45.6,hall_z,102,'Wall',.07)
box('Return soffit',0,26,45.6,65,hall_z,102,'Wall',.07)
box('Fridge partition',96,101,-54.48,27.9,0,90,'Plaster',.09)
box('Skirting',95.95,101.45,27.9,28.36,0,3.3,'Ceramic')
box('Skirting side',101,101.45,-54.48,28,0,3.3,'Ceramic')
box('Return casing',0,1.3,64.25,66,0,90,'Ceramic')
box('Return base',0,1.65,64,66.1,0,3.3,'Ceramic')
# Main room planks
box('Underlay',-143,186,-1,195,-1,-.085,'Ash',0)
for j in range(58):
 x=-143+j*5.7;y=-.9
 while y<195:
  end=min(195,y+(random.uniform(12,48) if y<0 else 48))
  if end-y>.06:box('Plank',x,x+5.68,y,end-.026,-.09,0,'Smoked oak'+str(random.randrange(5)),.032)
  y=end
for i,(x,y,w,h) in enumerate(a.FLOOR_RECTS[1:]):a.box('Wing floor',x,y,w,h,-.1,0,'Smoked oak2','Shell')
box('Splash back',0,71,0,.32,35,54,'White splash')
box('Splash return',0,.32,.32,64,35,54,'White splash')
def panel(side,n,u,U,d,D,z,Z,m,b=.04):
 return box(n,d,D,u,U,z,Z,m,b) if side else box(n,u,U,d,D,z,Z,m,b)
for side,u in [(False,34),(True,9),(True,56)]:
 panel(side,'Outlet plate',u-1.4,u+1.4,.32,.51,42.2,46.8,'Ceramic',.09)
 for z in (43.72,45.31):
  panel(side,'Receptacle',u-.66,u+.66,.5,.58,z-.72,z+.72,'White splash')
  for dx in (-.25,.25):panel(side,'Slot',u+dx-.04,u+dx+.04,.58,.59,z,z+.29,'Ring',0)
  panel(side,'Ground',u-.08,u+.08,.58,.59,z-.36,z-.19,'Ring',0)
group='K | Millwork'
def pull(side,u,d,z):
 for s in [-2.42,2.42]:panel(side,'Standoff',u+s-.18,u+s+.18,d,d+.9,z-.26,z+.26,'Nickel')
 panel(side,'Tab pull',u-2.99,u+2.99,d+.82,d+1.12,z-.395,z+.395,'Nickel',.055)
def door(s,u,U,d,z,Z,handle=True,glass=False):
 if glass:
  for edge in [u,U-1.87]:panel(s,'Aluminium stile',edge+.04,edge+1.83,d-.8,d,z,Z,'Satin')
  for end in [z,Z-1.88]:panel(s,'Aluminium rail',u+1.86,U-1.86,d-.8,d,end,end+1.88,'Satin')
  panel(s,'Frosted lift front',u+1.84,U-1.84,d-.34,d-.13,z+1.85,Z-1.85,'Reed glass')
 else:panel(s,'Slab front',u+.055,U-.055,d-.75,d,z,Z,'Driftwood',.055)
 if handle:pull(s,(u+U)/2,d,z+1.48 if z>=53 else Z-1.56)
box('Sink shelf',46,71,.35,23,4,5,'Driftwood')
for x in (46,70.16):box('Sink gable',x,x+.8,.35,23,4,34.7,'Driftwood')
box('Sink rail',46,71,22.4,23.11,30.5,34.83,'Driftwood')
box('Sink plinth',46,71,1,21.15,.14,4,'Driftwood')
box('Corner carcass',.35,28,.35,23,4,34.75,'Driftwood')
box('Blind return',.35,23,22,27.95,4,34.75,'Driftwood')
for s in [True,False]:
 panel(s,'Corner filler',23,28,22,23.85,3.8,34.85,'Driftwood')
 panel(s,'Corner kick',20,28,19.95,21,0,4,'Driftwood')
for x in [46,58.5]:door(False,x,x+12.5,23.84,4,34.68)
box('Drawer cabinet',.36,23,52,64,4,34.81,'Driftwood')
box('End panel',.4,23.1,63.35,64.07,.12,34.85,'Driftwood')
box('Drawer kick',.35,21,52,64,.1,4,'Driftwood')
for z,Z in [(4,17.3),(17.42,23.1),(23.22,28.88),(29,34.7)]:door(True,52,64,23.84,z,Z)
box('Over fridge',71,96,.04,11.45,73.4,hall_z-.04,'Driftwood')
door(False,71,96,12.25,73.4,hall_z-.16,False)
box('Back cabinet',.4,71,.4,11.45,68,hall_z,'Driftwood')
box('Interior',.4,71,.35,.99,54,68,'Driftwood')
box('Base shelf',.4,71,.39,11.55,54,54.72,'Driftwood')
box('Cupboard shelf',12.2,41.24,1,11.22,60.42,60.98,'Ceramic')
for x in [12.1,41.4,70.25]:box('Gable',x,x+.74,.4,11.51,54,68,'Driftwood')
for x in [12.32,41.66]:
 door(False,x,x+29.34,12.34,68.02,hall_z-.14)
 door(False,x,x+29.34,12.34,54.05,67.91,False,True)
for y,Y,z in [(12.37,28,54),(28,58,71),(58,64,54)]:
 box('Upper carcass',.4,11.58,y,Y,z,hall_z-.04,'Driftwood')
 door(True,y,Y,12.36,z+.04,hall_z-.14)
box('Corner closure',.4,11.7,11,12.35,54,hall_z,'Driftwood')
group='K | Stone and plumbing'
stone='Salt and pepper'
# Continuous countertop around a rounded undermount cutout
cx,cy=59.1,12.7
outer=rect(35.72,12.64,70.62,24.46,36,.1)
inner=rect(cx,cy,17.9,14.5,36,2.65)
down=lambda row:[(x,y,34.81) for x,y,z in row]
rows=[outer,inner,down(inner),down(outer)]
k=len(inner)
mesh('Granite with sink cutout',sum(rows,[]),[(j*k+i,j*k+(i+1)%k,((j+1)%4)*k+(i+1)%k,((j+1)%4)*k+i) for i in range(k) for j in range(4)],stone,.075)
box('Corner slab',.4,24.87,24.87,27.99,34.81,36,stone,.065)
box('Drawer slab',.36,24.88,52,64.49,34.81,36,stone,.09)
rings('Undermount basin',[rect(cx,cy,w,d,z,r) for w,d,z,r in [(18.2,14.8,34.85,2.75),(18.2,14.8,34.6,2.75),(17.7,14.3,28.6,2.7),(17.4,14,27.9,2.7),(16.5,13,27.45,2.4),(15,12,27.4,2.2),(4,4,27.1,1.99)]],'Inox',cap=False)
cyl('Drain',cx,cy,26.9,27.13,2.1,'Mirror steel')
cyl('Drain inset',cx,cy,27.13,27.16,1.56,'Gasket')
chrome='Mirror steel'
for z,Z,r in [(36,36.22,1.38),(36.2,40.6,.94),(40.6,41,.78),(41,46.6,.56)]:
 cyl('Mixer',59.15,3.27,z,Z,r,chrome,.07)
tube('Gooseneck',[(59.15,7.82-4.55*cos(t*pi/60),46.6+4.55*sin(t*pi/60)) for t in range(61)],.56,chrome)
cyl('Spray head',59.15,12.37,43.18,46.65,.88,chrome,.09,.6)
cyl('Aerator',59.15,12.37,43.08,43.3,.76,'Gasket')
rod('Mixer lever',(59.15,3.27,39),(56.15,3.27,39),.73,chrome)
rod('Lever',(56.45,3.27,39),(55.85,3.27,41.15),.19,chrome)
group='K | Cold storage'
box('Fridge housing',71.61,95.43,.35,25.31,.9,72.1,'Ring',.26)
box('Door seals',71.66,95.37,25.25,25.84,.95,72.04,'Gasket',.09)
for z,Z in [(1.06,30.95),(31.48,72.22)]:
 # Convex metal doors
 x0=83.51
 def front(i):return (x0+11.83*i,28.88-1.05*i*i)
 loop=[(x0-11.83,25.8),(x0+11.83,25.8)]+[front(i/32) for i in range(32,-33,-1)]
 ob=rings('Curved fridge front',[[(x,y,h) for x,y in loop] for h in [z,Z]],'Satin',.21,smooth=False)
 for p in ob.data.polygons:
  if p.normal.y>.65:p.use_smooth=True
grip=[(83.51+t*9.98,28.98-.75*t*t,31.44-1.61*(1-t**8)**.6) for t in [j/36 for j in range(-36,37)]]
mesh('Integrated freezer grip',grip+[(x,y,31.5) for x,y,z in grip],[(i,i+1,i+74,i+73) for i in range(72)],'Black enamel',smooth=True)
tube('Grip edge',grip,.057,'Satin')
box('Top hinge',85,90,25.25,27,72.09,72.67,'Satin',.14)
for x in (74,93):cyl('Foot',x,23,0,1.2,.7,'Gasket')
group='K | Dishwasher'
box('Dishwasher',28.15,45.86,1.3,23.45,4,34.76,'Gasket',.12)
box('Kick',28.2,45.86,1,21.65,.03,4,'Gasket')
box('Door skin',28.21,45.83,23.44,24.15,4.17,29.34,'Inox',.13)
box('Console',28.2,45.84,23.4,24.22,29.36,34.66,'Black enamel',.12)
box('Latch recess',35.5,41.86,24.22,24.34,30.18,31,'Gasket',.05)
for i in range(5):
 x=29.43+i*1.19
 rod('Control',(x,24.19,31.42),(x,24.39,31.42),.26,'Ring')
 rod('Lamp',(x,24.19,33.02),(x,24.25,33.02),.07,'Mark')
 label(['START','HEAT','DELAY','WASH','RINSE'][i],x,24.25,32,.23,'Mark',False)
rod('Badge',(44.94,24.2,30.3),(44.94,24.31,30.3),.29,'Inox')
group='K | Electric range'
black='Black enamel'
steel='Inox'
box('Range chassis',.64,23.95,28.09,51.91,.4,35.55,black,.19)
box('Kick',2,23,28.35,51.6,0,1.22,'Gasket')
box('Door surround',23.88,25.42,28.16,51.84,1.1,30.86,black,.19)
box('Warming drawer',25.41,25.94,28.34,51.66,1.28,8.98,steel,.24)
box('Inset grip',25.91,26.1,35.53,44.47,6.73,8.62,'Gasket',.08)
tube('Grip lip',[(26.1,35.6+i*.22,8.36-1.41*sin(i*pi/40)**.45) for i in range(41)],.121,'Ring')
box('Oven fascia',25.4,26,28.41,51.59,9.65,26.55,steel,.25)
box('Window trim',25.99,26.14,31.34,48.66,12.91,23.75,'Gasket',.07)
box('Window',26.12,26.17,31.57,48.43,13.13,23.53,'Oven glass')
for y in [29.6,50.4]:rod('End mount',(25.31,y,28.63),(27.1,y,28.63),.68,black)
tube('Oven handle',[(27+1.25*sin(t*pi/42),29.5+t*.5,28.64) for t in range(43)],.59,'Satin')
box('Front control panel',23.86,26.04,28.18,51.82,30.93,35.4,black,.24)
box('Trim',25.91,26.1,28.66,51.34,31.52,34.99,steel,.085)
for y in (35.05,38.35,41.65,44.95):
 for x,X,r,m in [(26.06,26.25,1.14,'Gasket'),(26.25,26.38,.98,chrome),(26.38,27.22,.91,black)]:
  rod('Dial',(x,y,33.26),(X,y,33.26),r,m,.063)
 box('Knob grip',27.19,27.56,y-.28,y+.28,32.44,34.08,'Ring',.14)
 box('Indicator',27.56,27.58,y-.04,y+.04,33.86,34,'Mark')
 for i in range(11):
  t=i*pi/6
  rod('Dial tick',(26.1,y+1.31*sin(t),33.26+1.31*cos(t)),(26.13,y+1.31*sin(t),33.26+1.31*cos(t)),.045,'Gasket',0)
box('Ceramic hob',.66,26,28.09,51.91,35.34,36.32,'Obsidian',.139)
for x,y,r in [(9,34.77,3.28),(9,45.22,4.23),(19.8,34.77,4.42),(19.8,45.22,3.38)]:
 circle('Element',x,y,36.34,r,.022,'Ring')
 circle('Ring inlay',x,y,36.34,r-.12,.014,'Ring')
box('Oven timer housing',.53,4.45,28.18,51.82,36.29,45.56,black,.53)
box('Timer trim',4.41,4.66,28.58,51.42,40,45.19,steel,.11)
box('Timer controls',4.64,4.78,35.38,44.62,40.57,44.56,'Oven glass')
label('4:29',4.8,40,43,.96,'LED')
for y in (36.57,38.1,40,41.9,43.43):label(' • ',4.81,y,41.63,.47)
for i in range(13):box('Vent',4.42,4.59,30+i*1.53,31.14+i*1.53,37.15,38.83,'Ring')
group='K | Microwave'
box('Hood',.35,14.72,28.1,57.9,54.13,70.96,'Gasket',.13)
box('Microwave',14.6,15.88,28.13,57.87,54.3,70.86,steel,.14)
box('Door glass',15.85,16.08,28.54,50.52,56.51,67.49,'Obsidian',.1)
box('Viewing glass',16.07,16.11,30.31,48.23,57.82,65.72,'Oven glass',.017)
box('Control pad',15.89,16.1,50.67,57.5,54.62,70.6,'Obsidian')
for i,row in enumerate(['COOK    TIME','POWER   DEFROST','1     2     3','4     5     6','7     8     9','STOP   0   START','LIGHT      FAN']):
 label(row,16.12,54.1,65.08-i*1.4,.42 if len(row)>13 else .54)
label('4:29',16.13,54.14,67.82,.81,'LED')
tube('Microwave pull',[(16+1.85*sin(t*pi/40)**.65,49.6,56.3+11.5*t/40) for t in range(41)],.56,'Satin')
rod('Roundel',(15.87,40,69.1),(16.03,40,69.1),.58,chrome)
for i in range(30):box('Filter',2,13.8,30+i*.85,30.48+i*.85,54,54.18,'Ring')
group='K | Four spot rail'
cyl('Canopy',55,55,100.78,102,2.95,'Nickel',.09)
for x in (54.59,55.41):cyl('Suspension',x,55,96.53,101,.2,chrome)
rod('Rail',(36,55,96.64),(74,55,96.64),.285,'Nickel')
for i,x in enumerate((38,49.4,60.6,72)):
 cyl('Spot stem',x,55,93.5,96.64,.21,chrome)
 h=Vector((x,55,93.68));v=Vector([(-.07,-.12,-1),(.13,-.31,-1),(-.48,-.2,-1),(.55,.65,-.56)][i]).normalized()
 for l,L,r,m in [(0,2,1.12,'Nickel'),(1.86,4.29,1.58,'Ceramic'),(4.28,4.32,1.34,chrome),(4.32,4.35,1.01,'Ring'),(4.35,4.4,.82,'Lens')]:
  rod('Pivot light',h+v*l,h+v*L,r,m,.06)
rod('Escutcheon',(67,45.55,95),(67,45.96,95),1.39,'Ceramic')
rod('Sprinkler',(67,45.95,95),(67,46.7,95),.49,chrome)
exec((D/'kitchen_render.py').read_text())
