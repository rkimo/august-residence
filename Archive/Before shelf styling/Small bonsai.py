import random
from math import sin,cos,pi
from mathutils import Vector
import bpy

def furnish(sc,P,slab,flat,wx,top,ups,wht):
 R=random.Random(71);u=R.uniform
 def mesh(n,m,vs,fs,smooth=True):
  me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update();me.materials.append(m)
  o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
  for p in me.polygons:p.use_smooth=smooth
  return o
 def lat(n,m,x,y,z,profile,aspect=1,front=False):
  count=64;verts=[]
  for h,r in profile:
   for i in range(count):
    a=i*pi*2/count
    verts.append(P(x-h,y+r*cos(a),z+r*sin(a)) if front else P(x+r*cos(a),y-r*sin(a)*aspect,z+h))
  fs=[(i+k,i+(k+1)%count,i+count+(k+1)%count,i+count+k) for i in range(0,len(verts)-count,count) for k in range(count)]
  return mesh(n,m,verts,fs)
 def path(n,m,pts,r):
  cr=bpy.data.curves.new(n,'CURVE');cr.dimensions='3D';cr.bevel_depth=r*.0254;cr.bevel_resolution=3;cr.use_fill_caps=True
  s=cr.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
  for p,v in zip(s.bezier_points,pts):
   p.co=P(*v[:3]);p.radius=v[3] if len(v)>3 else 1;p.handle_left_type=p.handle_right_type='AUTO'
  cr.materials.append(m);o=bpy.data.objects.new(n,cr);sc.collection.objects.link(o)
 def area(p,q,w,h,power):
  l=bpy.data.lights.new('Warm LED','AREA');l.shape='RECTANGLE';l.size=w*.0254;l.size_y=h*.0254;l.energy=power;l.color=(1,.60,.285)
  o=bpy.data.objects.new('Shelf light',l);sc.collection.objects.link(o);o.location=P(*p);o.rotation_euler=(P(*q)-o.location).to_track_quat('-Z','Y').to_euler()
 def mat(n,c,r=.4,met=0,glow=0):
  m=flat(n,c,r);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Metallic'].default_value=met
  if glow:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=glow
  return m
 warm=mat('LED',(1,.63,.29),.34,0,6)
 black=mat('Black anodised aluminium',(.013,.014,.016),.33,.48)
 rubber=mat('Rubber',(.005,.006,.007),.57);cone=mat('Driver',(.038,.037,.039),.38)
 chrome=mat('Chrome',(.64,.68,.71),.19,.98)
 lime=mat('Pistachio',(.34,.51,.067),.21,.13)
 clay=mat('Chalk stoneware',(.68,.55,.41),.68)
 bark=mat('Bark',(.094,.037,.012),.88)
 soil=mat('Soil',(.038,.023,.009),.96)
 jade=mat('Glaze',(.027,.058,.043),.29)
 greens=[mat('Leaf',c,.49) for c in [(.016,.065,.009),(.044,.14,.014),(.13,.265,.027),(.085,.19,.017),(.186,.32,.039)]]
 a,b=ups
 for z in [48,68,80]:
  slab('BOAXEL | shelf',wht,wx-15,wx-.45,a-.4,b+.4,z-.55,z,.0008)
  for y in (a+1.5,b-1.5):slab('BOAXEL | bracket',wht,wx-12,wx-.45,y-.15,y+.15,z-2.2,z-.55,0)
  slab('Channel',wht,300,300.7,10.3,34.3,z-.89,z-.54,.001)
  slab('Diffuser',warm,300.23,300.62,10.5,34.1,z-.91,z-.88,.0002)
  area((300.5,22.3,z-1),(311.4,22.3,z-11),23,.5,9.4)
 # enamel mushroom
 x,y=305,14.4
 lat('Enamel lamp',lime,x,y,top,[(0,.001),(0,2.3),(.18,2.4),(.39,2.32),(.6,1.75),(.98,1.18),(1.5,.76),(2.4,.42),(3.5,.27),(7,.23)])
 lat('Dome',lime,x,y,top+6.6,[(0,3.62),(.04,3.78)]+[(.1+3.87*sin(i*pi/48),3.8*cos(i*pi/48)) for i in range(25)])
 lat('Diffuser',warm,x,y,top+6.64,[(0,.001),(.02,3.64)])
 area((x,y,top+6.45),(307,14,top),4,4,3.4)
 lat('Catchall',chrome,304,29,top,[(0,0),(0,2.3),(.14,2.6),(.45,3.22),(1.31,4.18),(1.47,4.15),(1.4,3.99),(.68,3.09),(.3,2.35),(.28,0)])
 # Transparent speaker
 x,y,z=301,19,68.22
 glass=mat('Clear glass',(.8,.9,.92),.14);nt=glass.node_tree
 mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.92
 nt.links.new(nt.nodes['Principled BSDF'].outputs[0],mix.inputs[1]);nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
 for X in [x,x+4.55]:
  slab('Glass',glass,X,X+.08,y-5.1,y+5.1,z,z+8,.0003)
  for Y in (y-5.1,y+5.1):
   slab('Frame',black,X-.13,X+.16,Y-.14,Y+.14,z,z+8,.001)
   for Z in (z+.1,z+7.9):slab('Edge',black,x,x+4.68,Y-.12,Y+.12,Z-.11,Z+.11,.001)
  for Z in (z+.1,z+7.9):slab('Frame',black,X-.14,X+.16,y-5.21,y+5.21,Z-.12,Z+.12,.001)
 slab('Amplifier',black,x-.16,x+4.58,y-5.1,y+5.1,z,z+1.22,.002)
 for Y in (y-2.42,y+2.42):
  for X in [x+.35,x+4.22]:slab('Foot',rubber,X,X+.42,Y-.8,Y+.8,68,z,.0008)
  def disc(m,pr):lat('Speaker',m,x,Y,z+5.36,pr,front=True)
  disc(black,[(-2.46,0),(-2.46,1.26),(-1.03,1.4),(-.48,2.05),(.18,2.05),(.21,1.84)])
  disc(rubber,[(.21,1.85),(.32,1.72),(.34,1.59),(.22,1.43)])
  disc(cone,[(.22,1.44),(-.22,.68),(-.22,0)])
  disc(rubber,[(-.21,.67),(.02,.47),(.07,0)])
  path('Cable',rubber,[(x+2,Y,73),(x+2,Y+.56,70.8),(x+2,Y+.56,69)],.055)
 for Y,r in [(15,.27),(19,.48),(22,.13),(23,.13)]:lat('Controls',chrome,x-.13,Y,z+.62,[(0,r),(.36,r),(.38,0)],front=True)
 # bonsai in an oval pot
 lat('Bonsai dish',jade,303.5,25,48,[(0,0),(0,1.87),(.23,1.87),(.33,2.15),(1.49,2.57),(1.58,2.52),(1.58,2.34),(1.4,2.29)],1.44)
 lat('Earth',soil,303.5,25,49.4,[(0,2.32),(.28,1.38),(.37,0)],1.44)
 path('Trunk',bark,[(303.5,25,49.6,.99),(303.5,24,51.5,.73),(303.5,24.5,53,.52),(303.5,26.2,54.4,.37),(303.5,26.6,55.3,.19)],.55)
 vs=[];fs=[];idx=[]
 def leaf(c,d,w,angle,k):
  axis=Vector(d);cross=axis.cross(Vector((cos(angle),sin(angle),.3))).normalized()*w
  if w>.6:
   cross=Vector((u(-.22,.22),-d[2],d[1])).normalized()*w
  n=len(vs)
  for f,r in [(0,.02),(.23,.89),(.5,1),(.77,.61),(1,.01)]:
   for side in (-1,0,1):
    p=Vector(c)+f*axis+side*cross*r;p.z+=r*w*(.62-.25*abs(side));vs.append(P(*p))
  for i in range(4):
   for j in range(2):
    t=n+3*i+j;fs.append((t,t+1,t+4,t+3));idx.append(k)
 for Y,Z,A,B,X,r in [(24,51.7,21.9,52.6,303.5,1.85),(24.4,52.9,28.3,53.35,303.5,2.1),(26,54.3,25.6,55.44,303.5,2.48)]:
  path('Branch',bark,[(303.5,Y,Z,1),(X,(Y+A)/2,Z+.25,.75),(X,A,B,.3)],.21)
  for i in range(120):
   t=u(0,6.28);q=u(0,1)**.5
   leaf((X+q*r*.61*cos(t),A+q*r*sin(t),B+.52*(1-q*q)+u(-.19,.19)),(.53*cos(t),.53*sin(t),u(.12,.51)),u(.19,.35),t+1.57,R.randrange(4))
 R.seed(765)
 # trailing plant
 lat('Stoneware',clay,302,33,80,[(0,0),(0,2.12),(.18,2.47),(4.58,2.97),(4.72,2.96),(4.77,2.69),(4.32,2.63),(4.3,0)])
 for i in range(9):
  a=i*2.37
  pts=[(302,33,84),(302+cos(a)*2,33+sin(a)*2,86.7),(302+cos(a)*3.3,33+sin(a)*3.3,85.6)]
  if i<3:
   for j in range([12,8,5][i]):pts.append((296.8+.53*sin(j+i),36-2.97*i+cos(j),81-1.64*j))
  path('Vine',greens[1],pts,.063)
  for j,p in enumerate(pts[1:]):
   for v in ((-1,1) if j<2 else [(-1)**(j+i)]):
    t=a+v*.6 if j<2 else v*u(1.32,2.16)
    leaf(p,(2.1*cos(t),2.22*sin(t),u(-2.9,-1.68) if j>1 else u(-.6,2)),u(.88,1.26),t,R.randrange(1,5))
 o=mesh('Foliage',greens[0],vs,fs)
 for m in greens[1:]:o.data.materials.append(m)
 for p,i in zip(o.data.polygons,idx):p.material_index=i
