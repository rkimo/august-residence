import bpy,sys,bmesh,random,math
from math import sin,cos,pi
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
root=D/'Layout studies'/'Selections';root.mkdir(exist_ok=True)
finish='finish' in sys.argv
def style(idx):
 hybrid=idx==3
 k=0 if hybrid else idx
 bpy.ops.wm.open_mainfile(filepath=str(D/'Layout studies/Jonathan/Height study/Layout L - 9ft.blend'))
 sc=bpy.context.scene;sc.render.use_persistent_data=True
 random.seed(27);rng=random.uniform
 col=bpy.data.collections.new('01 | Bistro');sc.collection.children.link(col)
 def pick(*args):return args[k]
 def P(x,y,z):return Vector((x,-y,z))*.0254
 def paint(n,c,r=.45,metal=0,glow=0):
  m=bpy.data.materials.new(n);m.use_nodes=True
  if type(c)==str:c=tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))
  m.diffuse_color=(*c,1)
  b=m.node_tree.nodes['Principled BSDF']
  for a,v in [('Base Color',(*c,1)),('Roughness',r),('Metallic',metal),('Emission Color',(*c,1)),('Emission Strength',glow)]:b.inputs[a].default_value=v
  return m
 def grain(m,scale,amount,axis=(1,1,1),bump=.00042):
  t=m.node_tree;b=t.nodes['Principled BSDF'];c=b.inputs[0].default_value[:]
  n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4;n.inputs['Distortion'].default_value=.35
  a=t.nodes.new('ShaderNodeVectorMath');a.operation='MULTIPLY';a.inputs[1].default_value=axis
  t.links.new(t.nodes.new('ShaderNodeTexCoord').outputs['Object'],a.inputs[0]);t.links.new(a.outputs[0],n.inputs[0])
  ramp=t.nodes.new('ShaderNodeValToRGB')
  for e,s in zip(ramp.color_ramp.elements,(-1,1)):
   e.position=.5+s*.23;e.color=(*[v*(1+amount*s) for v in c[:3]],1)
  t.links.new(n.outputs[0],ramp.inputs[0]);t.links.new(ramp.outputs[0],b.inputs[0])
  bu=t.nodes.new('ShaderNodeBump');bu.inputs['Distance'].default_value=bump;bu.inputs['Strength'].default_value=.4
  t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
  return m
 def obj(n,data,p):
  o=bpy.data.objects.new(n,data);col.objects.link(o);o.location=P(*p);return o
 def mesh(n,m,p,verts,faces,smooth=False,bevel=0):
  d=bpy.data.meshes.new(n);d.from_pydata(verts,[],faces);d.update()
  bm=bmesh.new();bm.from_mesh(d);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(d);bm.free()
  o=obj(n,d,p);d.materials.append(m)
  if smooth:
   for f in d.polygons:f.use_smooth=len(f.vertices)<=4
  if bevel:
   mod=o.modifiers.new('Eased edges','BEVEL');mod.width=bevel*.0254;mod.segments=4;mod.harden_normals=True
   o.modifiers.new('Normals','WEIGHTED_NORMAL')
  return o
 def box(n,m,x,y,z,w,d,h,b=.04):
  return mesh(n,m,(x,y,z),[P(i*w/2,j*d/2,l*h/2) for l in (-1,1) for j in (-1,1) for i in (-1,1)],[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)],False,b)
 def lat(n,m,x,y,z,prof,aspect=1):
  N=144;end=(len(prof)-1)*N
  return mesh(n,m,(x,y,z),[P(max(r,.001)*cos(i*pi*2/N),max(r,.001)*sin(i*pi*2/N)*aspect,h) for h,r in prof for i in range(N)],[(j+i,j+(i+1)%N,j+N+(i+1)%N,j+N+i) for j in range(0,end,N) for i in range(N)]+[tuple(range(N)),tuple(range(end,end+N))],True)
 def cyl(n,m,x,y,z,r,h,aspect=1):
  b=min(.09,r*.09,h*.16)
  return lat(n,m,x,y,z,[(0,r-b),(b,r),(h-b,r),(h,r-b)],aspect)
 def ball(n,m,x,y,z,r,h=None,d=None):
  return lat(n,m,x,y,z,[((h or r)*sin(i*pi/32),r*cos(i*pi/32)) for i in range(-16,17)],(d or r)/r)
 def line(n,m,points,r):
  cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r*.0254;cu.bevel_resolution=3;cu.use_fill_caps=True
  s=cu.splines.new('POLY');s.points.add(len(points)-1)
  for v,p in zip(s.points,points):v.co=(*P(*p),1)
  cu.materials.append(m);return obj(n,cu,(0,0,0))
 def light(p,q,power,w,h,color=(1,.57,.28)):
  data=bpy.data.lights.new('Warm pool','AREA');data.shape='RECTANGLE';data.size=w*.0254;data.size_y=h*.0254;data.color=color;data.energy=power
  o=obj('Accent lighting',data,p);o.rotation_euler=(P(*q)-P(*p)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=False
 silver=paint('Polished steel','dfe4ea',.19,1)
 satin=paint('Satin aluminium','c0c5cb',.32,.88)
 ink=paint('Ink','211f21',.34)
 bone=paint('Porcelain','ede4d5')
 walnut=grain(paint('Smoked oak','815236' if hybrid else pick('584235','825639','48281e')) ,7,.46,(7,7,.6))
 stone=grain(paint('Honed limestone',pick('d6d2c7','e2cca6','ba9875'),.31),5,.23,(1,2,4))
 accent=paint('Accent','a34e2a' if hybrid else pick('183d9b','914021','76232b'),.27)
 metal=pick(silver,walnut,satin)
 warm=paint('Opal','ffba73',.32,0,pick(5,5,3))
 led=paint('Strip','ffce95',.3,0,6)
 honey=paint('Amber','8b3b0f',.17)
 glass=paint('Crystal','e5e8e3',.12)
 glass.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.88
 green=[paint('Leaves',c) for c in ['213824','40562e','658046','304422']]
 # Translucent white track panels retaining the pleat geometry.
 sheer=paint('Voile','ffffff',.94)
 tree=sheer.node_tree;nodes=tree.nodes
 mix=nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.245
 dif=nodes.new('ShaderNodeMixShader');dif.inputs[0].default_value=.64
 tree.links.new(nodes['Principled BSDF'].outputs[0],dif.inputs[1]);tree.links.new(nodes.new('ShaderNodeBsdfTranslucent').outputs[0],dif.inputs[2])
 tree.links.new(dif.outputs[0],mix.inputs[1]);tree.links.new(nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2]);tree.links.new(mix.outputs[0],nodes['Material Output'].inputs[0])
 def remat(o,m):o.data.materials[0]=m
 for o in list(sc.objects):
  n=o.name
  if n.startswith('Open linen'):
   remat(o,sheer)
   if n in ('Open linen curtain','Open linen curtain.001'):
    anchor=(167.25 if n.endswith('curtain') else 287.25)*.0254
    for v in o.data.vertices:v.co.x=anchor+(v.co.x-anchor)*1.79
  if n.startswith(('Corner footprint','Corner top','Glider')):bpy.data.objects.remove(o,do_unlink=True);continue

  if n.startswith(('Bistro top','Bistro foot','Pedestal','Chair seat','Bent back','Splayed leg','Seat pad','Back support','Warm diffuser','Opal centre','Pendant shade','Socket','Woven cord','Glider')):bpy.data.objects.remove(o,do_unlink=True)
  elif n.startswith(('Coffee maker','Drip tray','Brew head')):remat(o,satin)
 from mathutils import Matrix
 x,y=310.5,88
 white=paint('White enamel','f5f5f1',.23)
 lat('Tulip | enamel',white,x,y,0,[(.03,9.87),(.12,10),(.24,10),(.35,9.87),(.48,9.37),(.63,8.46),(.81,7.3),(1,6.25),(1.27,5.18),(1.58,4.3),(2,3.51),(2.5,2.93),(3.1,2.42),(4,1.98),(5.3,1.65),(7,1.41),(10,1.23),(14,1.15),(18,1.21),(21,1.38),(23,1.57),(24.7,1.87),(25.7,2.3),(26.45,2.94),(27,3.89),(27.38,5.37),(27.62,7),(27.75,7.48),(28.375,7.48)])
 marble=paint('Carrara | polished','f9f8f5',.26)
 tree=marble.node_tree;node=tree.nodes.new;link=tree.links.new
 tex=node('ShaderNodeTexCoord');vec=node('ShaderNodeVectorMath');vec.operation='MULTIPLY';vec.inputs[1].default_value=(1,2.1,1)
 link(tex.outputs['Object'],vec.inputs[0])
 noise=node('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=2.45;noise.inputs['Detail'].default_value=7;noise.inputs['Roughness'].default_value=.55;noise.inputs['Distortion'].default_value=.49
 link(vec.outputs[0],noise.inputs[0]);r=node('ShaderNodeValToRGB');link(noise.outputs[0],r.inputs[0])
 cm=r.color_ramp;cm.elements.remove(cm.elements[1])
 for pos,v in [(.25,.86),(.38,.96),(.437,.81),(.448,.26),(.452,.71),(.48,.86),(.52,.96),(.59,.82),(.6,.55),(.633,.9),(.72,.91)]:
  e=cm.elements.new(pos);e.color=(v,v*.992,v*.97,1)
 link(r.outputs[0],tree.nodes['Principled BSDF'].inputs[0])
 lat('Carrara | 30 inch',marble,x,y,28.375,[(0,14.13),(.025,14.32),(.29,14.9),(.39,14.98),(.46,15),(.55,14.99),(.61,14.94),(.625,14.84)])
 wood=grain(paint('Dark walnut','51382b',.34),6,.42,(10,10,.5))
 veneer=grain(paint('Dark walnut veneer','5d4030',.34),6,.39,(.52,8,10))
 for sign in (-1,1):
  existing=set(col.objects)
  def taper(a,b,ra,rb):
   u=P(*a);v=P(*b);d=v-u
   o=lat('Tapered leg',wood,*a,[(0,ra-.06),(.07,ra),(d.length/.0254,rb)])
   o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
  for side in (-1,1):
   taper((side*7.8,-7.2,0),(side*6.8,-5.7,17),.51,.88)
   taper((side*7.35,9.3,0),(side*6.9,6.1,16.6),.53,.9)
   taper((side*6.9,6.1,16.3),(side*6.92,8.4,30.8),.87,.68)
   box('Seat frame',wood,side*6.8,.2,15.69,1.14,12.2,1.98,.19)
   box('Rail',wood,0,side*5.7,15.69,13.65,1.12,1.98,.16)
  for back in (False,True):
   verts=[];faces=[];N=32
   for i in range(N+1):
    a=2*i/N-1
    for j in range(N+1):
     b=2*j/N-1
     if back:pt=((8.65-.64*b**8)*a,9.69-2.2*a*a+.39*b,28.83+b*(3.17-.78*a**8)-.2*a*a)
     else:pt=(a*(8.45-.46*b-1.05*b**8),7.85*b-1.78+1.05*a**8*(-b),17.45+.42*a*a+.19*b*b-.22*b**8)
     verts.append(P(*pt))
     t=len(verts)-1
     if i*j:faces.append((t,t-1,t-N-2,t-N-1))
   o=mesh('Curved back' if back else 'Saddle seat',veneer,(0,0,0),verts,faces,True)
   mod=o.modifiers.new('Bent wood','SOLIDIFY');mod.thickness=.56*.0254;mod.offset=0
   mod=o.modifiers.new('Rounded rim','BEVEL');mod.width=.185*.0254;mod.segments=4
  bpy.context.view_layer.update()
  a=-.35 if sign==1 else pi+.35
  mat=Matrix.Translation(P(x+21*sin(a),y+21*cos(a),0))@Matrix.Rotation(a,4,'Z')
  for o in set(col.objects)-existing:o.matrix_world=mat@o.matrix_world
 col=bpy.data.collections.new('02 | Entry workstation');sc.collection.children.link(col)
 black=paint('Graphite','252527',.38)
 rubber=paint('Rubber','121215',.64)
 frame=paint('White steel','f5f5f4',.32,.15)
 top=paint('Laminate','fbfaf8',.41)
 x,y=307,213.375
 W=48
 box('Desktop | 48 x 15.75 (JOY worker frame)',top,x,y,28.59,W,15.75,.82,.17)
 box('Support beam',frame,x,y,27.2,W-5.5,2.45,1.94,.08)
 for sx in (x-W/2+3.4,x+W/2-3.4):
  box('Foot',frame,sx,y,.88,2.18,16,1.24,.23)
  for sy in [207,219.5]:cyl('Glide',rubber,sx,sy,0,.8,.29)
  box('Lift',frame,sx,y,10,2.21,2.68,17.3,.12)
  box('Column',frame,sx,y,22.5,1.94,2.35,10,.08)
  box('Support',frame,sx,y,27.74,2.14,12,.86,.12)
 box('Controller',frame,x+W/2-4.05,220.7,27.67,4.18,1.55,1.02,.21)
 box('Display',black,x+W/2-5.18,221.49,27.67,1.32,.08,.59)
 for i in range(4):ball('Key',silver,x+W/2-4.03+i*.49,221.5,27.66,.159)
 # Left rear clamp, elbow behind monitor
 box('Clamp',frame,292.8,205.21,28.6,2.4,.42,2.8,.09)
 box('Clamp plate',frame,292.8,206.48,29.18,2.4,3,.36,.1)
 cyl('Mount',frame,292.8,206.6,29.33,1.06,1.32)
 cyl('Arm post',frame,292.8,206.6,30.6,.55,6)
 for i,(a,b) in enumerate([((292.8,206.6,35.7),(298.6,204.7,37.7)),((298.6,204.7,37.7),(308,207.2,41.8))]):
  line('White arm',frame,[a,b],.65)
  cyl('Pivot',frame,*a[:2],a[2]-1,.84,2)
 box('Mount plate',frame,308,207.45,41.8,4,.56,4,.16)
 box('Monitor',black,308,208.33,42.8,24.2,1.29,14.1,.22)
 screen=paint('Display orange','ef5517',.27,0,.84);nt=screen.node_tree
 tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=1.46;tex.inputs['Detail'].default_value=.42
 nt.links.new(nt.nodes.new('ShaderNodeTexCoord').outputs['Generated'],tex.inputs[0])
 ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(.008,.009,.057,1)
 for pos,color in [(.35,(.04,.018,.13,1)),(.51,(.67,.027,.018,1)),(.61,(1,.23,.012,1)),(.77,(1,.63,.12,1))]:
  ramp.color_ramp.elements.new(pos).color=color
 nt.links.new(tex.outputs[0],ramp.inputs[0])
 for sock in ['Base Color','Emission Color']:nt.links.new(ramp.outputs[0],nt.nodes['Principled BSDF'].inputs[sock])
 box('Screen',screen,308,208.99,42.82,23.7,.04,13.6,.019)
 # 13 inch closed MacBook and compact keyboard
 mac=paint('MacBook','adadb1',.29,.69)
 box('MacBook',mac,315.6,211.36,29.25,11.97,8.46,.47,.21)
 box('Seam',ink,315.6,211.36,29.39,11.89,8.4,.035,.016)
 box('Lid',mac,315.6,211.36,29.46,11.96,8.44,.132,.064)
 for xx in [315.49,315.71]:ball('Mark',black,xx,211.36,29.533,.245,.012,.33)
 ball('Leaf',black,315.68,210.94,29.535,.071,.01,.12)
 box('Keyboard',mac,304.4,217.95,29.18,11.1,4.53,.36,.15)
 for j in range(6):
  for i in range(15):
   if j==5 and 4<=i<=9:continue
   box('Keycap',black,299.36+i*.72+(2.16 if i==3 and j==5 else 0),216.16+j*.71,29.42,4.97 if i==3 and j==5 else .638,.59,.15,.054)
 ball('Mouse',bone,314.5,218.31,29.22,1.12,.61,2.04)
 # Mesh task chair
 x,y=308,226.6
 for i in range(5):
  a=2*pi*i/5+.22;u,v=cos(a),sin(a)
  line('Spoke',satin,[(x,y,4),(x+10.8*u,y+10.8*v,2.66)],.61)
  cyl('Fork',black,x+10.8*u,y+10.8*v,1.1,.53,1.72)
  for off in [-.46,.46]:
   o=cyl('Caster',rubber,x+10.8*u+off-.17,y+10.8*v,1.04,1.04,.4);o.rotation_euler.y=pi/2
 cyl('Lift',silver,x,y,3,1.08,8);cyl('Sleeve',black,x,y,10,1.55,6.8)
 box('Tilt',black,x,y,16,10,12,2.05,.72)
 fabric=grain(paint('Black fabric','232429',.83),360,.42)
 box('Seat',fabric,x,y,18,18.6,17.8,2.63,1.3)
 net=paint('Air mesh','17171b',.82)
 nt=net.node_tree;mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.32
 nt.links.new(nt.nodes['Principled BSDF'].outputs[0],mix.inputs[1]);nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
 def back(t,u):return (x+u*(8.6+.8*t),y+9.6+2.25*t-1.94*u*u-1.44*sin(4.5*t),19+17*t-.54*u*u)
 vs=[P(*back(i/24,j/12-1)) for i in range(25) for j in range(25)]
 mesh('Mesh back',net,(0,0,0),vs,[(i,i+1,i+26,i+25) for i in range(600) if i%25<24],True)
 for t in [0,1]:line('Border',black,[back(t,j/12-1) for j in range(25)],.44)
 for i in range(1,110):line('Weave',rubber,[back(j/16,i/55-1) for j in range(17)],.019)
 for side in [-1,1]:
  line('Frame',black,[back(i/24,side) for i in range(25)],.46)
  xx=x+9.7*side
  line('Arm',black,[(x+6*side,y,16),(xx,y,17),(xx,y,25.3)],.67)
  box('Arm pad',black,xx,y,25.6,2.21,9.5,1.03,.5)
  line('Lumbar',black,[(x,y,16),(x+5*side,y+10,17),(x+6*side,y+10,22),back(.42,.82*side)],.74)
 line('Brace',black,[(a,b+.65,c) for a,b,c in (back(.43,j/12-1) for j in range(25))],.55)
 bpy.context.view_layer.update()
 facing=Matrix.Translation(P(317.375,227.4,0))@Matrix.Rotation(-pi/2,4,'Z')@Matrix.Translation(-P(307,213.375,0))
 for ob in col.objects:ob.matrix_world=facing@ob.matrix_world
 # Japandi wall light on the closet wall to his left: oak backplate, concrete drum
 oak=grain(paint('Oak backplate','8c5a37',.52),9,.38,(.5,.5,9))
 concrete=paint('Cast concrete','d9d5cc',.86);ct=concrete.node_tree;cb=ct.nodes['Principled BSDF']
 cn=ct.nodes.new('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=900;cn.inputs['Detail'].default_value=2
 cr=ct.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.6;cr.color_ramp.elements[0].color=(.69,.67,.62,1);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[0].color=(.42,.4,.36,1);cr.color_ramp.elements[1].color=(.69,.67,.62,1)
 ct.links.new(cn.outputs[0],cr.inputs[0]);ct.links.new(cr.outputs[0],cb.inputs[0])
 cbu=ct.nodes.new('ShaderNodeBump');cbu.inputs['Distance'].default_value=.0006;ct.links.new(cn.outputs[0],cbu.inputs['Height']);ct.links.new(cbu.outputs[0],cb.inputs['Normal'])
 diffuser=paint('Warm diffuser','fff1dc',.4,0,22)
 lx,wall,lz=307.25,203.04,50
 box('Wall light | oak plate',oak,lx,wall+.5,lz,3.9,1,11.8,.12)
 sconce=[cyl('Wall light | concrete drum',concrete,0,0,-2.5,2.75,2.5),cyl('Wall light | diffuser',diffuser,0,0,-2.58,2.3,.1)]
 tilt=Matrix.Translation(P(lx+.9,wall+3.3,lz+4.1))@Matrix.Rotation(-(pi/2-.6),4,'X')@Matrix.Rotation(-.75,4,'Y')
 for ob in sconce:ob.matrix_world=tilt@ob.matrix_world
 sp=bpy.data.lights.new('Wall light | spot','SPOT');sp.energy=22;sp.color=(1,.78,.55);sp.spot_size=1.9;sp.spot_blend=.6;sp.shadow_soft_size=.05
 so=obj('Wall light | spot',sp,(0,0,0));so.matrix_world=tilt@Matrix.Translation(P(0,0,-2.7))

 # 03 | Coffee bar: two-door dark burl cabinet with chrome trim, polished espresso machine
 for o in list(sc.objects):
  if any(c.name=='Layout L | Coffee bar' for c in o.users_collection):bpy.data.objects.remove(o,do_unlink=True)
 col=bpy.data.collections.new('03 | Coffee bar');sc.collection.children.link(col)
 def burl(n,seed):
  m=paint(n,'4a2814',.2);t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF']
  b.inputs['Coat Weight'].default_value=.7;b.inputs['Coat Roughness'].default_value=.06
  sep=N('ShaderNodeSeparateXYZ');L(N('ShaderNodeTexCoord').outputs['Object'],sep.inputs[0])
  ax=N('ShaderNodeMath');ax.operation='ABSOLUTE';L(sep.outputs[0],ax.inputs[0])
  az=N('ShaderNodeMath');az.operation='ABSOLUTE';L(sep.outputs[2],az.inputs[0])
  cmb=N('ShaderNodeCombineXYZ');L(ax.outputs[0],cmb.inputs[0]);L(sep.outputs[1],cmb.inputs[1]);L(az.outputs[0],cmb.inputs[2])
  mp=N('ShaderNodeMapping');mp.inputs['Location'].default_value=(seed,seed*.7,seed*1.3);L(cmb.outputs[0],mp.inputs[0])
  fig=N('ShaderNodeTexNoise');fig.inputs['Scale'].default_value=10;fig.inputs['Detail'].default_value=9;fig.inputs['Roughness'].default_value=.62;fig.inputs['Distortion'].default_value=3.2;L(mp.outputs[0],fig.inputs[0])
  ramp=N('ShaderNodeValToRGB');cr=ramp.color_ramp
  cr.elements[0].position=.3;cr.elements[0].color=(.035,.013,.005,1);cr.elements[1].position=.72;cr.elements[1].color=(.24,.09,.028,1)
  for pos,c in [(.45,(.06,.022,.008,1)),(.55,(.15,.058,.018,1)),(.6,(.075,.028,.01,1))]:cr.elements.new(pos).color=c
  L(fig.outputs[0],ramp.inputs[0])
  vor=N('ShaderNodeTexVoronoi');vor.inputs['Scale'].default_value=95;vor.inputs['Randomness'].default_value=1;L(fig.outputs['Color'],vor.inputs[0])
  eye=N('ShaderNodeMath');eye.operation='LESS_THAN';eye.inputs[1].default_value=.17;L(vor.outputs['Distance'],eye.inputs[0])
  clu=N('ShaderNodeTexNoise');clu.inputs['Scale'].default_value=5;L(mp.outputs[0],clu.inputs[0])
  cm=N('ShaderNodeMath');cm.operation='GREATER_THAN';cm.inputs[1].default_value=.56;L(clu.outputs[0],cm.inputs[0])
  mask=N('ShaderNodeMath');mask.operation='MULTIPLY';L(eye.outputs[0],mask.inputs[0]);L(cm.outputs[0],mask.inputs[1])
  mix=N('ShaderNodeMix');mix.data_type='RGBA';mix.inputs['B'].default_value=(.012,.005,.002,1);L(mask.outputs[0],mix.inputs['Factor']);L(ramp.outputs[0],mix.inputs['A'])
  L(mix.outputs['Result'],b.inputs['Base Color'])
  bu=N('ShaderNodeBump');bu.inputs['Distance'].default_value=.0002;bu.inputs['Strength'].default_value=.15;L(fig.outputs[0],bu.inputs['Height']);L(bu.outputs[0],b.inputs['Normal'])
  return m
 chrome=paint('Mirror chrome','e9edf1',.04,1)
 plinth=paint('Black plinth','141212',.5)
 cx,W,back,Dp=303.75,32,147,17;front=back-Dp;cy=back-Dp/2
 box('Burl | plinth',plinth,cx,cy+1,1.75,W-3,Dp-3,3.5,.05)
 box('Burl | carcass',burl('Burl carcass',.3),cx,cy+.4,17.75,W,Dp-.8,28.5,.06)
 box('Burl | top',burl('Burl top',1.7),cx,cy,32.25,W,Dp,1,.08)
 for z in (4.15,31.55):box('Chrome band',chrome,cx,front+.12,z,W,.3,.32,.03)
 for i,sx in enumerate((-1,1)):
  box('Burl door',burl('Burl door %d'%i,2.6),cx+sx*W/4,front+.7,17.85,W/2-.42,.75,27.1,.05)
 box('Chrome stile',chrome,cx,front+.15,17.85,.42,.4,27.4,.03)
 for sx in (-1,1):box('Chrome edge',chrome,cx+sx*(W/2-.1),front+.15,17.85,.3,.36,27.4,.03)
 Z=32.75
 # Espresso machine, polished stainless box with E61 style group
 mx,my=311.2,139.5
 for fx in (-4.2,4.2):
  for fy in (-6.3,6.3):cyl('Machine foot',chrome,mx+fx,my+fy,Z,.55,1.1)
 box('Espresso | body',chrome,mx,my+.6,Z+8.4,10.6,14.2,14.6,.25)
 box('Espresso | drip tray',chrome,mx,my-6.9,Z+1.75,10,4.4,1.3,.18)
 box('Espresso | drip grate',ink,mx,my-6.9,Z+2.42,9.4,4,.05,.01)
 for r in range(5):box('Grate bar',chrome,mx,my-8.6+r*.85,Z+2.46,9.2,.18,.06,.01)
 for sx in (-1,1):
  line('Cup rail',chrome,[(mx+sx*5,my-6.2,Z+15.7),(mx+sx*5,my-6.2,Z+17),(mx+sx*5,my+7.2,Z+17),(mx+sx*5,my+7.2,Z+15.7)],.13)
 line('Cup rail',chrome,[(mx-5,my-6.2,Z+17),(mx+5,my-6.2,Z+17)],.13)
 g=lat('Espresso | group head',chrome,0,0,0,[(0,1.35),(.6,1.7),(1.2,1.55),(2.2,1.9),(3.2,1.45),(4.2,1.25)])
 g.location=P(mx,my-5.5,Z+10.6);g.rotation_euler.x=pi/2
 cyl('Lever cam',chrome,mx,my-9.8,Z+11.7,.5,.8)
 line('Group lever',chrome,[(mx,my-9.5,Z+12.1),(mx+1.6,my-10.3,Z+13.4)],.2)
 ball('Lever knob',ink,mx+1.75,my-10.35,Z+13.5,.45)
 cyl('Portafilter basket',chrome,mx,my-8,Z+7.6,1.55,1.05)
 line('Portafilter arm',chrome,[(mx,my-8,Z+8.1),(mx,my-11.2,Z+7.8)],.32)
 line('Portafilter handle',ink,[(mx,my-11.2,Z+7.8),(mx,my-14.8,Z+7.25)],.55)
 for sx in (-1,1):line('Spout',chrome,[(mx+sx*.4,my-8,Z+7.6),(mx+sx*.7,my-8,Z+6.6)],.16)
 gauge=cyl('Pressure gauge',chrome,0,0,0,1.15,.5);gauge.location=P(mx-3.1,my-6.5,Z+14.3);gauge.rotation_euler.x=pi/2
 face=cyl('Gauge face',paint('Gauge dial','f2f0ea',.2),0,0,0,.95,.06);face.location=P(mx-3.1,my-7.02,Z+14.3);face.rotation_euler.x=pi/2
 line('Needle',paint('Red needle','c41e14',.3),[(mx-3.1,my-7.1,Z+14.3),(mx-2.5,my-7.1,Z+14.8)],.04)
 for sx in (-1,1):
  k=cyl('Valve knob',ink,0,0,0,.62,.9);k.location=P(mx+sx*3.8,my-6.5,Z+11.4);k.rotation_euler.x=pi/2
  line('Wand',chrome,[(mx+sx*3.8,my-7,Z+10.4),(mx+sx*4.3,my-8.3,Z+9.5),(mx+sx*4.4,my-9.2,Z+4.6)],.17)
 box('Badge',paint('Badge red','b8171d',.35),mx,my-6.55,Z+3.4,2.6,.05,.55,.02)
 for i in range(3):box('Switch',ink,mx-2+i*2,my-6.55,Z+16.4-1.1,.5,.1,.5,.03)
 # Cups and saucers on the warmer, demitasse on drip tray
 cup=paint('Porcelain cup','f4f1ec',.18)
 for i,(xx,yy) in enumerate([(mx-2,my-1),(mx+2.1,my+1.5)]):
  for k in range(3):lat('Saucer',cup,xx,yy,Z+15+k*.32,[(0,1.7),(.12,2.35),(.28,2.5)])
 lat('Cup',cup,mx-2,my-1,Z+15.96,[(0,.9),(.2,1.3),(2,1.6),(2.05,1.5),(.3,1.15)])
 lat('Cup',cup,mx,my-7.3,Z+2.5,[(0,.75),(.15,1.05),(1.9,1.3),(1.94,1.2),(.25,.95)])
 # Grinder: polished body, smoked hopper
 gx,gy=302.6,140.5
 box('Grinder | base',chrome,gx,gy+.5,Z+2.6,5.4,7.6,5.2,.4)
 lat('Grinder | body',chrome,gx,gy+1,Z+5.2,[(0,2.3),(4.4,2.2),(5.6,2.5),(6.6,2.6)])
 smoke=paint('Smoked hopper','2a211c',.1);smoke.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.6
 lat('Grinder | hopper',smoke,gx,gy+1,Z+11.8,[(0,1.5),(1.6,2.6),(4.6,2.9),(4.8,2.9)])
 cyl('Hopper lid',chrome,gx,gy+1,Z+16.6,2.95,.45)
 lat('Beans',paint('Beans','2c170b',.55),gx,gy+1,Z+12,[(0,1.4),(3.3,2.65)])
 box('Grinder | chute',chrome,gx,gy-2.4,Z+6.5,1.4,1.6,1.2,.15)
 box('Dosing tray',ink,gx,gy-3.3,Z+.25,4.2,3.4,.5,.12)
 # Glass dome lamp: ribbed smoked glass shade off a rounded glass post (all glass)
 def smoked(n,ribs):
  m=paint(n,'9a8476' if ribs else 'a8988c',.04);t=m.node_tree;bs=t.nodes['Principled BSDF']
  bs.inputs['Transmission Weight'].default_value=1;bs.inputs['IOR'].default_value=1.5
  if ribs:
   gr=t.nodes.new('ShaderNodeTexGradient');gr.gradient_type='RADIAL';t.links.new(t.nodes.new('ShaderNodeTexCoord').outputs['Object'],gr.inputs[0])
   mu=t.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=2*pi*70;t.links.new(gr.outputs[0],mu.inputs[0])
   si=t.nodes.new('ShaderNodeMath');si.operation='SINE';t.links.new(mu.outputs[0],si.inputs[0])
   bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.0004
   t.links.new(si.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],bs.inputs['Normal'])
  return m
 shade=smoked('Ribbed smoked glass',True);postg=smoked('Smoked glass post',False)
 px,py=291.2,142.6;blk=paint('Satin black','141414',.45)
 cyl('Glass lamp | base ring',paint('Black base','151414',.4),px,py,Z,1.9,.32)
 lat('Glass lamp | post',blk,px,py,Z+.32,[(0,1.05)]+[(10.4+1.05*math.sin(i*pi/2/12),1.05*math.cos(i*pi/2/12)) for i in range(13)])
 sx2,sy2,sz2=px+.75,py-3.4,Z+5.6
 dome=[(0,3.3),(.02,3.35)]+[(3.2+2.1*math.sin(i*pi/2/16),3.35*math.cos(i*pi/2/16)) for i in range(17)]
 o=lat('Glass lamp | ribbed dome',shade,sx2,sy2,sz2,dome);o.visible_shadow=False
 so=o.modifiers.new('Glass wall','SOLIDIFY');so.thickness=.12*.0254
 line('Glass lamp | arm',blk,[(px,py,sz2+5.05),(sx2,sy2,sz2+5.05)],.42)
 ball('Glass lamp | bulb',paint('Warm bulb','ffcf8f',.3,0,14),sx2,sy2,sz2+3,1.1)
 bl=bpy.data.lights.new('Glass lamp | light','POINT');bl.energy=16;bl.color=(1,.66,.38);bl.shadow_soft_size=.02
 obj('Glass lamp | light',bl,(sx2,sy2,sz2+3))
 # Framed painting above the coffee bar: plain white frame, mat, glass
 art=bpy.data.images.load(str(D/'refs/furniture items/art/dog and beer painting.jpg'))
 fx,fw,fz=305.5,147.5,62   # centred on the visible wall, closet corner x 288 to window trim x 323
 aw,ah,mb,mo2=12,15.75,1.25,.9
 ow,oh=aw+2*mb,ah+2*mb
 frm=paint('White frame','f7f6f2',.35);matb=paint('Mat board','f4f1e9',.8)
 for sx in (-1,1):box('Frame stile',frm,fx+sx*(ow/2+mo2/2),fw-.6,fz,mo2,1.2,oh+2*mo2,.05)
 for sz in (-1,1):box('Frame rail',frm,fx,fw-.6,fz+sz*(oh/2+mo2/2),ow,1.2,mo2,.05)
 for sx in (-1,1):box('Mat',matb,fx+sx*(aw/2+mb/2),fw-.5,fz,mb,.06,oh,.01)
 for sz in (-1,1):box('Mat',matb,fx,fw-.5,fz+sz*(ah/2+mb/2),aw,.06,mb,.01)
 box('Mat backing',matb,fx,fw-.3,fz,ow,.05,oh,.01)
 pm=paint('Painting','ffffff',.6);pt=pm.node_tree;im=pt.nodes.new('ShaderNodeTexImage');im.image=art
 tc=pt.nodes.new('ShaderNodeTexCoord');se=pt.nodes.new('ShaderNodeSeparateXYZ');pt.links.new(tc.outputs['Generated'],se.inputs[0])
 inv=pt.nodes.new('ShaderNodeMath');inv.operation='SUBTRACT';inv.inputs[0].default_value=1;pt.links.new(se.outputs[0],inv.inputs[1])
 cb=pt.nodes.new('ShaderNodeCombineXYZ');pt.links.new(inv.outputs[0],cb.inputs[0]);pt.links.new(se.outputs[2],cb.inputs[1])
 pt.links.new(cb.outputs[0],im.inputs[0]);pt.links.new(im.outputs[0],pt.nodes['Principled BSDF'].inputs['Base Color'])
 mesh('Painting',pm,(fx,fw-.4,fz),[P(-aw/2,0,-ah/2),P(aw/2,0,-ah/2),P(aw/2,0,ah/2),P(-aw/2,0,ah/2)],[(0,1,2,3)])
 gl=paint('Frame glass','ffffff',.01);gb=gl.node_tree.nodes['Principled BSDF'];gb.inputs['Transmission Weight'].default_value=1;gb.inputs['IOR'].default_value=1.5
 fg=box('Frame glass',gl,fx,fw-.95,fz,ow,.08,oh,.005);fg.visible_shadow=False
 # Akari 16A style rice paper pendant at the dining hookup (52 x 48 x 28 cm)
 col=bpy.data.collections.new('04 | Akari pendant');sc.collection.children.link(col)
 paper=paint('Washi paper','f4ead6',.92,0,.12);pt=paper.node_tree;pb=pt.nodes['Principled BSDF']
 pb.inputs['Emission Color'].default_value=(1,.72,.42,1)
 tr=pt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(1,.78,.5,1)
 pm=pt.nodes.new('ShaderNodeMixShader');pm.inputs[0].default_value=.5
 pt.links.new(pb.outputs[0],pm.inputs[1]);pt.links.new(tr.outputs[0],pm.inputs[2]);pt.links.new(pm.outputs[0],pt.nodes['Material Output'].inputs[0])
 hx,hy,H,R=301,88,11,10.25;bot=59
 prof=[]
 for i in range(73):
  t=i/72;z=H*t;base=R*math.sqrt(max(0,1-(2*t-1)**2))**.8
  prof.append((bot+z,max(3.0 if t<.5 else 2.3,base+.32*abs(sin(t*pi*15)))))
 lat('Akari | paper shade',paper,hx,hy,0,prof,48/52)
 wire=paint('Black wire','1d1c1b',.5)
 for zz,rr in [(bot+.25,3.0),(bot+H-.2,2.3)]:
  line('Akari | wire ring',wire,[(hx+rr*cos(k*pi/16),hy+rr*sin(k*pi/16)*48/52,zz) for k in range(33)],.06)
 line('Akari | cord',wire,[(hx,hy,92.9),(hx,hy,bot+H-.2)],.09)
 for k in range(4):line('Akari | spreader',wire,[(hx,hy,bot+H-1.2),(hx+2.3*cos(k*pi/2),hy+2.3*sin(k*pi/2),bot+H-.2)],.05)
 cyl('Akari | socket',wire,hx,hy,bot+H-2.6,.7,1.5)
 bl=bpy.data.lights.new('Akari | bulb','POINT');bl.energy=30;bl.color=(1,.7,.42);bl.shadow_soft_size=.06
 obj('Akari | bulb',bl,(hx,hy,bot+H/2-.5))

 # Small wavy-rim ceramic bowl of limes on the bistro table
 col=bpy.data.collections.new('05 | Limes');sc.collection.children.link(col)
 glaze=grain(paint('Studio glaze','dde6d4',.28),140,.12);ceramic=grain(paint('Raw stoneware','d3dcca',.78),220,.22)
 bx,by,bz=313.2,85.5,29.02
 N,RN=120,22;vs=[];fs=[]
 for i in range(RN+1):
  t=.03+.97*i/RN
  for j in range(N):
   th=2*pi*j/N;w=.6*sin(2*th+.6)+.4*sin(3*th+1.9)+.25*sin(5*th)
   r=t*(5.7+.18*w*t**2);vs.append(P(r*cos(th),r*sin(th)*.93,2.05*t**2.2+.14*w*t**6))
   if i:fs.append(((i-1)*N+j,(i-1)*N+(j+1)%N,i*N+(j+1)%N,i*N+j))
 b=mesh('Lime bowl',glaze,(bx,by,bz+.12),vs,fs,True);b.data.materials.append(ceramic)
 so=b.modifiers.new('Shell','SOLIDIFY');so.thickness=.22*.0254;so.offset=-1;so.material_offset=1;so.material_offset_rim=1
 b.modifiers.new('Smooth','SUBSURF').levels=1
 limes=[paint('Lime %d'%k,c,.42) for k,c in enumerate(['4f6431','536833','4c6130','566a36','51652f','4e6234'])]
 def surf(r):return bz+.12+2.05*(min(r,5.6)/5.7)**2.2
 spots=[(0,0,0)]+[(2.3*cos(k*pi/3),2.3*sin(k*pi/3)*.93,0) for k in range(6)]+[(4.25*cos(pi/6+k*2*pi/8),4.25*sin(pi/6+k*2*pi/8)*.93,0) for k in range(8)]  # one layer, all seated in the bowl
 for k,(u,v,layer) in enumerate(spots):
  r=rng(1.02,1.18);rr=math.hypot(u,v/.93)
  z=surf(rr+.9)+r*.95+(1.75 if layer else 0)
  l=ball('Lime',limes[[0,1,2,3,4,0,1,5,2,3,0,4,1,3,2][k%15]],bx+u,by+v,z,r,r*.93,r*1.06);l.rotation_euler=(rng(0,1),rng(0,1),rng(0,3))
 sc.cycles.samples=9 if finish else 3;sc.cycles.max_bounces=6;sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.035
 sc.render.image_settings.file_format='PNG';sc.view_settings.exposure=-2.27
 cams={}
 for title,p,q,lens,shift in [('Desk',(259,211,45),(313,227,30),23,-.018),('Lamp',(300,236,50),(314,204,50),24,0),('Coffee bar',(314,94,57),(304,142,47.5),24,0),('Espresso',(306,105,47),(307,140,40),33,0),('Office',(248,229,46),(307,226,40),17,-.05),('Setup',(284,238,49),(318,230,35),24,0),('Bistro',(219,80,43),(308,88,47),31,-.12),('Detail',(268,60,54),(310,87,33),36,0),('Nook',(207,60,50),(303,87,50),21,-.074)]:
  c=bpy.data.objects.new(title,sc.camera.data.copy());col.objects.link(c);cams[title]=c;c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.shift_y=shift
 for title,c in cams.items():
  if "dining" in sys.argv and not title in ("Bistro","Detail","Nook","Coffee bar"):continue
  if "coffee" in sys.argv and not title in ("Coffee bar","Espresso"):continue
  if "limes" in sys.argv and title!="Detail":continue
  sc.camera=c;sc.render.resolution_x,sc.render.resolution_y=(1100,880) if finish else (500,400)
  sc.render.filepath=str((root if finish else Path('/tmp'))/(title+'.png'))
  if finish and title=='Desk':
   bpy.context.preferences.filepaths.save_version=0
   bpy.ops.wm.save_as_mainfile(filepath=str(root/'Bistro.blend'))
  bpy.ops.render.render(write_still=True)
 if finish:bpy.ops.wm.save_as_mainfile(filepath=str(root/'Bistro.blend'))
style(0)
