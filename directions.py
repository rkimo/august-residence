import bpy,sys,bmesh,random,math
from math import sin,cos,pi
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
root=D/'Layout studies'/'Three directions';root.mkdir(exist_ok=True)
finish='finish' in sys.argv
def style(idx):
 hybrid=idx==3
 k=0 if hybrid else idx
 bpy.ops.wm.open_mainfile(filepath=str(D/'Layout studies/Jonathan/Height study/Layout L - 9ft.blend'))
 sc=bpy.context.scene;sc.render.use_persistent_data=True
 random.seed(27);rng=random.uniform
 col=bpy.data.collections.new('Interior | '+['Copenhagen','Kyoto','Manhattan'][idx]);sc.collection.children.link(col)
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
  N=48;end=(len(prof)-1)*N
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
 # Book jackets, glassware, candles and foliage
 covers=[ink,bone,accent,paint('Sienna','ab5230'),paint('Slate','59605f')]
 def books(x,y,z,num,flat=False):
  if flat:
   for i in range(num):
    o=box('Monograph',covers[(i+1)%5],x,y,z+.52+i*1.04,8-i*.3,10-i*.4,1,.08);o.rotation_euler.z=i*.065
    box('Page block',bone,x+3.97-i*.15,y,z+.52+i*1.04,.08,9.77-i*.4,.77)
  else:
   for i in range(num):
    h=rng(7.5,10);yy=y+i*1.31
    box('Book',covers[i%5],x,yy,z+h/2,6.5,1.24,h)
    for zz in (z+h-1,z+h-1.4,z+.8):box('Foil',bone if i%5!=1 else ink,x-3.26,yy,zz,.025,.73,.095,.005)
 def candle(x,y,z):
  cyl('Candle',bone,x,y,z,1.35,2.9);ball('Flame',led,x,y,z+3.24,.14,.4)
 def plant(x,y,z,size):
  r=size*.136
  lat('Pot',stone,x,y,z,[(0,.76*r),(.2*r,r),(1.51*r,.95*r),(1.6*r,.91*r),(1.61*r,.81*r)],1)
  cyl('Soil',ink,x,y,z+1.6*r,.8*r,.05)
  for i in range(12):
   ang=i*2.399;h=size*(.31+.036*i);reach=size*(.25-.011*i)
   def pt(t):return (x+reach*cos(ang)*t*t,y+reach*sin(ang)*t*t,z+r+h*t)
   line('Stem',green[1],[pt(j/8) for j in range(9)],.0029*size)
   X,Y,Z=pt(1)
   pts=[];faces=[]
   for j in range(13):
    t=j/12;wid=(sin(t*pi)**.72)*.072*size
    for u in [-1,0,1]:
     pts.append(P(X+size*.215*t*cos(ang)-u*wid*sin(ang),Y+size*.215*t*sin(ang)+u*wid*cos(ang),Z+size*(.18*t-.23*t*t+.006*i*t)-abs(u)*wid*.43))
    if j:
     for b in range(2):
      a0=j*3+b;faces.append((a0-3,a0-2,a0+1,a0))
   mesh('Leaf',green[i%4],(0,0,0),pts,faces,True)
 def bottle(x,y,z):
  lat('Whisky',honey,x,y,z,[(0,1.78),(.24,1.94),(6,1.94),(7.4,.69),(10.1,.65)])
  cyl('Label',bone,x,y,z+1.55,1.96,3);cyl('Cap',ink,x,y,z+9.48,.77,1.1)
 def pillow(y,z,m):
  def vertex(u,v,s):
   p=(max(0,1-u*u)*max(0,1-v*v))**.52
   return P(2.1*v+s*(.18+3.6*p),u*(7.6+.65*v*v),v*(7.5+.9*u*u))
  verts=[vertex(i/10,j/10,s) for s in (-1,1) for i in range(-10,11) for j in range(-10,11)]
  faces=[(a,a+1,a+22,a+21) for start in (0,441) for i in range(20) for j in range(20) for a in [start+i*21+j]]
  ids=list(range(21))+list(range(41,441,21))+list(range(439,419,-1))+list(range(399,0,-21))
  for i,a in enumerate(ids):
   b=ids[i-1];faces.append((a,b,b+441,a+441))
  mesh('Cushion',m,(180.6,y,z),verts,faces,True)
 oak=grain(paint('Timber',pick('c99f72','704328','583123'),.39),6,.38,(11,9,.45))
 brass=paint('Brass','ca9953',.28,.83)
 rust=paint('Vermilion','be3820',.29)
 blue=paint('Ultramarine','1c418e')
 moss=paint('Moss','45553c')
 charcoal=paint('Carbon','151619',.32)
 butter=paint('Butter','efc962')
 sky=paint('Blue grey','889fae')
 ivory=paint('Washi','f1e6cf')
 port=paint('Cordovan','61212c',.28)
 opal=paint('Rice paper','ffddac',.6,0,pick(2.1,2.8,4))
 shade=pick(blue,ink,brass)
 covers=[ink,bone,shade,oak,ivory]
 def textile(c):
  t=grain(paint('Textile',c,.86),240,.28)
  t.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.28
  return t
 for o in sc.objects:
  if o.name.startswith(('Oak cupboard','Bar carcass','Canister lid')):remat(o,oak)
  if o.name.startswith('Pull'):remat(o,pick(satin,ink,brass))
 for m in bpy.data.materials:
  if m.name.startswith('SKEJBY |'):
   for n in m.node_tree.nodes:
    if n.type=='VALTORGB':
     for e in n.color_ramp.elements:e.color=(*[v*c for v,c in zip(e.color,pick((1,1.07,1.16),(.77,.68,.57),(.38,.104,.123)))],1)
 def bowl(x,y,z,m,r):
  lat('Wheel thrown bowl',m,x,y,z,[(0,.36*r),(.08*r,.38*r),(.2*r,.7*r),(.46*r,r),(.47*r,.94*r),(.23*r,.65*r),(.12*r,.28*r)])
 def vase(x,y,z,r,h,m):
  lat('Vessel',m,x,y,z,[(0,r*.62),(.08*h,r*.81),(.31*h,r),(.62*h,.94*r),(.87*h,.35*r),(h,.32*r),(h,.26*r),(.87*h,.28*r)])
 def branch(x,y,z,length):
  for j in range(5):
   a=j*2.4
   def twig(t):return (x+length*t*(.55*cos(a)+.09*sin(5*t)),y+length*t*(.54*sin(a)+.07*cos(6*t)),z+length*(.32+.13*j)*t)
   line('Branch',oak,[twig(t/15) for t in range(16)],.072)
   for i in range(3,11):
    t=i/10;u,v,w=twig(t);b=a+(-1)**i*1.32
    E=(u+length*.14*cos(b),v+length*.14*sin(b),w+length*.08)
    line('Petiole',oak,[(u,v,w),E],.035)
    for l in (-1,0,1):
     rot=b+l*.74
     lf=ball('Leaf',green[(l+i)%4],E[0]+.061*length*cos(rot),E[1]+.061*length*sin(rot),E[2]+.36,.071*length,.085,.026*length)
     lf.rotation_euler=(rng(-.6,.6),rng(-.54,.54),-rot)
 def lantern(x,y,z,r,h):
  ball('Washi lantern',opal,x,y,z,r,h)
  rib=paint('Fine bamboo','ceab79',.76,0,1.45)
  for i in range(-18,19):
   a=i/19;rr=r*math.sqrt(1-a*a)+.02
   line('Hoop',rib,[(x+rr*cos(j*pi/32),y+rr*sin(j*pi/32),z+h*a) for j in range(65)],.05)
  for s in (-1,1):cyl('Cap',ink,x,y,z+s*h*.98,1.28,.35)
 def shade_lamp(x,y,z,m):
  cyl('Lamp foot',m,x,y,z,3.1,.44)
  lat('Lamp stem',m,x,y,z,[(.4,2.6),(1,1.18),(2,.61),(8,.51)])
  lat('Dome',m,x,y,z+7,[(0,5.48),(.72,5.45),(2,5.08),(3.46,4.31),(4.62,3),(5.4,1.16),(5.49,.1)])
  cyl('Diffuser',opal,x,y,z+6.84,5.22,.16)
  light((x,y,z+6.65),(x+2,y,z),2.8,5,5)
 # The solid column face spans 44.64 inches, x=313.08. Leave baseboard clearance.
 Y=22.5
 if k==0:
  for y in [7,38]:
   for x in [299,310]:cyl('Birch foot',oak,x,y,0,.82,7)
  box('Sideboard',oak,304.5,Y,19,15.7,36,25,.22)
  for i in range(56):box('Tambour',oak,296.34,5+i*35/55,19,.61,.57,23.8,.24)
  for y in [21,24]:line('Finger pull',oak,[(295.75,y,15),(295.75,y,23)],.34)
  box('Sideboard top',oak,304.3,Y,32,16.35,36.4,1,.21)
  shade_lamp(304,13,32.5,rust)
  vase(305,32,32.5,3.1,9.5,bone);branch(305,32,41,17)
  cyl('Wall mirror',silver,312.3,Y,62,15.5,.6).rotation_euler.y=-pi/2
  line('Mirror rim',oak,[(311.65,Y+15.65*cos(t*pi/45),62+15.65*sin(t*pi/45)) for t in range(91)],.52)
 elif k==1:
  for y in [9,36]:box('Bench leg',oak,304.3,y,8,14,2.2,16,.11)
  box('Display bench',oak,304,Y,16.5,16,36,1.65,.14)
  box('Book ledge',oak,304,Y,5.5,13,27,.88)
  books(304,23,6,3,True)
  vase(304,20,17.34,5.3,14,ink);branch(304,20,30,32)
  bowl(303,33,17.34,stone,4)
  light((301,24,79),(311,23,33),11,10,10)
 else:
  box('Cocktail cabinet',oak,304,Y,18,17,36,35,.14)
  box('Recessed foot',ink,304,Y,2,16,34,4)
  for y in [13.6,31.4]:
   box('Panel',oak,295.1,y,19.5,.81,17.6,31,.1)
   for i in range(17):box('Reeding',oak,294.57,y-8+i,19.5,.46,.77,30,.18)
  for y in [21,24]:line('Grip',brass,[(293.9,y,18),(293.9,y,27)],.15)
  box('Stone top',stone,303.3,Y,36,18.4,36.2,1.1,.13)
  box('Bronze mirror',paint('Smoke mirror','8c674b',.2,.92),312.3,Y,60,.4,36,47)
  for y in [5,40]:box('Bar surround',oak,306,y,60,12,1,47)
  for z in (53,68,83):
   box('Bar shelf',oak,306,Y,z,12,36,1)
   box('Brass edge',brass,299.96,Y,z,.16,36,.46)
   box('Strip',led,301,Y,z-.53,.34,33,.08)
   light((302,Y,z-.76),(309,Y,z-11),5,23,2)
  for y in [11,17,23]:bottle(306,y,36.56)
  for y in [29,34]:
   cyl('Crystal',glass,302,y,36.56,1.66,3.6)
   cyl('Spirit',honey,302,y,36.69,1.45,1.05)
  for i in range(5):
   y=10+i*6.2
   lat('Stemware',glass,305,y,53.5,[(0,1.65),(.22,1.65),(.32,.095),(3.9,.095),(5.5,1.94),(7.3,1.7),(7.3,1.59),(5.52,1.84),(4,.12)])
  books(305,21,68.51,3,True)
  ball('Orb',brass,305,32,71.65,3.14)
 # Three different dining ensembles
 from mathutils import Matrix
 tx,tv=301,88
 for x,y,deg in [(312.5,69.8,148),(289.5,106.2,-32)]:
  prior=set(col.objects)
  for i in (-1,1):
   for j in (-1,1):
    line('Leg',brass if k==2 else oak,[(i*7.9,j*7.8,.1),(i*6.38,j*6.1,17)],.64 if k!=2 else .38)
  cyl('Dining seat',pick(oak,oak,port),0,0,16.6,8.56,1.57)
  if k==0:
   for i in range(-3,4):
    line('Spindle',oak,[(i*2.3,math.sqrt(8.2**2-(i*2.3)**2),17.1),(i*2.65,9-i*i*.32,31)],.32)
   line('Bow back',oak,[(i*.44,9-i*i*.009,31.23) for i in range(-21,22)],.92)
  elif k==1:
   for i in [-1,1]:line('Upright',oak,[(i*6.8,4.85,17),(i*7.5,6.5,29)],.76)
   box('Curved rail',oak,0,7.6,28,18,2.6,3.3,1.17)
   cyl('Cane',stone,0,0,18,7.7,.43)
  else:
   for i in range(11):
    t=(i-5)*.229
    ob=box('Channel back',port,8.46*sin(t),8.46*cos(t),24.35,2.18,2.1,15.7,.88);ob.rotation_euler.z=t
   cyl('Velvet cushion',port,0,0,17.9,8.55,1.82)
  trans=Matrix.Translation(P(x,y,0))@Matrix.Rotation(math.radians(deg),4,'Z')
  bpy.context.view_layer.update()
  for ob in set(col.objects)-prior:ob.matrix_world=trans@ob.matrix_world
 cyl('Dining surface',pick(bone,oak,ink),tx,tv,28.37,13.8,1.3)
 if k==1:
  for a in range(3):
   t=a*2*pi/3;line('Table leg',oak,[(tx+10*cos(t),tv+10*sin(t),0),(tx+6*cos(t),tv+6*sin(t),29)],1.1)
 else:
  lat('Pedestal',blue if not k else brass,tx,tv,0,[(0,9.4),(.6,9.4),(1,9),(2,5),(4,2.2),(7,1.45),(25,1.45),(28.4,5)])
 line('Cord',ink,[(298,96,93),(298,96,69)],.096)
 if k==0:
  for r,z in [(5,61),(8,63),(11.4,65),(5.5,68)]:
   lat('Enamel shade',bone,298,96,z,[(0,r),(.21,r),(2,.61*r),(3,.21*r)])
   cyl('Shade glow',opal,298,96,z-.07,r*.8,.14)
  vase(299,90,29.67,2.34,7.7,blue)
  for i in range(5):
   pt=(298+rng(-3,3),90+rng(-3,3),rng(40,44))
   line('Tulip',green[1],[(299,90,36),pt],.07);ball('Flower',butter,*pt,.76,1.28)
 elif k==1:
  lantern(298,96,69,11,8.5)
  bowl(301,88,29.67,ink,5)
  for i in range(3):ball('Persimmon',rust,299.6+i*1.5,87+(i%2)*2.5,31.63,1.52,1.26)
 else:
  for i in (-1,0,1):
   x=298+i*5;y=96+i*7;z=66+i*4.5
   if i:line('Brass branch',brass,[(298,96,78),(x,y,78),(x,y,z)],.19)
   ball('Opal',opal,x,y,z,4.35)
  for i in range(2):candle(300+i*3.5,88,29.68)
 # Coffee station
 cyl('Grinder',ink,311,141,48.53,2.95,2.87);cyl('Hopper lid',silver,311,141,51.4,3.03,.24)
 line('Portafilter',ink,[(310.75,135,43.65),(305,130,43.65)],.45)
 line('Steam wand',silver,[(314.5,134,44.3),(315,133,41.7),(315.4,134.5,39)],.15)
 for z in ([57] if k!=2 else [56,67]):
  box('Coffee shelf',pick(blue,oak,brass),304,142,z,28,9,.85)
  light((304,139,z-.6),(304,145,z-10),2.65,22,1)
  for i in range(4):
   x=295+i*5.15
   cyl('Cup',pick(bone,ink,glass),x,141,z+.44,1.58,2.8)
   cyl('Rim',ink,x,141,z+3.25,1.39,.02)
 if k==0:plant(294,142,36,16)
 rug=textile(pick('e7dfcb','b99d73','503232'))
 box('Carpet',rug,216,56,.19,82,77,.34,.15)
 if k==0:
  for i in range(13):
   for off,w in [(0,.67),(1,.18)]:box('Pinstripe',sky,216,19+6*i+off,.369,81.9,w,.016)
  for x,y,r,z,m in [(224,62,12.3,15,oak),(231,78,9,12,blue)]:
   cyl('Soft edge',m,x,y,z-1,r,1)
   for a in (0,2.094,4.189):line('Leg',m,[(x+r*.83*cos(a),y+r*.83*sin(a),.35),(x+r*.61*cos(a),y+r*.61*sin(a),z-.8)],.92)
  books(224,61,15,2,True);bowl(231,78,12,butter,4)
  pillow(66,23.5,textile('49618d'));pillow(29,23.5,textile('eab84f'))
 elif k==1:
  for x in (176,216,256):box('Woven edge',ink,x,56,.37,1.55,77,.03)
  for y in (59,78):box('Slab leg',oak,225,y,5.3,14,2.2,10, .22)
  cyl('Ebonised tea table',ink,225,68,10.2,11.7,1.6,1.76)
  cyl('Tray',oak,224,69,11.8,7,.62)
  for y in (66,72):bowl(224,y,12.42,bone,2.18)
  pillow(62,23.5,textile('484933'))
  lantern(262,20,18,7,13)
  for x in (259,265):line('Wire',ink,[(x,20,0),(262,20,9)],.13)
  light((259,20,13),(253,25,2),5,6,8)
 else:
  for i in range(4):
   for side in (-1,1):
    box('Silk',oak,216+side*(40-2*i),56,.37,.57,75-4*i,.02)
    box('Silk',oak,216,56+side*(37-2*i),.375,80-4*i,.55,.02)
  box('Base',brass,226,69,2,17,30,3.5)
  box('Travertine',stone,226,69,8.5,21.5,35,10,.68)
  books(224,62,13.5,2,True);candle(225,77,13.5);candle(229,79,13.5)
  pillow(66,23.5,textile('231d1d'))
 def shape(m,x,pts):
  mesh('Print',m,(x,0,0),[P(0,y,z) for y,z in pts],[tuple(range(len(pts)))])
 def disc(m,x,y,z,r,h):
  shape(m,x,[(y+r*cos(t*pi/40),z+h*sin(t*pi/40)) for t in range(80)])
 w,h=pick((47,37),(59,27),(61,39))
 box('Fine frame',pick(oak,ink,brass),166.85,46,59,1.38,w+1,h+1)
 box('Ground',pick(ivory,ivory,charcoal),167.57,46,59,.08,w,h)
 if k==0:
  disc(butter,167.7,36,68,7,7)
  disc(blue,167.75,50,57,13,13)
  disc(ivory,167.79,50,57,7,7)
  shape(rust,167.84,[(28,45),(57,49),(60,60),(33,52)])
  disc(ink,167.9,60,69,3.6,3.6)
 elif k==1:
  disc(accent,167.7,36,64,4,4)
  for i,c in enumerate(['c2b7a1','918f80','606860','303735']):
   pts=[(16.5+j,59-i*3.15+sin(j*.14+i*2)*3+sin(j*.29+i)+rng(-.44,.44)) for j in range(60)]
   shape(paint('Ink wash',c),167.75+i*.035,[(16.5,45.5)]+pts+[(75.5,45.5)])
 else:
  disc(port,167.7,50,59,21,19)
  for i in range(13):
   y=21+3*i;shape(stone if i<6 else rust,167.76,[(y,42),(y+1.8,42),(y+14,76),(y+13.6,76)])
  line('Gallery arm',brass,[(167,46,82),(175,46,82)],.37)
  line('Picture light',brass,[(175,33,82),(175,59,82)],.83)
  light((175,46,81),(167,46,58),9,26,4)
 if k==2:
  for o in sc.objects:
   if o.type=='LIGHT' and o.name.startswith(('Balcony daylight','Dining daylight','Bounce','Ceiling bounce','Plaster bounce','Floor bounce','Hall bounce','Soft reflected','Nook window')):
    o.data.energy*=.062;o.data.color=(.46,.6,1)
  for m in bpy.data.materials:
   if m.name.startswith('Day view'):
    for nd in m.node_tree.nodes:
     if nd.type=='EMISSION':
      nd.inputs[1].default_value=.26
      mult=m.node_tree.nodes.new('ShaderNodeMixRGB');mult.blend_type='MULTIPLY';mult.inputs[0].default_value=1;mult.inputs[2].default_value=(.31,.52,.97,1)
      m.node_tree.links.new(nd.inputs[0].links[0].from_socket,mult.inputs[1]);m.node_tree.links.new(mult.outputs[0],nd.inputs[0])
  sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.06
  light((222,85,92),(210,60,13),24,48,42,(1,.62,.4))
  light((266,52,49),(295,21,24),12,28,26,(1,.69,.47))
  light((243,38,60),(203,36,15),11,21,19,(1,.72,.53))
  light((225,77,18),(225,77,13),.23,2,2)
  light((280,86,56),(295,94,21),9,12,13)
  light((298,96,59),(298,96,30),19,10,10)
 if k==1:
  for n in ('Balcony daylight','Dining daylight'):bpy.data.lights[n].color=(1,.84,.66)
  sun=bpy.data.lights.new('Afternoon','SUN');sun.energy=3;sun.angle=.07;sun.color=(1,.74,.46)
  ob=bpy.data.objects.new('Afternoon',sun);col.objects.link(ob);ob.rotation_euler=P(-.42,1,-.65).to_track_quat('-Z','Y').to_euler()
 sc.cycles.samples=8 if finish else 3;sc.cycles.max_bounces=6;sc.cycles.adaptive_threshold=.04 if finish else .075
 sc.render.resolution_x,sc.render.resolution_y=(1050,700) if finish else (540,360)
 sc.render.image_settings.file_format='PNG';sc.cycles.use_denoising=True
 bpy.context.preferences.filepaths.save_version=0
 cameras={}
 for title,p,q,lens,shift in [
 ('Lounge',(274,120,48),(212,44,48),19.6,-.135),
 ('Dining',(204,62,51),(305,86,51),19,-.025),
 ('Wide',(208,163,54),(248,47,54),16.4,-.105),
 ('Coffee',(258,82,55),(303,138,55),31,-.04),
 ('Library',(209,37,45),(305,22,45),22,0),
 ('Kitchen',(282,33,54),(205,133,54),18.3,-.074)]:
  c=bpy.data.objects.new(title,sc.camera.data.copy());col.objects.link(c);cameras[title]=c;c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.shift_y=shift
 for title,c in cameras.items():
  if "pick" in sys.argv and title not in sys.argv:continue
  sc.camera=c
  sc.view_settings.exposure=pick(-2.38,-2.28,-.76)-(.36 if title=='Kitchen' else 0)
  sc.render.filepath=str((root if finish else Path('/tmp'))/f'Direction {idx+1} {title}.png')
  if finish and title=='Lounge':bpy.ops.wm.save_as_mainfile(filepath=str(root/f'Direction {idx+1}.blend'))
  bpy.ops.render.render(write_still=True)
for idx in range(3):
 if 'only' not in sys.argv or str(idx+1) in sys.argv[sys.argv.index('only')+1:]:style(idx)
