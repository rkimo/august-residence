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
 x,y=299,88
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
 wood=grain(paint('Acorn','99592f',.34),6,.42,(10,10,.5))
 veneer=grain(paint('Acorn veneer','a86a3e',.34),6,.39,(.52,8,10))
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
  a=-.26+(pi if sign==-1 else 0)
  mat=Matrix.Translation(P(x+21*sin(a),y+21*cos(a),0))@Matrix.Rotation(a,4,'Z')
  for o in set(col.objects)-existing:o.matrix_world=mat@o.matrix_world
 sc.cycles.samples=14 if finish else 3;sc.cycles.max_bounces=6;sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.035
 sc.render.image_settings.file_format='PNG';sc.view_settings.exposure=-2.27
 cams={}
 for title,p,q,lens,shift in [('Bistro',(219,80,41),(299,88,41),35,-.249),('Detail',(262,61,54),(299,88,27),44,0),('Nook',(207,60,50),(303,87,50),21,-.074)]:
  c=bpy.data.objects.new(title,sc.camera.data.copy());col.objects.link(c);cams[title]=c;c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.shift_y=shift
 for title,c in cams.items():
  sc.camera=c;sc.render.resolution_x,sc.render.resolution_y=(1200,960) if finish else (500,400)
  sc.render.filepath=str((root if finish else Path('/tmp'))/(title+'.png'))
  if finish and title=='Bistro':
   bpy.context.preferences.filepaths.save_version=0
   bpy.ops.wm.save_as_mainfile(filepath=str(root/'Bistro.blend'))
  bpy.ops.render.render(write_still=True)
style(0)
