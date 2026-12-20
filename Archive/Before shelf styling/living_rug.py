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
my,mz=78,50   # wall plate on the bedroom wall, behind the sofa end by the kitchen
plate=slab('265 | wall plate',blk,166,167.57,my-.59,my+.59,mz,mz+13.19,.001)
piv=Vector((167.8,my,mz+12.2))
u=Vector((.8,-.6,0)).normalized()*cos(.21)+Vector((0,0,sin(.21)))
cw=piv-u*9;tip=piv+u*72
rod2('265 | pivot',(166,my,mz+12.2),tuple(piv),.35,blk)
rod2('265 | arm',tuple(cw),tuple(tip),.22,blk)
o=rod2('265 | counterweight',tuple(cw-u*1.5),tuple(cw+u*4),1.25,blk)
# reflector cone at the tip, opening down toward the seat
bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=3.6*.0254,radius2=.8*.0254,depth=4.6*.0254,end_fill_type='NOTHING',location=P(tip.x,tip.y,tip.z-2))
o=bpy.context.object;o.name='265 | reflector';o.rotation_euler=Vector((.25,-.2,1)).to_track_quat('Z','Y').to_euler()
o.modifiers.new('S','SOLIDIFY').thickness=.001;o.data.materials.append(blk);bpy.ops.object.shade_smooth()
bpy.ops.object.light_add(type='SPOT',location=P(tip.x,tip.y,tip.z-2.5));sl=bpy.context.object;sl.name='265 | bulb'
sl.data.energy=60;sl.data.spot_size=1.6;sl.data.spot_blend=.6;sl.data.shadow_soft_size=.02;sl.data.color=(1,.78,.55)
sl.rotation_euler=o.rotation_euler.copy();sl.rotation_euler.rotate_axis('X',pi)
alt265=[o for o in bpy.data.objects if o not in before]
for o in alt265:o.hide_render=True  # dropped for now, see Codex to do.md
lamps={'Tolomeo':silver}

# Arm table | solid wood, wraps the sofa arm by the lamp, near its front edge (arm y 74-82, top z 25.2)
oak=bpy.data.materials.new('Arm table oak');oak.use_nodes=True;on=oak.node_tree.nodes;ol=oak.node_tree.links;ob=on['Principled BSDF']
wv=on.new('ShaderNodeTexWave');wv.wave_type='BANDS';wv.bands_direction='X';wv.inputs['Scale'].default_value=3;wv.inputs['Distortion'].default_value=6;wv.inputs['Detail'].default_value=3
otc=on.new('ShaderNodeTexCoord');ol.new(otc.outputs['Object'],wv.inputs['Vector'])
orp=on.new('ShaderNodeValToRGB');orp.color_ramp.elements[0].color=(.20,.11,.05,1);orp.color_ramp.elements[1].color=(.36,.22,.11,1)
ol.new(wv.outputs['Fac'],orp.inputs['Fac']);ol.new(orp.outputs['Color'],ob.inputs['Base Color']);ob.inputs['Roughness'].default_value=.42
ax0,ax1=191,206.5
slab('Arm table | top',oak,ax0,ax1,74,83.1,25.35,26.2,.002)
# C on its side: foot on the floor slides under the arm, upright runs up the outside, top over the arm
slab('Arm table | upright',oak,ax0,ax1,82.35,83.1,.7,25.35,0)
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
pal=[(.42,.36,.28),(.18,.2,.24),(.55,.5,.42),(.62,.6,.55),(.3,.18,.12),(.12,.12,.12),(.48,.4,.3),(.7,.68,.62),(.22,.28,.26)]
bookm=[flat('Book %d'%i,c,.7) for i,c in enumerate(pal)]
def books(y0,y1,z,dx=11):
 y=y0
 while y<y1:
  t=random.uniform(.55,1.4);h=random.uniform(6.8,9.8)
  if y+t>y1:break
  slab('Book',random.choice(bookm),wx-dx,wx-1,y,y+t,z,z+h,.0008);y+=t+.03
def vase(y,z,r,h,c):
 bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r*.0254,depth=h*.0254,location=P(wx-7,y,z+h/2))
 o=bpy.context.object;o.data.materials.append(flat('Ceramic',c,.6));bpy.ops.object.shade_smooth()
 bv=o.modifiers.new('B','BEVEL');bv.width=.004;bv.segments=4
shelves=[top+12,top+24,top+36,top+48]
a0,a1=ups
for z in shelves:
 slab('BOAXEL | shelf',wht,wx-15,wx-.45,a0-.4,a1+.4,z-.55,z,.0008)
 for y in (a0+1.5,a1-1.5):slab('BOAXEL | bracket',wht,wx-12,wx-.45,y-.15,y+.15,z-2.2,z-.55,0)
for k,z in enumerate(shelves):
 if k==0:books(8,19,z);vase(25,z,2.2,6,(.55,.38,.26));vase(33,z,1.6,4.5,(.82,.8,.74))
 elif k==1:
  for i in range(3):slab('Magazine file',wht,wx-11,wx-1,8+i*3.3,10.9+i*3.3,z,z+10.5,.001)
  books(20,36,z)
 elif k==2:books(8,16,z);vase(21,z,1.8,7,(.16,.15,.14));books(27,37,z)
 else:books(10,22,z);slab('Box',flat('Basket',(.5,.36,.2),.8),wx-11,wx-1.5,26,36,z,z+5.5,.003)
# on the cabinet: a leaning print and a bowl
slab('Lean frame',white_f,wx-2.6,wx-1.6,10,21,top,top+13.5,.001)
slab('Lean mat',mat_m,wx-2.65,wx-2.55,10.8,20.2,top+.8,top+12.7,0)
slab('Lean print',flat('Print',(.55,.47,.38),.8),wx-2.7,wx-2.62,12.6,18.4,top+3,top+10.5,0)
vase(33,top,3,2.2,(.45,.3,.2))

# Sofa colours: (name, dark, light, sheen)
sofa=bpy.data.materials['SKEJBY | oatmeal weave']
sb=sofa.node_tree.nodes['Principled BSDF'];sr=sofa.node_tree.nodes['Color Ramp'].color_ramp.elements
colours=[
 ('Charcoal gray',(.006,.006,.006),(.030,.029,.028),.22),
 ('Brown',(.016,.008,.005),(.085,.046,.028),.3),
 ('Oatmeal',(.142,.107,.079),(.658,.555,.468),.112)]

views=[('Sofa',(278,105,47),(209,43,47),21.5,-2.27,-.158),
 ('From the kitchen',(209,164,56),(244,47,56),16.8,-2.28,-.117),
 ('Shelves',(212,64,46),(313,22,52),20,-2.25,.02)]
out=sel/'Living' if finish else Path('/tmp')
out.mkdir(exist_ok=True)
c=sc.camera
# Settled: charcoal gray sofa, bull print. Lamp is still being compared.
if 'all' not in sys.argv:
 colours=[colours[0]];arts={'Bull':arts['Bull']}
for lname,lparts in lamps.items():
 for k,ps in lamps.items():
  for o in ps:o.hide_render=k!=lname
 for aname,parts in arts.items():
  for k,ps in all_arts.items():
   for o in ps:o.hide_render=k!=aname
  for cname,d,l,sheen in colours:
   sr[0].color=(*d,1);sr[1].color=(*l,1)
   sb.inputs['Sheen Weight'].default_value=sheen
   sb.inputs['Sheen Tint'].default_value=(min(1,l[0]*6),min(1,l[1]*6),min(1,l[2]*6),1)
   for name,p,q,lens,ex,shift in views:
    c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler()
    c.data.lens=lens;c.data.shift_y=shift;c.data.shift_x=0
    sc.view_settings.exposure=ex
    for o in bpy.data.objects:
     if o.name.endswith('| glass'):o.visible_camera=name!='From the kitchen'  # grazing angle turns it into a mirror
    sc.render.filepath=str(out/f'{name} - {lname} lamp.png' if 'all' not in sys.argv else out/f'{name} - {cname} - {aname} - {lname} lamp.png')
    bpy.ops.render.render(write_still=True)
