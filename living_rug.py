"""Living room: olive viscose rug and sofa colour options.
blender -b -P living_rug.py            quick test renders to /tmp
blender -b -P living_rug.py -- finish  full renders into Layout studies/Selections/Living/
"""
import bpy,sys,bmesh
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
root=Path(__file__).resolve().parent
sel=root/'Layout studies'/'Selections'
bpy.ops.wm.open_mainfile(filepath=str(sel/'Bistro.blend'))
sc=bpy.context.scene
finish='finish' in sys.argv
sc.cycles.samples=48 if finish else 8
sc.cycles.adaptive_threshold=.02 if finish else .08
sc.render.resolution_x,sc.render.resolution_y=(1100,880) if finish else (500,400)
sc.render.use_persistent_data=True
def P(x,y,z):return Vector((x,-y,z))*.0254

# Rug | about 7 x 6.5, hand-loomed viscose look
x0,x1,y0,y1,h=175,257,17.5,94.5,.42  # same spot as the style studies
bm=bmesh.new()
bmesh.ops.create_cube(bm,size=1)
for v in bm.verts:v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),h/2+v.co.z*h))
for v in bm.verts:v.co=P(*v.co)
me=bpy.data.meshes.new('Rug');bm.to_mesh(me);bm.free()
rug=bpy.data.objects.new('Rug | olive viscose',me);sc.collection.objects.link(rug)
bv=rug.modifiers.new('Bevel','BEVEL');bv.width=.006;bv.segments=4
m=bpy.data.materials.new('Olive viscose');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links
b=N['Principled BSDF']
tc=N.new('ShaderNodeTexCoord')
big=N.new('ShaderNodeTexNoise');big.inputs['Scale'].default_value=3.5;big.inputs['Detail'].default_value=2;big.inputs['Distortion'].default_value=.4
L.new(tc.outputs['Object'],big.inputs['Vector'])
ramp=N.new('ShaderNodeValToRGB');e=ramp.color_ramp.elements
e[0].position,e[1].position=.2,.85
e[0].color=(.036,.046,.008,1);e[1].color=(.072,.088,.016,1)
L.new(big.outputs['Fac'],ramp.inputs['Fac']);L.new(ramp.outputs['Color'],b.inputs['Base Color'])
# pile direction patches drive the shimmer
L.new(big.outputs['Fac'],b.inputs['Anisotropic Rotation'])
b.inputs['Roughness'].default_value=.38
b.inputs['Anisotropic'].default_value=.75
b.inputs['Sheen Weight'].default_value=.6;b.inputs['Sheen Roughness'].default_value=.3
b.inputs['Sheen Tint'].default_value=(.42,.5,.16,1)
b.inputs['Specular IOR Level'].default_value=.62
fib=N.new('ShaderNodeTexNoise');fib.inputs['Scale'].default_value=900;fib.inputs['Detail'].default_value=2
L.new(tc.outputs['Object'],fib.inputs['Vector'])
bump=N.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.0006
L.new(fib.outputs['Fac'],bump.inputs['Height']);L.new(bump.outputs['Normal'],b.inputs['Normal'])
me.materials.append(m)

# Art over the sofa | bedroom wall face x=166, sofa runs y 9-82
def slab(n,m,x0,x1,y0,y1,z0,z1,b=.0015):
 bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
 for v in bm.verts:v.co=P((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0))
 me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();me.materials.append(m)
 o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
 if b:mo=o.modifiers.new('B','BEVEL');mo.width=b;mo.segments=2
 return o
def flat(n,c,r):
 m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
 b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
white_f=flat('Frame white',(.85,.85,.84),.35);black_f=flat('Frame black',(.012,.012,.012),.4);mat_m=flat('Mat board',(.86,.85,.82),.9)
glass=bpy.data.materials.new('Frame glass');glass.use_nodes=True;gb=glass.node_tree.nodes['Principled BSDF']
gb.inputs['Transmission Weight'].default_value=1;gb.inputs['Roughness'].default_value=0;gb.inputs['IOR'].default_value=1.12;gb.inputs['Specular IOR Level'].default_value=.25
def artwork(key,img,aspect,fm,has_glass):
 W,fr,mt,wall,yc,zc=54,1.25,2.25,166,45.5,58
 aw=W-2*fr-2*mt;ah=aw/aspect;H=ah+2*fr+2*mt
 y0,y1,z0,z1=yc-W/2,yc+W/2,zc-H/2,zc+H/2
 parts=[slab(key+' | frame top',fm,wall,wall+1.5,y0,y1,z1-fr,z1),slab(key+' | frame bottom',fm,wall,wall+1.5,y0,y1,z0,z0+fr),
  slab(key+' | frame left',fm,wall,wall+1.5,y0,y0+fr,z0+fr,z1-fr),slab(key+' | frame right',fm,wall,wall+1.5,y1-fr,y1,z0+fr,z1-fr)]
 iy0,iy1,iz0,iz1=y0+fr+mt,y1-fr-mt,z0+fr+mt,z1-fr-mt
 for n,a in [('top',(y0+fr,y1-fr,iz1,z1-fr)),('bottom',(y0+fr,y1-fr,z0+fr,iz0)),('left',(y0+fr,iy0,iz0,iz1)),('right',(iy1,y1-fr,iz0,iz1))]:
  parts.append(slab(key+' | mat '+n,mat_m,wall+.2,wall+1.05,*a,0))
 parts.append(slab(key+' | backing',mat_m,wall,wall+.2,y0+fr,y1-fr,z0+fr,z1-fr,0))
 # print plane, image u runs from plan y high (left as you face the wall) to low
 m=bpy.data.materials.new(key+' print');m.use_nodes=True;nt=m.node_tree
 t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/'refs'/'furniture items'/'art'/img))
 b=nt.nodes['Principled BSDF'];nt.links.new(t.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.75
 me=bpy.data.meshes.new(key+' print');xs=wall+.9
 me.from_pydata([P(xs,iy1,iz0),P(xs,iy0,iz0),P(xs,iy0,iz1),P(xs,iy1,iz1)],[],[(0,1,2,3)])
 uv=me.uv_layers.new()
 for i,(u,v) in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=(u,v)
 me.materials.append(m);o=bpy.data.objects.new(key+' print',me);sc.collection.objects.link(o);parts.append(o)
 if has_glass:
  g=slab(key+' | glass',glass,wall+1.12,wall+1.18,y0+fr,y1-fr,z0+fr,z1-fr,0);g.visible_shadow=False;parts.append(g)
 return parts
all_arts=arts={'Bull':artwork('Bull','drool bull.jpg',1938/1376,white_f,True),
 'Greyhounds':artwork('Greyhounds','drool blue greyhounds.jpg',2000/1333,black_f,True)}

# Floor lamp | chrome articulated, at the sofa end by the kitchen
chrome=bpy.data.materials.new('Lamp chrome');chrome.use_nodes=True;cb=chrome.node_tree.nodes['Principled BSDF']
cb.inputs['Base Color'].default_value=(.9,.9,.9,1);cb.inputs['Metallic'].default_value=1;cb.inputs['Roughness'].default_value=.12
def rod(n,a,b,r):
 a,b=P(*a),P(*b);d=b-a
 bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=r*.0254,depth=d.length,location=(a+b)/2)
 o=bpy.context.object;o.name=n;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(chrome)
 bpy.ops.object.shade_smooth();return o
def knob(n,c,r):
 bpy.ops.mesh.primitive_uv_sphere_add(radius=r*.0254,location=P(*c));o=bpy.context.object;o.name=n;o.data.materials.append(chrome);bpy.ops.object.shade_smooth();return o
lx,ly=171.5,89
bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=3*.0254,depth=.3*.0254,location=P(lx,ly,.15));o=bpy.context.object;o.name='Floor lamp | base';o.data.materials.append(chrome);bpy.ops.object.shade_smooth()
j1=(lx,ly,36);j2=(lx+2.5,ly-2.5,52);sh=(lx+11,ly-10,44)
rod('Floor lamp | stem',(lx,ly,.35),j1,.2);knob('Floor lamp | knee',j1,.32)
rod('Floor lamp | upper',j1,j2,.17);knob('Floor lamp | elbow',j2,.3)
rod('Floor lamp | arm',j2,sh,.15)
# dome shade, open toward the seat
bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=2.2*.0254,location=P(*sh))
o=bpy.context.object;o.name='Floor lamp | shade'
bm=bmesh.new();bm.from_mesh(o.data)
bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.2*.0254],context='VERTS');bm.to_mesh(o.data);bm.free()
o.rotation_euler=Vector((.55,-.35,-.6)).to_track_quat('Z','Y').to_euler()
o.modifiers.new('S','SOLIDIFY').thickness=.0015;o.data.materials.append(chrome);bpy.ops.object.shade_smooth()
bpy.ops.object.light_add(type='POINT',location=P(sh[0]+.6,sh[1]-.4,sh[2]-.9));L=bpy.context.object;L.name='Floor lamp | bulb';L.data.energy=18;L.data.shadow_soft_size=.02;L.data.color=(1,.78,.55)

silver=[o for o in bpy.data.objects if o.name.startswith('Floor lamp')]
# Alt lamp | 265-style wall lamp, 81" reach, 33" high, black steel, cast iron counterweight
blk=bpy.data.materials.new('Lamp black');blk.use_nodes=True;kb=blk.node_tree.nodes['Principled BSDF']
kb.inputs['Base Color'].default_value=(.012,.012,.012,1);kb.inputs['Roughness'].default_value=.45
def rod2(n,a,b,r,m):
 o=rod(n,a,b,r);o.data.materials[0]=m;return o
before=set(bpy.data.objects)
# 265 study, projecting triangular bracket and balanced 205 cm arm
my=81
slab('265 | plate',blk,166.1,167.67,my-.59,my+.59,54,67.19,.001)
piv=Vector((196.9,68,66.5))
for h in [54.8,66.5]:
 rod2('265 | bracket',(167.3,my,h),tuple(piv),.26,blk)
rod2('265 | hinge',(167.4,my,54),(167.4,my,67.7),.41,blk)
rod2('265 | joint',(196.2,68,66.5),(197.6,68,66.5),.64,blk)
u=Vector((.47,-.86,-.223)).normalized()
cw=piv-u*20;tip=piv+u*60.7
rod2('265 | arm',tuple(cw),tuple(tip),.255,blk)
def spun(n,p,d,r1,r2,h,m):
 bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=r1*.0254,radius2=r2*.0254,depth=h*.0254,location=P(*p))
 o=bpy.context.object;o.name=n;o.rotation_euler=P(*d).to_track_quat('Z','Y').to_euler();o.data.materials.append(m)
 for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
 return o
spun('265 | weight',cw+u*3.4,u,1.21,.42,6.8,blk)
axis=Vector((-.43,.22,-.88)).normalized()
rod2('265 | shade support',tip,tip+axis*1.2,.24,chrome)
spun('265 | socket',tip+axis*1.65,axis,.97,1.1,1.4,blk)
spun('265 | reflector',tip+axis*3.55,axis,1.13,2.53,3.32,blk)
spun('265 | diffuser',tip+axis*5.22,axis,2.35,2.35,.025,mat_m)
bpy.ops.object.light_add(type='AREA',location=P(*(tip+axis*5.29)));sl=bpy.context.object;sl.name='265 | bulb'
sl.data.energy=10;sl.data.shape='DISK';sl.data.size=.111;sl.data.color=(1,.76,.49)
sl.rotation_euler=P(*axis).to_track_quat('-Z','Y').to_euler()
alt265=[o for o in bpy.data.objects if o not in before]
for o in alt265:o.location.z+=.0254*7;o.hide_render=True
if any(k in sys.argv for k in ('small-preview','compare','site')):
 from mathutils import Matrix
 origin=P(166.1,81,73.5)
 s=150/205
 bpy.context.view_layer.update()
 for obj in alt265:
  offset=P(0,0,0) if obj.name.startswith(('265 | bracket','265 | plate','265 | hinge')) else P((196.9-166.1)*(57/85-s),-13*(57/85-s),0)
  scale=57/85 if obj.name.startswith(('265 | bracket','265 | plate','265 | hinge')) else s
  # Approved B: lower the whole small fixture 7 inches after scaling.
  obj.matrix_world=Matrix.Translation(origin+offset+P(0,0,-7))@Matrix.Scale(scale,4)@Matrix.Translation(-origin)@obj.matrix_world
lamps={'Tolomeo':silver}
if 'compare' in sys.argv:lamps['265 Small']=alt265
if 'small-preview' in sys.argv:lamps={'265 Small':alt265}
if 'small-preview' in sys.argv:
 for obj in silver:obj.hide_render=True
# Arm table | solid wood, wraps the sofa arm by the lamp, near its front edge (arm y 74-82, top z 25.2)
sys.path.insert(0,str(root))
from arm_oak import oak_board
oak=oak_board()
ax0,ax1=191,206.5
slab('Arm table | top',oak,ax0,ax1,74,83.1,25.35,26.2,.002)
# C on its side: foot on the floor slides under the arm, upright runs up the outside, top over the arm
slab('Arm table | upright',oak_board(True),ax0,ax1,82.35,83.1,.7,25.35,.0014)
slab('Arm table | foot',oak,ax0,ax1,75,83.1,0,.7,.0015)

# Corner wall by the slider | column face x=313.1, y 0-44.6. EKET 3x2 closed below, BOAXEL two bays above
import random;random.seed(7)
wht=flat('IKEA white',(.80,.80,.78),.5);rev=flat('Door reveal',(.25,.25,.24),.6)
wx=313.1;ey0,ey1=1.63,42.97;ez0=6;cube=13.78;cols=3
if 'eket105' not in sys.argv:  # chosen: EKET with legs, 70x35x80 cm, two full-height doors, birch legs
 cols=2;ey0,ey1=22.3-cube,22.3+cube;ez0=3.94
 for y in (ey0+1.2,ey1-1.2):
  for x in (wx-12,wx-1.5):
   bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.55*.0254,depth=ez0*.0254,location=P(x,y,ez0/2))
   bpy.context.object.data.materials.append(oak)
slab('EKET | carcass',wht,wx-13.2,wx,ey0,ey1,ez0,ez0+2*cube,.002)
for i in range(cols):
 for j in ([0] if cols==2 else range(2)):
  slab('EKET | door',wht,wx-13.78,wx-13.2,ey0+i*cube+.06,ey0+(i+1)*cube-.06,ez0+j*cube+.06,ez0+(j+1 if cols==3 else 2)*cube-.06,.001)
slab('EKET | reveal',rev,wx-13.3,wx-13.21,ey0+.2,ey1-.2,ez0+.2,ez0+2*cube-.2,0)
top=ez0+2*cube
ups=[22.3-15.75,22.3+15.75];rail=86   # one 80 cm bay, shelves 38 cm deep
slab('BOAXEL | top rail',wht,wx-.5,wx,ups[0]-.6,ups[-1]+.6,rail-1,rail,.0008)
for y in ups:slab('BOAXEL | upright',wht,wx-.45,wx,y-.5,y+.5,top+8,rail,.0006)
sys.path.insert(0,str(root))
from dining_options import sheers,wall
sheers(sc)
# One bulkhead height everywhere, kitchen to nook (listing photo): 94″, same as the dining band.
BH=94
def lift(o,below,to):
 mw=o.matrix_world;inv=mw.inverted()
 for v in o.data.vertices:
  w=mw@v.co
  if w.z<below*.0254:w.z=to*.0254;v.co=inv@w
for n in ('Back soffit','Return soffit','Bulkhead - corridor','Fridge partition extension'):lift(bpy.data.objects[n],BH-.5,BH)
mw=bpy.data.objects['Fridge partition'].matrix_world
for v in bpy.data.objects['Fridge partition'].data.vertices:
 w=mw@v.co
 if w.z>80*.0254:w.z=BH*.0254;v.co=mw.inverted()@w
# Nook band ends on the vent wall but leaves a gap before the hall corner (listing close-up).
o=bpy.data.objects['Bulkhead - dining band'];mw=o.matrix_world;inv=mw.inverted()
for v in o.data.vertices:
 w=mw@v.co
 if w.x<293*.0254:w.x=298*.0254;v.co=inv@w
for n in ('Sprinkler 11 escutcheon','Sprinkler 11 head'):bpy.data.objects[n].location.z+=(BH-90)*.0254
# Upper cabinets run up to the bulkhead (40″ IKEA wall units).
for o in list(sc.objects):
 if o.type=='MESH' and any(c.name=='Study | White kitchen' for c in o.users_collection):
  mw=o.matrix_world;inv=mw.inverted()
  if not any(87.5*.0254<(mw@v.co).z<88.6*.0254 for v in o.data.vertices):continue
  for v in o.data.vertices:
   w=mw@v.co
   if w.z>87.5*.0254:w.z+=(BH-88)*.0254;v.co=inv@w
# Dining ceiling: only the pendant hookup, like the listing photos. No pot lights.
for n in ('Recessed trim','Recessed trim.001','Spot','Spot.001'):
 bpy.data.objects[n].hide_render=bpy.data.objects[n].hide_viewport=True
from mathutils import Vector
cord=bpy.data.objects['Akari | cord'];canopy=bpy.data.objects['Estimated light connection']
mid=lambda o:sum((o.matrix_world@Vector(v) for v in o.bound_box),Vector())/8
d=mid(cord)-mid(canopy);d.z=0
canopy.location+=d
from limes import drop
drop(sc,P)
from shelf_corner import furnish
furnish(sc,P,slab,flat,wx,top,ups,wht)

# Kitchen | toe-kick LED under the base run and return, freestanding stainless fridge in the tower bay
for n in ('Fridge tower','Panelled fridge tower','Panelled fridge tower.001','Shadow reveal.015','Shadow reveal.016'):
 bpy.data.objects[n].hide_render=True
led=bpy.data.materials.new('Toe LED');led.use_nodes=True;lb=led.node_tree.nodes['Principled BSDF']
lb.inputs['Emission Color'].default_value=(1,.72,.42,1);lb.inputs['Emission Strength'].default_value=12;lb.inputs['Base Color'].default_value=(1,.9,.8,1)
slab('Toe LED | main run',led,166.5,213,170.1,170.6,3.72,3.95,0)
slab('Toe LED | return',led,164.6,165.1,129.5,168.5,3.72,3.95,0)
for n,loc,sx,sy in [('main',(189.7,170.6,3.6),46,1),('return',(164.9,149,3.6),1,39)]:
 bpy.ops.object.light_add(type='AREA',location=P(*loc));a=bpy.context.object;a.name='Toe wash | '+n
 a.data.shape='RECTANGLE';a.data.size=sx*.0254;a.data.size_y=sy*.0254;a.data.energy=9 if n=='main' else 8;a.data.color=(1,.72,.42)
steel=bpy.data.materials.new('Brushed stainless');steel.use_nodes=True;sb2=steel.node_tree.nodes['Principled BSDF']
sb2.inputs['Base Color'].default_value=(.74,.74,.73,1);sb2.inputs['Metallic'].default_value=1;sb2.inputs['Roughness'].default_value=.33;sb2.inputs['Anisotropic'].default_value=.7
grille=flat('Fridge grille',(.02,.02,.02),.6)
fx0,fx1=214,237.6
slab('Fridge | body',steel,fx0,fx1,169.4,191.5,.6,72.4,.003)
slab('Fridge | door',steel,fx0,fx1,167.4,169.4,28.6,72.4,.004)
slab('Fridge | drawer',steel,fx0,fx1,167.4,169.4,3.6,28.3,.004)
slab('Fridge | grille',grille,fx0+.5,fx1-.5,168,169.4,.6,3.4,0)
for z0,z1 in ((36,64),(14,24)):
 slab('Fridge | handle',steel,fx0+1.2,fx0+2,165.6,166.4,z0,z1,.002)
 for z in (z0+.5,z1-.5):slab('Fridge | standoff',steel,fx0+1.3,fx0+1.9,166.4,167.4,z-.4,z+.4,.001)
slab('Fridge | upper cabinet',flat('Lacquer white',(.8,.8,.79),.35),213.4,238.2,169.55,192.3,73.3,BH,0)

# 24" four-zone induction cooktop on the return, over the oven
for n in ('Two zone induction','Touch control','Touch control.001','Touch control.002'):bpy.data.objects[n].hide_render=True
glassk=flat('Cooktop glass',(.008,.008,.009),.08)
slab('Cooktop | glass',glassk,144.4,164.6,140.8,164.4,36.0,36.22,.001)
ringm=flat('Cooktop ring',(.16,.16,.16),.3)
for (cx,cy,r) in [(150,146.6,3.6),(150,158.2,3.0),(159.4,146.6,3.0),(159.4,158.2,3.6)]:
 bpy.ops.curve.primitive_bezier_circle_add(radius=r*.0254,location=P(cx,cy,36.225))
 cu=bpy.context.object;cu.data.bevel_depth=.0006;cu.data.materials.append(ringm)
for i in range(5):slab('Cooktop | touch',ringm,163.1,163.7,149+i*1.6,149.6+i*1.6,36.22,36.23,0)

# Sofa colours: (name, dark, light, sheen)
sofa=bpy.data.materials['SKEJBY | oatmeal weave']
# Keep the seam geometry, but dye it with the same fabric as the seats.
for o in sc.objects:
 if o.name.startswith('Fine upholstery seam'):
  o.data.materials[0]=sofa
sb=sofa.node_tree.nodes['Principled BSDF'];sr=sofa.node_tree.nodes['Color Ramp'].color_ramp.elements
colours=[
 ('Charcoal gray',(.014,.014,.014),(.058,.057,.055),.22),
 ('Brown',(.016,.008,.005),(.085,.046,.028),.3),
 ('Oatmeal',(.142,.107,.079),(.658,.555,.468),.112)]

views=[('Sofa',(278,105,47),(209,43,47),21.5,-2.27,-.158),
 ('From the kitchen',(209,164,56),(244,47,56),16.8,-2.28,-.117),
 ('Shelves',(212,64,46),(313,22,52),20,-2.25,.02),
 ('Kitchen',(244.32,63,53),(189,171,53),18.8,-2.77,.014),
 ('Fridge and toe light',(196,124,40),(222,172,24),22,-2.5,0),
 ('Cooktop',(190,140,66),(153,152,34),26,-2.6,0)]
views.append(('Shelf detail',(238,32,62),(311,22,62),24,-2.25,-.048))
if 'corner' in sys.argv:views=views[2:]
if finish and 'styling' not in sys.argv:views.extend([('Objects',(258,26,55),(304,22,45),36,-2.22,0),('Books',(254,28,78),(306,22,76),37,-2.22,0)])
if 'styling' in sys.argv:
 views=[views[-1],('Objects',(258,26,55),(304,22,45),36,-2.22,0),('Books',(254,28,78),(306,22,76),37,-2.22,0)]
 sc.render.resolution_x,sc.render.resolution_y=740,640
if 'update' in sys.argv:views=views[1:]
if 'essentials' in sys.argv:
 views=[('Curtains',(239,69,60),(273,7,59),31,-2.42,.04),('Track',(224,78,76),(193,141,103),31,-2.51,0)]
 sc.cycles.samples=10;sc.cycles.adaptive_threshold=.035
if 'features' in sys.argv:
 views=[('Arm table',(240,102,36),(196,76,15),35,-2.15,0),('Materials',(253,95,41),(225,46,6),39,-1.96,0)]
 sc.cycles.samples=12;sc.cycles.adaptive_threshold=.035
if finish and ('update' in sys.argv or 'corner' in sys.argv):
 sc.cycles.samples=16;sc.cycles.adaptive_threshold=.03
out=sel/'Living' if finish else Path('/tmp')
out.mkdir(exist_ok=True)
c=sc.camera
# Settled: charcoal gray sofa, bull print. Lamp is still being compared.
if 'all' not in sys.argv:
 colours=[colours[0]];arts={'Bull':arts['Bull']}
if 'compare' in sys.argv:
 arts=all_arts;views=views[:2];colours=colours[:1]
 sc.cycles.samples=10 if finish else 3;sc.cycles.adaptive_threshold=.04
if 'small-preview' in sys.argv:
 views=views[:2];sc.cycles.samples=5;sc.render.resolution_x,sc.render.resolution_y=720,576
 out=sel.parent/'Previews'
if 'dining-preview' in sys.argv:
 choose=wall(sc,P,flat,slab)
 out=sel.parent/'Previews'
 out.mkdir(exist_ok=True)
 sc.render.resolution_x,sc.render.resolution_y=800,600
 sc.cycles.samples=8
 sc.cycles.adaptive_threshold=.045
 views=[('Dining - shelves',(204,75,50),(308,77,50),19,-2.27,-.05),
        ('Barware',(309,86,58),(305,146,58),29,-2.27,.12),
        ('Dining - painting',(204,75,50),(308,77,50),19,-2.27,-.05)]
 views=views[1:2]+views[:1]
 if 'detail-only' in sys.argv:views=views[:1]
 if 'nook-only' in sys.argv:views=[v for v in views if v[0]=='Dining - shelves']
if 'limes-preview' in sys.argv:
 out=sel.parent/'Previews'/'Refinements';out.mkdir(exist_ok=True)
 sc.render.resolution_x,sc.render.resolution_y=800,600;sc.cycles.samples=40;sc.cycles.adaptive_threshold=.02
 views=[('Limes',(296,66,42),(313,85.5,30),55,-2.27,0)]
if 'refine-preview' in sys.argv:
 out=out/'Refinements';out.mkdir(exist_ok=True)
 sc.render.resolution_x,sc.render.resolution_y=800,600
 sc.cycles.samples=12
 views=[('Oak',(240,102,36),(196,76,15),35,-2.15,0),('Terracotta',(310,93,66),(305.5,145,66),40,-2.27,0),
        ('Charcoal',(278,105,47),(209,43,47),21.5,-2.27,-.158)]
 if 'detail-only' in sys.argv:views=views[:1]
if 'match' in sys.argv:
 exec(open('/private/tmp/claude-501/s/195260928173/scratchpad/m2.py').read());sys.exit(0)
if 'night-preview' in sys.argv:
 from night import night
 night(sc)
 choose=wall(sc,P,flat,slab);choose(True)
 for k,ps in all_arts.items():
  for o in ps:o.hide_render=k!='Bull'
 for o in alt265:o.hide_render=True
 cname,d,l,sheen=colours[0];sr[0].color=(*d,1);sr[1].color=(*l,1);sb.inputs['Sheen Weight'].default_value=sheen
 ev=float(([a.split('=',1)[1] for a in sys.argv if a.startswith('ev=')] or ['-.6'])[0])
 shots=[a.split('=',1)[1] for a in sys.argv if a.startswith('shot=')] or ['From the kitchen']
 extra={'Dining':((204,75,50),(308,77,50),19,-2.27,-.05)}
 sc.render.resolution_x,sc.render.resolution_y=880,704;sc.cycles.samples=32;sc.cycles.adaptive_threshold=.03
 for name in shots:
  p,q,lens,ex,shift=extra.get(name) or [v for v in views if v[0]==name][0][1:]
  c=sc.camera;c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.shift_y=shift
  sc.view_settings.exposure=ev+(ex+2.27)
  for o in bpy.data.objects:
   if o.name.endswith('| glass'):o.visible_camera=False
  sc.render.filepath=str(sel.parent/'Previews'/'Refinements'/f'Night - {name}.png');bpy.ops.render.render(write_still=True)
 sys.exit(0)
if 'site' in sys.argv:
 # One pass for every picture on the site, all from this scene, so nothing disagrees.
 import time
 spec={v[0]:v[1:] for v in views+[('Entry',(261,226,62),(261,32,62),21,-2.36,-.095),
  ('Objects',(258,26,55),(304,22,45),36,-2.22,0),('Books',(254,28,78),(306,22,76),37,-2.22,0),
  ('Curtains',(239,69,60),(273,7,59),31,-2.42,.04),('Track',(224,78,76),(193,141,103),31,-2.51,0),
  ('Arm table',(240,102,36),(196,76,15),35,-2.15,0),('Materials',(253,95,41),(225,46,6),39,-1.96,0),
  ('Dining',(204,75,50),(308,77,50),19,-2.27,-.05),('Barware',(309,86,58),(305,146,58),29,-2.27,.12)]}
 sc.render.resolution_x,sc.render.resolution_y=1100,880;sc.cycles.samples=48;sc.cycles.adaptive_threshold=.02
 if 'test' in sys.argv:sc.render.resolution_x,sc.render.resolution_y=550,440;sc.cycles.samples=6
 choose=wall(sc,P,flat,slab)
 cname,d,l,sheen=colours[0];sr[0].color=(*d,1);sr[1].color=(*l,1)
 sb.inputs['Sheen Weight'].default_value=sheen;sb.inputs['Sheen Tint'].default_value=(min(1,l[0]*6),min(1,l[1]*6),min(1,l[2]*6),1)
 lamp_sets={'Tolomeo':silver,'265 Small':alt265}
 def state(art='Bull',light='Tolomeo',bar=False):
  for k,ps in all_arts.items():
   for o in ps:o.hide_render=k!=art
  for k,ps in lamp_sets.items():
   for o in ps:o.hide_render=k!=light
  choose(bar)
 def shot(name,path):
  if 'test' not in sys.argv:
   # Keep the fine washi ribs legible in wide views.
   sharp=name in ('Dining','Nook','Bistro','From the kitchen','Barware')
   sc.render.resolution_x,sc.render.resolution_y=(1440,1152) if sharp else (1100,880)
   sc.render.filter_size=1.05 if sharp else 1.5
  if name in spec:
   p,q,lens,ex,shift=spec[name];c=sc.camera=main
   c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler()
   c.data.lens=lens;c.data.shift_y=shift;c.data.shift_x=0;sc.view_settings.exposure=ex
  else:
   sc.camera=bpy.data.objects[name];sc.view_settings.exposure=-2.27
  for o in bpy.data.objects:
   if o.name.endswith('| glass'):o.visible_camera=name!='From the kitchen'
  if night_mode:sc.view_settings.exposure+=1.67;path=sel/'Night'/path.relative_to(sel)
  if 'warm' in sys.argv:path=sel.parent/'Previews'/'Warm'/path.name  # test only, never overwrites the site
  path.parent.mkdir(exist_ok=True,parents=True);sc.render.filepath=str(path)
  t=time.time();bpy.ops.render.render(write_still=True);print('SITE',path.name,round(time.time()-t),'s',flush=True)
 night_mode='night' in sys.argv
 from night import night,hall
 night(sc) if night_mode else hall(sc,False)
 main=bpy.data.objects.new('Site camera',bpy.data.objects['Nook'].data.copy());sc.collection.objects.link(main)
 if 'walk' in sys.argv:
  sys.path.insert(0,str(root));from walkthrough import walk
  state(bar=True);walk(sc,P);sys.exit(0)
 if 'warm' in sys.argv:
  sys.path.insert(0,str(root));from walkthrough import warm;warm(sc)
 else:
  from living_finish import finish as approved;approved(sc,night_mode)  # Rug study selections
 jobs=[('Entry',sel/'Entry.png',{})]
 for n in ('From the kitchen','Sofa'):
  for art in ('Bull','Greyhounds'):
   for light in ('Tolomeo','265 Small'):
    f=f'{n} - Tolomeo lamp.png' if (art,light)==('Bull','Tolomeo') else f'{n} - {art} - {light}.png'
    jobs.append((n,sel/'Living'/f,dict(art=art,light=light)))
 for n in ('Shelves','Shelf detail','Objects','Books','Curtains','Track','Arm table','Materials'):jobs.append((n,sel/'Living'/f'{n} - Tolomeo lamp.png',{}))
 for n in ('Kitchen','Fridge and toe light','Cooktop'):jobs.append((n,sel/'Kitchen'/f'{n}.png',{}))
 jobs+=[('Dining',sel/'Dining'/'Dining - shelves.png',dict(bar=True)),('Dining',sel/'Dining'/'Dining - painting.png',dict(bar=False)),
  ('Barware',sel/'Dining'/'Barware.png',dict(bar=True)),('Barware',sel/'Dining'/'Barware - painting.png',dict(bar=False))]
 for n in ('Bistro','Espresso'):
  jobs.append((n,sel/f'{n}.png',dict(bar=True)))
  jobs.append((n,sel/'Dining'/f'{n} - painting.png',dict(bar=False)))
 for n in ('Detail','Nook','Desk','Lamp','Office','Setup'):jobs.append((n,sel/f'{n}.png',{}))
 only=[a.split('=',1)[1] for a in sys.argv if a.startswith('only=')]
 for n,path,st in jobs:
  if only and not any(o in path.name for o in only):continue
  sc.camera=main;state(**st);shot(n,path)
 sys.exit(0)
for lname,lparts in lamps.items():
 if 'wall-only' in sys.argv and lname=='Tolomeo':continue
 for k,ps in lamps.items():
  for o in ps:o.hide_render=k!=lname
 for aname,parts in arts.items():
  if 'compare' in sys.argv and ((aname=='Bull' and lname=='Tolomeo') or (not finish and (aname!='Greyhounds' or lname!='265 Small'))):continue
  for k,ps in all_arts.items():
   for o in ps:o.hide_render=k!=aname
  for cname,d,l,sheen in colours:
   sr[0].color=(*d,1);sr[1].color=(*l,1)
   sb.inputs['Sheen Weight'].default_value=sheen
   sb.inputs['Sheen Tint'].default_value=(min(1,l[0]*6),min(1,l[1]*6),min(1,l[2]*6),1)
   for name,p,q,lens,ex,shift in views:
    if 'dining-preview' in sys.argv:choose(name!='Dining - painting')
    c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler()
    c.data.lens=lens;c.data.shift_y=shift;c.data.shift_x=0
    sc.view_settings.exposure=ex
    for o in bpy.data.objects:
     if o.name.endswith('| glass'):o.visible_camera=name!='From the kitchen'  # grazing angle turns it into a mirror
    if 'compare' in sys.argv:
     sc.render.filepath=str(out/f'{name} - {aname} - {lname}.png')
     bpy.ops.render.render(write_still=True)
     continue
    if 'kitchen' in sys.argv and not name.startswith(('Kitchen','Fridge','Cooktop')):continue
    kout=(sel/'Kitchen') if finish else out;kout.mkdir(exist_ok=True)
    if name.startswith(('Kitchen','Fridge','Cooktop')):sc.render.filepath=str(kout/f'{name}.png');bpy.ops.render.render(write_still=True);continue
    sc.render.filepath=str(out/f'{name} - {lname} lamp.png' if 'all' not in sys.argv else out/f'{name} - {cname} - {aname} - {lname} lamp.png')
    bpy.ops.render.render(write_still=True)
