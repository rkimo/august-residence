"""Approved living room finish, from the Rug study previews (Layout studies/Previews/Rug study).
Rug A brushed olive, charcoal SKEJBY weave with Jonathan-style seams, glossy marble,
floating EKET with a rear LED, window dividers raised 6 in, washi pendant.
Daytime also gets golden-hour sun, soft invisible interior fill and the left sheer lift.
Units: inches, world Y negative. Called by living_rug.py site."""
import bpy,bmesh
from pathlib import Path
from math import pi,cos,sin,ceil
from mathutils import Vector
RUG=Path(__file__).resolve().parent/'refs'/'furniture items'/'living room'/'CB2 Kole olive rug.jpeg'

def finish(s,night=False):
 inch=.0254
 # Rug A, brushed olive viscose
 m=bpy.data.materials['Olive viscose']
 N=m.node_tree.nodes;L=m.node_tree.links
 N.clear()
 def node(name,x,y):
  a=N.new('ShaderNode'+name);a.location=x,y;return a
 def bind(v,to):
  if isinstance(v,bpy.types.NodeSocket):L.new(v,to)
  else:to.default_value=v
 def math(op,a,b,x,y):
  n=node('Math',x,y);n.operation=op
  bind(a,n.inputs[0]);bind(b,n.inputs[1]);return n.outputs[0]
 def vector(v,op,val,x,y):
  n=node('VectorMath',x,y);n.operation=op
  bind(v,n.inputs[0]);bind(val,n.inputs[1]);return n.outputs[0]
 def noise(uv,scale,detail,x,y):
  n=node('TexNoise',x,y);bind(uv,n.inputs['Vector']);n.inputs['Scale'].default_value=scale
  n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=.68
  return n.outputs['Fac']
 tc=node('TexCoord',-1900,300)
 uv=tc.outputs['Generated']
 # Sample the inside of the product photo, with the loom lines parallel to the sofa.
 v=vector(uv,'MULTIPLY',(.685,.865,0),-1680,550)
 v=vector(v,'ADD',(.163,.065,0),-1480,550)
 tex=node('TexImage',-1270,550)
 tex.image=bpy.data.images.load(str(RUG))
 bind(v,tex.inputs['Vector'])
 lum=node('RGBToBW',-950,550)
 bind(tex.outputs[0],lum.inputs[0])
 # Compress the photographed lighting. Model the pile response separately.
 photo=math('POWER',lum.outputs[0],.5,-765,550)
 grain=math('SUBTRACT',photo,.375,-560,550)
 nap=noise(uv,6.8,7,-1400,40)
 streak=noise(vector(uv,'MULTIPLY',(1.6,15,1),-1690,-440),17,4,-1400,-440)
 fine=noise(uv,365,2,-1400,-900)
 def centred(v,k,x,y):return math('MULTIPLY',math('SUBTRACT',v,.5,x,y),k,x+175,y)
 fleck=math('ADD',centred(streak,.46,-1120,-430),centred(fine,.43,-1120,-770),-710,-430)
 a=math('ADD',centred(nap,1.13,-1120,30),fleck,-525,30)
 value=math('ADD',math('MULTIPLY',grain,1.42,-360,550),a,-145,360)
 value=math('ADD',value,.5,40,360)
 r=node('ValToRGB',240,510);bind(value,r.inputs[0])
 e=r.color_ramp.elements;e[0].position=.15;e[1].position=.85
 mid=e.new(.50)
 b=node('BsdfPrincipled',845,540)
 bind(r.outputs[0],b.inputs['Base Color'])
 b.inputs['Sheen Tint'].default_value=(.72,.69,.49,1)
 b.inputs['Sheen Roughness'].default_value=.51
 b.inputs['Anisotropic'].default_value=.52
 b.inputs['Specular IOR Level'].default_value=.32
 bind(math('MULTIPLY',nap,.62,200,-220),b.inputs['Anisotropic Rotation'])
 sh=node('MapRange',430,160);bind(value,sh.inputs[0]);sh.inputs[1].default_value=.33;sh.inputs[2].default_value=.79
 sh.inputs[3].default_value=.06;bind(sh.outputs[0],b.inputs['Sheen Weight'])
 rough=node('MapRange',420,-170);bind(value,rough.inputs[0]);rough.inputs[1].default_value=.22;rough.inputs[2].default_value=.76
 rough.inputs[3].default_value=.66;rough.inputs[4].default_value=.39;bind(rough.outputs[0],b.inputs['Roughness'])
 bump=node('Bump',385,-550);bump.inputs['Strength'].default_value=.38;bump.inputs['Distance'].default_value=.0013
 bind(fleck,bump.inputs['Height']);bind(bump.outputs[0],b.inputs['Normal'])
 out=node('OutputMaterial',1210,540);bind(b.outputs[0],out.inputs[0])
 for stop,col in zip(r.color_ramp.elements,[(.027,.028,.012),(.075,.076,.036),(.174,.166,.088)]):stop.color=(*col,1)
 sh.inputs[4].default_value=.62
 # Dark charcoal weave
 m=bpy.data.materials['SKEJBY | oatmeal weave']
 N=m.node_tree.nodes;L=m.node_tree.links
 b=N['Principled BSDF']
 p=node('NewGeometry',-2100,-240).outputs['Position']
 # Heathered yarn, small groups of lighter and darker fibres, plus the existing fine weave
 marle=noise(p,215,2,-1820,50)
 patch=noise(p,17,3,-1820,-350)
 yarn=noise(p,398,2,-1820,-740)
 speck=math('ADD',centred(marle,1.47,-1580,80),centred(yarn,1.02,-1580,-730),-1170,100)
 z=math('ADD',speck,centred(patch,.29,-1580,-350),-965,20)
 z=math('ADD',z,centred(N['Image Texture'].outputs[0],.34,-840,-310),-480,-60)
 z=math('ADD',z,.48,-265,-90)
 r=N['Color Ramp'];bind(z,r.inputs[0])
 e=r.color_ramp.elements
 e[0].position=.16;e[1].position=.84;e.new(.53);e.new(.71)
 for a,col in zip(e,[(.017,.016,.015),(.044,.041,.039),(.065,.061,.059),(.102,.097,.093)]):a.color=(*col,1)
 # Soft edge light across the rounded back and arms, tonal piping
 b.inputs['Roughness'].default_value=.78
 b.inputs['Specular IOR Level'].default_value=.24
 b.inputs['Sheen Tint'].default_value=(.42,.406,.391,1)
 b.inputs['Sheen Roughness'].default_value=.48
 shine=node('MapRange',-225,-680);bind(z,shine.inputs[0]);shine.inputs[3].default_value=.12;shine.inputs[4].default_value=.42
 bind(shine.outputs[0],b.inputs['Sheen Weight'])
 bump=node('Bump',-235,-435);bump.inputs['Strength'].default_value=.35;bump.inputs['Distance'].default_value=.00074
 bind(marle,bump.inputs['Height']);bind(N['Bump'].outputs[0],bump.inputs['Normal']);bind(bump.outputs[0],b.inputs['Normal'])
 # Jonathan-style folded seams
 for o in s.objects:
  if o.name.startswith('Fine upholstery seam'):o.hide_render=True
 up=Vector((0,0,1))
 def flange(name,path,loop):
  # Cross section through two pressed layers with a softened folded tip.
  profile=[(-.004,-.0026),(.003,-.0025),(.011,-.0019),(.0123,-.0013),(.0128,0),(.0123,.0013),(.011,.0019),(.003,.0025),(-.004,.0026)]
  verts=[];faces=[];w=len(profile);distance=0
  for i,(p,d,t) in enumerate(path):
   if i:distance+=(p-path[i-1][0]).length
   flex=.00065*sin(distance*47)+.0003*sin(distance*106)
   for x,h in profile:verts.append(p+d*x+t*(h+flex*x/.0128))
  for i in range(len(path) if loop else len(path)-1):
   j=(i+1)%len(path)
   for k in range(w):
    a=(k+1)%w
    faces.append((i*w+k,j*w+k,j*w+a,i*w+a))
  if not loop:faces.extend([tuple(range(w)),tuple(range(len(verts)-w,len(verts)))])
  me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces)
  bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(me);bm.free()
  for f in me.polygons:f.use_smooth=True
  ob=bpy.data.objects.new(name,me);s.collection.objects.link(ob);me.materials.append(m)
 for ob in list(s.objects):
  if ob.type!='MESH' or ob.active_material!=m:continue
  back='back' in ob.name
  n=36 if 'Crowned' in ob.name or 'end back' in ob.name else 54
  row=14 if back else 12
  def sample(k,i):
   v=ob.data.vertices[k*n+i%n]
   p=ob.matrix_world@v.co
   a=(ob.matrix_world.to_3x3()@v.normal);a.z=0
   return p,a.normalized()
  path=[]
  for i in range(n):
   p,a=sample(row,i);q,b2=sample(row,i+1)
   steps=max(1,ceil((q-p).length/.012))
   for j in range(steps):
    t=j/steps;u=a.lerp(b2,t).normalized()
    path.append((p.lerp(q,t),(.8*u+.6*up),(.8*up-.6*u)))
  flange('Top flange | '+ob.name,path,True)
  for i in range(4,n,9):
   if n==54 and i==(31 if back else 13):continue
   path=[]
   for k in range(1,row+1):
    p,u=sample(k,i)
    if k>=row-2:
     f=(k-row+3)/3
     p+=up*.006*f
    path.append((p,u,u.cross(up)))
   flange('Corner flange | '+ob.name,path,False)
 if not night:
  # Golden-hour sun from the dining window
  for o in s.objects:
   if o.type=='LIGHT':
    if any(k in o.name.lower() for k in ('daylight','window','bounce','reflection')):o.data.energy*=.33
    if o.name.startswith(('Table pool','Akari | bulb')):o.data.energy*=.26
   if o.name.startswith(('Window pane','Balustrade.')):o.visible_shadow=False
  s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.48
  for mat in bpy.data.materials:
   if mat.name.startswith('Day view'):
    nt=mat.node_tree
    em=nt.nodes.get('Emission')
    if not em:continue
    inp=em.inputs['Color']
    if not inp.is_linked:continue
    tex=inp.links[0].from_socket
    tone=nt.nodes.new('ShaderNodeMixRGB');tone.blend_type='MULTIPLY';tone.inputs[0].default_value=1
    tone.inputs[2].default_value=(.55,.428,.30,1)
    nt.links.new(tex,tone.inputs[1]);nt.links.new(tone.outputs[0],inp)
  sun=bpy.data.lights.new('Sun at dining window','SUN');sun.energy=34;sun.color=(1,.605,.267);sun.angle=.021
  ob=bpy.data.objects.new(sun.name,sun);s.collection.objects.link(ob)
  ob.rotation_euler=Vector((-1,.52,-.365)).to_track_quat('-Z','Y').to_euler()
 # Polished marble
 ma=bpy.data.objects['Carrara | 30 inch'].active_material.node_tree
 bs=ma.nodes['Principled BSDF']
 bs.inputs['Roughness'].default_value=.22
 for el in next(n for n in ma.nodes if n.type=='VALTORGB').color_ramp.elements:
  if .4<el.position<.64 and el.color[0]<.73:
   el.color=tuple(v*.67 for v in el.color[:3])+(1,)
 if not night:
  # Warm reflected light from the dining-side wall
  lamp=bpy.data.lights.new('Dining bounce','AREA');lamp.energy=4.5;lamp.color=(1,.804,.54);lamp.shape='DISK';lamp.size=.58
  fill=bpy.data.objects.new(lamp.name,lamp);s.collection.objects.link(fill)
  fill.location=Vector((293,-101,44))*.0254
  fill.rotation_euler=(Vector((313,-86,31))*.0254-fill.location).to_track_quat('-Z','Y').to_euler()
  # Broad, invisible pools of interior light. Keep the existing sun and sky.
  for name,p,q,size,power in [
   ('Lounge',(222,-66,91),(185,-57,25),1.40,48),
   ('Passage',(230,-132,90),(222,-82,13),1.78,38),
   ('Dining',(282,-73,89),(307,-79,27),1.18,23)]:
   light=bpy.data.lights.new(name+' soft fill','AREA')
   light.shape='DISK';light.size=size;light.energy=power;light.color=(1,.823,.645)
   light.specular_factor=0
   obj=bpy.data.objects.new(light.name,light);s.collection.objects.link(obj)
   obj.location=Vector(p)*.0254
   obj.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
   obj.visible_glossy=False
 for key,v in [('Roughness',.085),('IOR',1.57),('Coat Weight',.95),('Coat Roughness',.045),('Coat IOR',1.85)]:
  bs.inputs[key].default_value=v
 if not night:
  # Let the polished stone catch a brighter image of the outdoor light.
  for mat in bpy.data.materials:
   if not mat.name.startswith('Day view'):continue
   nt=mat.node_tree;em=nt.nodes.get('Emission')
   if not em:continue
   socket=em.inputs['Strength']
   ray=nt.nodes.new('ShaderNodeLightPath')
   gain=nt.nodes.new('ShaderNodeMath');gain.operation='MULTIPLY_ADD'
   nt.links.new(ray.outputs['Is Glossy Ray'],gain.inputs[0])
   gain.inputs[1].default_value=.23;gain.inputs[2].default_value=1
   mul=nt.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY'
   if socket.is_linked:nt.links.new(socket.links[0].from_socket,mul.inputs[0])
   else:mul.inputs[0].default_value=socket.default_value
   nt.links.new(gain.outputs[0],mul.inputs[1]);nt.links.new(mul.outputs[0],socket)
  bpy.data.objects['Day view 34'].visible_glossy=True
 s.cycles.sample_clamp_indirect=14
 s.cycles.blur_glossy=.05
 finish=ma.nodes.new('ShaderNodeBsdfAnisotropic')
 finish.inputs['Roughness'].default_value=.012
 coat=ma.nodes.new('ShaderNodeMixShader')
 coat.inputs[0].default_value=.53
 ma.links.new(bs.outputs[0],coat.inputs[1])
 ma.links.new(finish.outputs[0],coat.inputs[2])
 ma.links.new(coat.outputs[0],next(n for n in ma.nodes if n.type=='OUTPUT_MATERIAL').inputs[0])
 for el in next(n for n in ma.nodes if n.type=='VALTORGB').color_ramp.elements:
  el.color=tuple(v*.68 for v in el.color[:3])+(1,)
 for o in s.objects:
  if o.name.startswith(('Aluminium jamb','Frame upright','Glazing bead','Rail post','Rounded cap')):o.visible_glossy=True
 for leg in ['Cylinder','Cylinder.001','Cylinder.002','Cylinder.003']:
  obj=bpy.data.objects[leg]
  assert abs(obj.dimensions.z-.100076)<.001
  obj.hide_render=True
 led=bpy.data.lights.new('EKET | concealed LED','AREA')
 led.shape='RECTANGLE';led.size=.024;led.size_y=.652;led.energy=6.5;led.specular_factor=.05;led.color=(1,.57,.25)
 strip=bpy.data.objects.new(led.name,led);s.collection.objects.link(strip)
 strip.location=Vector((310.9,-22.3,3.74))*.0254
 strip.rotation_euler=(0,-.54,0);strip.visible_glossy=False
 # Move the entire transom assembly and sash edges, preserving profile widths.
 def raise_dividers(scene,delta):
  count=0
  for o in scene.objects:
   if o.type!='MESH' or not o.name.startswith(('Transom','Frame rail','Frame upright','Window pane','Glazing bead')):continue
   M=o.matrix_world;inv=M.inverted()
   p=M@(sum((Vector(q) for q in o.bound_box),Vector())/8)/inch
   if not (166<p.x<291 and -1<p.y<5 or 326<p.x<333 and -148<p.y<-44):continue
   if o.data.users>1:o.data=o.data.copy()
   for v in o.data.vertices:
    q=M@v.co
    if 82<q.z/inch<89:
     q.z+=delta*inch;v.co=inv@q
   if o.name.startswith('Transom'):count+=1
  assert count==4,count
  bpy.context.view_layer.update()
 raise_dividers(s,6)
 # Retain suspension point, cord, socket and 52 x 48 x 28 cm envelope.
 for o in s.objects:
  if o.name.startswith(('Akari | paper','Akari | spreader','Akari | wire ring')):o.hide_render=True
 if not night:
  bulb=bpy.data.objects['Akari | bulb'].data
  bulb.color=(1,.947,.868);bulb.energy=7.8;bulb.shadow_soft_size=.085
 def paper_mat(name,trans,colour):
  m=bpy.data.materials.new(name);m.use_nodes=True
  nt=m.node_tree;N=nt.nodes;L=nt.links
  bs=N['Principled BSDF'];bs.inputs['Roughness'].default_value=.89
  tc=N.new('ShaderNodeTexCoord')
  def noise(scale):
   n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4;n.inputs['Roughness'].default_value=.7
   L.new(tc.outputs['Object'],n.inputs['Vector']);return n.outputs[0]
  f=noise(740);g=noise(94)
  mix=N.new('ShaderNodeMixRGB');mix.inputs[0].default_value=.51
  L.new(f,mix.inputs[1]);L.new(g,mix.inputs[2])
  ramp=N.new('ShaderNodeValToRGB')
  for e,p,c in zip(ramp.color_ramp.elements,(.28,.71),(.50,1)):
   e.position=p;e.color=tuple(k*c for k in colour)+(1,)
  L.new(mix.outputs[0],ramp.inputs[0]);L.new(ramp.outputs[0],bs.inputs[0])
  bump=N.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.00034;bump.inputs['Strength'].default_value=.26
  L.new(f,bump.inputs['Height']);L.new(bump.outputs[0],bs.inputs['Normal'])
  glow=N.new('ShaderNodeBsdfTranslucent');L.new(ramp.outputs[0],glow.inputs[0])
  blend=N.new('ShaderNodeMixShader');blend.inputs[0].default_value=trans
  L.new(bs.outputs[0],blend.inputs[1]);L.new(glow.outputs[0],blend.inputs[2])
  L.new(blend.outputs[0],N['Material Output'].inputs[0])
  return m
 washi=paper_mat('Thin ivory washi',.42,(.94,.944,.939))
 rib=paper_mat('Wrapped bamboo',.18,(.88,.834,.747))
 join=paper_mat('Overlap',.275,(.955,.93,.884))
 wire=bpy.data.materials['Black wire']
 def tube(pts,r,mat,loop=False):
  cr=bpy.data.curves.new('Lantern frame','CURVE');cr.dimensions='3D';cr.bevel_depth=r*inch;cr.bevel_resolution=2
  sp=cr.splines.new('POLY');sp.points.add(len(pts)-1)
  for po,p in zip(sp.points,pts):po.co=(*p,1)
  sp.use_cyclic_u=loop;cr.materials.append(mat)
  ob=bpy.data.objects.new('Lantern | '+mat.name,cr);s.collection.objects.link(ob)
 def loc(x,y,z):return Vector((301+x,-88+y,z))*inch
 N=192;nr=26;steps=nr*6
 def surface(a,t,offset=0):
  # asymmetric shoulder, gentle rumpling at the paper overlaps
  # Smooth shoulder with a shallow rounded underside
  def bez(a,b,c,d,f):return (1-f)**3*a+3*f*(1-f)**2*b+3*f*f*(1-f)*c+f**3*d
  if t<.4:
   z=bez(60.04,60.35,61.6,63.65,t/.4)
   rad=bez(3.1,6.7,10.24,10.24,t/.4)
  else:
   z=bez(63.65,66.05,68.8,69.85,(t-.4)/.6)
   rad=bez(10.24,10.24,8.22,5.46,(t-.4)/.6)
  rad+=.036*cos(2*pi*nr*t)+.02*sin(7*a+2*t)+.012*sin(16*a-11*t)
  rad+=.034*cos(8*a)**36*sin(165*t+a)
  return loc((rad+offset)*cos(a),(rad+offset)*48/52*sin(a),z+.018*sin(6*a+13*t))
 verts=[surface(i*2*pi/N,j/steps) for j in range(steps+1) for i in range(N)]
 faces=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(steps) for i in range(N)]
 mesh=bpy.data.meshes.new('Open paper shell');mesh.from_pydata(verts,[],faces)
 for f in mesh.polygons:f.use_smooth=True
 mesh.materials.append(washi);ob=bpy.data.objects.new('Lantern | washi',mesh);s.collection.objects.link(ob)
 for j in range(nr+1):
  tube([surface(i*2*pi/N,j/nr,.004) for i in range(N)],.053 if j in (0,nr) else .027,rib,True)
 for k in range(8):
  a=k*pi/4
  tube([surface(a+.0018*sin(j*.68),j/steps,.01) for j in range(steps+1)],.042,join)
  if k%2==0:
   tube([surface(a,1),loc(0,0,69.82),surface(a+pi/2,1)],.026,wire)
   tube([surface(a,1),surface(a,0)],.022,wire)
 tube([loc(0,0,69.9),loc(0,0,68.35)],.087,wire)
 if not night:
  # The left stack hangs over solid wall, so nothing backlights it. Give it the glow the glass gives the right one.
  left=bpy.data.objects['Open linen curtain']
  m=left.active_material.copy();m.name='Voile | left lift'
  nt=m.node_tree;b=nt.nodes['Principled BSDF']
  b.inputs['Emission Color'].default_value=(1,.97,.93,1)
  b.inputs['Emission Strength'].default_value=.25
  left.data.materials[0]=m
