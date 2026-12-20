import bpy,sys,bmesh,random,math
from math import sin,cos,pi
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
root=D/'Layout studies'/'Styles';root.mkdir(exist_ok=True)
finish='finish' in sys.argv
def style(idx):
 hybrid=idx==3
 k=0 if hybrid else idx
 bpy.ops.wm.open_mainfile(filepath=str(D/'Layout studies/Jonathan/Height study/Layout L - 9ft.blend'))
 sc=bpy.context.scene;sc.render.use_persistent_data=True
 random.seed(22);rng=random.uniform
 col=bpy.data.collections.new('Interior | '+['Alloy','Grove','After hours','Tide'][idx]);sc.collection.children.link(col)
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
  if n.startswith(('Bistro top','Bistro foot','Pedestal')):remat(o,(pick(stone,bpy.data.materials['Olive'],accent) if n.startswith('Bistro top') else pick(silver,bpy.data.materials['Olive'],ink)))
  if n.startswith(('Bent back','Chair seat','Splayed leg','Back support')):remat(o,metal if n.startswith(('Splayed','Back support')) else walnut)
  if n.startswith(('Oak cupboard door','Bar carcass')):remat(o,walnut if hybrid else pick(satin,walnut,walnut))
  if n.startswith(('Brew head','Drip tray','Coffee maker')):remat(o,satin)
  if n.startswith('Pendant shade'):remat(o,silver if k==0 else ink)
  if n.startswith(('Warm diffuser','Opal centre')):remat(o,warm)
  if k and n.startswith(('Pendant shade','Warm diffuser','Opal centre','Socket')):bpy.data.objects.remove(o,do_unlink=True)
 if k:
  ball('Lantern',warm,298.08,96,67,9.6 if k==1 else 6.5,7.6 if k==1 else 6.5)
  if k==1:
   thread=paint('Paper hoops','dca774',.6,0,2)
   for i in range(-12,13):
    rr=9.64*math.sqrt(1-(i/13)**2)
    line('Paper rib',thread,[(298.08+rr*cos(j*pi/32),96+rr*sin(j*pi/32),67+i*7.6/13) for j in range(65)],.052)
  else:cyl('Disc shade',satin,298.08,96,68,11,.4)
 # Lighting pools
 light((298,132,52),(310,138,39),pick(1,1,3),9,4)
 if k==2:
  light((257,17,45),(255,18,14),12,8,8)
  light((231,74,38),(207,47,12),6,18,12)
  light((299,33,69),(309,22,43),4,14,6)
  light((297,105,53),(303,94,26),4,12,12)
  light((223,133,81),(204,160,42),6,28,8)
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
 # Corner shelving with narrow tracks and integrated light
 wood=pick(satin,walnut,walnut)
 box('Record console',wood,306.8,24,16,11.3,26,25,.22)
 for yy in (17.52,30.48):box('Sliding panel',pick(satin,walnut,ink),301,yy,16,.48,12.8,24.5,.08)
 box('Console plinth',ink,307,24,1.8,9,23,3.6)
 box('Top',stone,306.5,24,29,12,26.4,1,.16)
 if k==2:box('Walnut liner',walnut,312.65,24,53,.7,27,49)
 for yy in (14,34):box('Wall rail',metal,312,yy,53,.65,.65,44,.1)
 for zz in (44,58,72):
  box('Library shelf',wood,307.7,24,zz,9.2,26,.68,.08)
  box('Recessed LED',led,304.5,24,zz-.36,.26,23,.08,.01)
  light((305,24,zz-.62),(311,24,zz-8),pick(.85,1.5,5),18,1)
 books(307.65,14,44.34,8);books(307.65,27,58.34,5)
 ball('Pebble',accent,307.6,32,46.55,3,2.22)
 if k==2:books(307,17,58.34,3,True)
 else:ball('Steel study',silver,307,17,62.1,3.8)
 def bottle(x,y,z):
  lat('Whisky',honey,x,y,z,[(0,1.78),(.24,1.94),(6,1.94),(7.4,.69),(10.1,.65)])
  cyl('Label',bone,x,y,z+1.55,1.96,3);cyl('Cap',ink,x,y,z+9.48,.77,1.1)
 if hybrid or k==1:plant(306,24,29.5,10)
 else:
  bottle(307,17,29.5)
  for yy in (25,30):cyl('Lowball',glass,305,yy,29.5,1.47,3.55)
 # Coffee shelf, accessories and espresso machine hardware
 for zz in (56,68):
  box('Bar shelf',pick(satin,walnut,satin),304,142.1,zz,28,9,.69,.09)
  box('Task glow',led,304,138.4,zz-.38,26,.26,.08,.02)
  light((304,139,zz-.63),(304,145,zz-9),1.65,22,1)
 for i in range(5):
  xx=294+i*4.85
  cyl('Foot',glass,xx,141,68.35,1.33,.13)
  cyl('Stem',glass,xx,141,68.45,.086,2.75)
  lat('Coupe',glass,xx,141,71.2,[(0,.18),(1,1.42),(2.5,1.63),(3.3,1.48),(3.3,1.39),(2.5,1.79),(1.2,1.29),(.28,.1)])
  cyl('Stacked cups',bone if i<3 else ink,xx,141,56.36,1.56,2.7)
  cyl('Cup interior',ink,xx,141,59.07,1.32,.03)
 cyl('Hopper',ink,311,141,48.53,2.9,2.87);cyl('Hopper lid',silver,311,141,51.4,3.03,.24)
 line('Portafilter',ink,[(310.75,135,43.65),(305,130,43.65)],.45)
 line('Steam wand',silver,[(314.5,134,44.3),(315,133,41.7),(315.4,134.5,39)],.15)
 if k==2:plant(293,142,36,16)
 # Rug and low tables
 rug=grain(paint('Wool and viscose','887d60' if hybrid else pick('a7a29b','a58660','693438'),.54),105,.16,(1,2,.3))
 rug.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.38
 box('Rug',rug,216,56,.17,82,77,.32,.14)
 before=set(col.objects)
 if hybrid:
  for xx in (220,231):
   line('Bent steel sled',silver,[(xx,y,z) for y,z in [(55,13),(52,12),(51,10),(51,2),(52,1),(81,1),(82,2),(82,10),(81,12),(78,13)]],.56)
  box('Walnut low table',walnut,225,66,13.54,18,35,1.48,.67)
 elif k==0:
  for yy in (56,77):
   ball('Chrome base',silver,224,yy,6.5,6.5)
  cyl('Oval table',satin,224,66.5,12.9,10,.9,1.87)
 elif k==1:
  for yy in (52,80):box('Trestle',walnut,224,yy,6.5,17,1.65,13,.16)
  for i in range(11):box('Solid slat',walnut,216+i*1.6,66,13.7,1.34,36,1.4,.14)
 else:
  cyl('Drum',stone,226,65,.34,13.8,12.66)
  cyl('Pedestal',ink,218,82,.34,4.65,15.7)
  cyl('Satellite',silver,218,82,16,7,.45)
 books(224,62,pick(13.8,14.4,13),2,True)
 candle(225,72,pick(13.8,14.4,13))
 
 if k==2:
  cyl('Tumbler',glass,218,82,16.45,1.59,3.44)
  cyl('Whisky',honey,218,82,16.61,1.32,1)
 for item in set(col.objects)-before:item.location+=P(2.6,3 if k!=2 else 1,0)
 # Artwork on the bedroom partition. Layered painted paper reliefs.
 def printwork(y,z,w,h,j):
  frame=pick(silver,walnut,ink)
  box('Frame',frame,167.02,y,z,1.24,w,h,.08)
  box('Mat',bone,167.7,y,z,.18,w-.85,h-.85,.015)
  def shape(points,depth,m):
   mesh('Cut paper',m,(167.85+depth*.045,y,z),[P(0,u*w,v*h) for u,v in points],[tuple(range(len(points)))])
  if hybrid:
   sea=paint('Charcoal ink','272723')
   shale=paint('Lithograph','666356')
   sand=paint('Sand','c88b5d')
   shape([(-.451,-.43),(.451,-.43),(.451,.43),(-.451,.43)],0,sea)
   # Horizontal breaks in the surf curl around a headland.
   for t in range(115):
    z0=.42-t*.0072
    u=.04+.12*sin(7*z0)+rng(-.055,.055)
    width=rng(.023,.18)
    shape([(u-width,z0),(u,z0+.006),(u+width,z0-rng(.0,.02)),(u+.02,z0-.007)],1+t*.004,bone if t%4 else shale)
   shape([(-.45,.43),(-.08,.43),(-.18,.32),(-.1,.18),(-.25,.06),(-.21,-.08),(-.45,-.2)],2,shale)
   shape([(-.45,-.43),(-.45,-.05),(.21,-.43)],3,sand)
  elif k==0:
   for l in range(5):
    yy=-.26+.13*l
    shape([(yy+.15*sin(t*pi*2-.3)+u,t) for u,sg in [(-.052,1),(.052,-1)] for t in [sg*(i/100-.5)*.83 for i in range(101)]],l,accent if l!=4 else ink)
  elif k==1:
   shape([(.12+.135*cos(i*pi/48),.15+.18*sin(i*pi/48)) for i in range(96)],0,accent)
   for l in range(4):
    shape([(-.44,-.42),(.44,-.42)]+[(.44-.88*i/90,.10-.113*l+.063*sin(i/17+l*1.6)+.025*cos(i/8+l)+rng(-.008,.008)) for i in range(91)],l+1,[stone,walnut,green[1],ink][l])
  else:
   shape([(-.435,-.448),(.435,-.448),(.435,.448),(-.435,.448)],0,ink if j else accent)
   for l in range(17):
    shape([((.085+l*.017+u)*cos(t),(.085+l*.017+u)*.69*sin(t)) for u,sg in [(0,1),(.006,-1)] for t in [(pi*(.02+1.96*i/70) if sg>0 else pi*(1.98-1.96*i/70))+j*pi for i in range(71)]],l+1,bone)
 if k==2:
  for j in (0,1):printwork(34+25*j,58,23.5,37,j)
 else:printwork(46,58,54,39,0)
 light((191,46,88),(167,46,55),pick(8,10,13),32,8,(1,.77,.54))
 # Cushions with pinched corners and a fine welt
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
 pillow(29,23.45,grain(paint('Throw','b58346' if hybrid else pick('454846','6d7045','693029')),220,.17))
 if k or hybrid:pillow(60,23.45,grain(paint('Flax throw','cfb994'),245,.18))
 if hybrid:
  # Small lacquered mushroom lamp on the bar corner.
  cyl('Lamp base',silver,298,137,36,2.5,.34)
  cyl('Lamp stem',silver,298,137,36.3,.28,6.5)
  lat('Vermilion dome',accent,298,137,42.6,[(0,4.12),(.8,4.1),(1.9,3.75),(3,2.88),(3.7,1.75),(4,.48)])
  cyl('Lamp lens',led,298,137,42.53,4,.085)
  light((298,137,42.42),(298,139,36),2,5,5)
  for ob in list(sc.objects):
   if ob.name.startswith('Canister') and ob.users_collection[0].name=='Layout L | Coffee bar':bpy.data.objects.remove(ob,do_unlink=True)
   elif ob.name.startswith('Cup') and ob.users_collection[0].name=='Layout L | Coffee bar' and ob.name.endswith('.001'):bpy.data.objects.remove(ob,do_unlink=True)
   elif ob.name.startswith('Handle') and ob.users_collection[0].name=='Layout L | Coffee bar' and ob.name.endswith('.001'):bpy.data.objects.remove(ob,do_unlink=True)
   elif ob.name.startswith('Seat pad'):remat(ob,accent)
   elif ob.name.startswith('Bistro top'):remat(ob,stone)
  for m in bpy.data.materials:
   if m.name.startswith('SKEJBY |'):
    for n in m.node_tree.nodes:
     if n.type=='VALTORGB':
      for e in n.color_ramp.elements:e.color=(*[v*c for v,c in zip(e.color,[.315,.45,.31])],1)
  for n in ('Balcony daylight','Dining daylight'):
   bpy.data.lights[n].energy*=.54
   bpy.data.lights[n].color=(1,.83,.64)
  light((247,25,79),(197,63,25),26,12,40,(1,.7,.43))
  for off in [-1,1]:
   cyl('Candlestick',silver,305+off*2,93,29.66,1,.33)
   cyl('Taper',bone,305+off*2,93,29.99,.38,7+off)
   ball('Flame',led,305+off*2,93,37.27+off,.1,.36)
 elif k==1:
  plant(259,17,.1,44)
 else:
  cyl('Lamp foot',metal,260,16,.1,5,.56)
  cyl('Floor lamp',metal,260,16,.6,.42,52)
  if k==0:ball('Globe',warm,260,16,55,6.2)
  else:
   lat('Floor shade',ink,260,16,47,[(0,9),(.49,9),(5,3),(5.4,2)])
   cyl('Lamp glow',warm,260,16,46.78,7.8,.22)
  light((260,16,46),(238,34,18),12,9,9)
 if k==2:
  for o in sc.objects:
   if o.type=='LIGHT' and o.name.startswith(('Balcony daylight','Dining daylight','Bounce','Ceiling bounce','Plaster bounce','Floor bounce','Hall bounce','Soft reflected','Nook window')):
    o.data.energy*=.11;o.data.color=(.46,.6,1)
  for m in bpy.data.materials:
   if m.name.startswith('Day view'):
    for nd in m.node_tree.nodes:
     if nd.type=='EMISSION':
      nd.inputs[1].default_value=.78
      mult=m.node_tree.nodes.new('ShaderNodeMixRGB');mult.blend_type='MULTIPLY';mult.inputs[0].default_value=1;mult.inputs[2].default_value=(.31,.52,.97,1)
      m.node_tree.links.new(nd.inputs[0].links[0].from_socket,mult.inputs[1]);m.node_tree.links.new(mult.outputs[0],nd.inputs[0])
  sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.16
  light((222,85,92),(210,60,13),11,48,42,(1,.62,.4))
  light((218,71,24),(232,64,11),1.4,3,3)
  light((298,96,59),(298,96,30),8,10,10)
  for m in bpy.data.materials:
   if m.name.startswith('SKEJBY |'):
    for n in m.node_tree.nodes:
     if n.type=='VALTORGB':
      for e in n.color_ramp.elements:e.color=(*[v*.37 for v in e.color[:3]],1)
 if k==1:
  for n in ('Balcony daylight','Dining daylight'):bpy.data.lights[n].color=(1,.91,.78)
 for i in range(4):ball('Citrus',paint('Fruit','ce6719'),298+i%2*2.53,96+i//2*2.43,31.54,1.34)
 lat('Bowl',bone,299.25,97.25,29.66,[(0,2),(.29,2.5),(1.8,5),(1.91,4.81),(.5,2.15)])
 sc.cycles.samples=8 if finish else 3;sc.cycles.max_bounces=6;sc.cycles.adaptive_threshold=.04 if finish else .075
 sc.render.resolution_x,sc.render.resolution_y=(1050,700) if finish else (540,360)
 sc.render.image_settings.file_format='PNG';sc.cycles.use_denoising=True
 bpy.context.preferences.filepaths.save_version=0
 for title,p,q,lens,shift in [
 ('Lounge',(274,120,48),(212,44,48),19.6,-.135),
 ('Dining',(204,62,51),(305,86,51),19,-.025),
 ('Wide',(208,163,54),(248,47,54),16.4,-.105),
 ('Coffee',(258,82,55),(303,138,55),31,-.04),
 ('Library',(245,82,48),(308,22,48),31,-.021),
 ('Kitchen',(282,33,54),(205,133,54),18.3,-.074)]:
  if 'pick' in sys.argv and title not in sys.argv:continue
  c=sc.camera;c.location=P(*p);c.rotation_euler=(P(*q)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens;c.data.shift_y=shift
  sc.view_settings.exposure=(-2.08 if hybrid else pick(-2.38,-2.45,-.92))-(.36 if title=='Kitchen' else 0)
  sc.render.filepath=str((root if finish else Path('/tmp'))/f'Style {idx+1} {title}.png')
  if finish and title=='Lounge':bpy.ops.wm.save_as_mainfile(filepath=str(root/f'Style {idx+1}.blend'))
  bpy.ops.render.render(write_still=True)
for idx in range(4):
 if 'only' not in sys.argv or str(idx+1) in sys.argv[sys.argv.index('only')+1:]:style(idx)
