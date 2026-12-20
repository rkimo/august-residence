"""Complete the unfurnished shell. Coordinates in plan inches, +v toward front door."""
origin=Vector((0,0,0))
from mathutils import Matrix
def B(n,x,X,v,V,z,Z,m=white,b=.045):return box(n,x,X,-V,-v,z,Z,m,b)
def C(n,x,v,z,Z,r,m=white,b=.03,r2=None):return cyl(n,x,-v,z,Z,r,m,b,r2)
def P(x,v,z):return (x,-v,z)
def R(n,p,q,r,m=chrome,b=.025,r2=None):return rod(n,P(*p),P(*q),r,m,b,r2)
def U(n,pts,r,m=chrome):return tube(n,[P(*p) for p in pts],r,m)
def spot(x,v,power=7):
 C('Recessed trim',x,v,89.75,90,2.52)
 C('Reflector',x,v,89.67,89.76,2.04,'Nickel')
 C('Diffuser',x,v,89.61,89.68,1.75,'Pearl light')
 light('Downlight',(x,v,89.4),(x,v,0),6,6,power,(1,.797,.592))
def light(n,p,q,w,h,power,rgb):
 area(n,P(*p),P(*q),w,h,power,rgb)
 a.col(group).objects[-1].visible_glossy=False
def view(n,p,q,lens,shift=-.05):return camera_at(n,P(*p),P(*q),lens,shift)
def skirt(x,X,v,V,m=white):
 B('Skirting',x,X,v,V,.02,3.23,m,.045)
 B('Base cap',x,X,v,V,3.23,3.49,m,.085)
def panelx(n,x,v,V,z,Z,m=white):
 B(n,x-.34,x+.34,v,V,z,Z,m,.051)
def grille(x,v,z,w,h,side=1):
 def plate(n,u,U,d,D,l,L,m):B(n,*sorted([x+d*side,x+D*side]),v+u,v+U,z+l,z+L,m,.014)
 plate('HVAC flange',-w/2,w/2,-.08,.21,-h/2,h/2,white)
 plate('Duct',-w/2+.6,w/2-.6,.2,.23,-h/2+.6,h/2-.6,'Vent dark')
 for i in range(8):
  q=-h*.5+.81+i*(h-1.78)/7
  plate('Louvre',-w*.5+.63,w*.5-.63,.24,.38,q,q+.099,alu)
 for i in range(20):
  q=-w*.5+.75+i*(w-1.53)/19
  plate('Vertical wire',q,q+.044,.33,.4,-h*.5+.6,h*.5-.6,alu)
def switch(x,v,z,side=1,duplex=False):
 B('Wall plate',*sorted([x,x+.24*side]),v-1.44,v+1.44,z-2.25,z+2.25,white,.079)
 for m in ([-.799,.799] if duplex else [0]):
  h=.69 if duplex else 1.29
  B('Receptacle',*sorted([x+.24*side,x+.36*side]),v-.711,v+.711,z+m-h,z+m+h,'Ceramic')
  if duplex:
   for t in [-.27,.27]:B('Blade slot',*sorted([x+.36*side,x+.39*side]),v+t-.04,v+t+.04,z+m+.02,z+m+.32,seal)
def handle(x,v,z,face,sign):
 # surface normal in x or plan y
 def pp(d,u):return (x+face[0]*d+face[1]*u,v+face[1]*d+face[0]*u,z)
 R('Rose',pp(0,0),pp(.35,0),1.28,'Satin',.07)
 R('Latch spindle',pp(.34,0),pp(2.1,0),.411,chrome,.061)
 u=pp(1.78,-sign*.42); w=pp(2.44,sign*4.41)
 B('Lever',*sorted([u[0],w[0]]),*sorted([u[1],w[1]]),z-.24,z+.24,'Nickel',.115)
def casing(x,v,V,side):
 for u in (v-2.48,V-.28):panelx('Door casing',x,u,u+2.76,0,82.62)
 panelx('Lintel trim',x,v,V,80,82.62)
 for u in (v-2.29,V-.01):panelx('Raised trim',x+side*.14,u,u+2.24,0,82.35,'Ceramic')
def remove_names(*starts):
 for ob in list(sc.objects):
  if ob.name.startswith(starts):bpy.data.objects.remove(ob,do_unlink=True)
remove_names('Bedroom glazing trim','Glass N','Mullion N','Bedroom closet','Closet hall','Bedroom door','Powder door','Front door','Entry closet door','Thermostat','Mech access','Glass E3','Mullion E','Window sill E3','Window head E3','HVAC grille - bedroom','HVAC grille - corridor','Tile floor 1','Powder toilet','Powder mirror','Powder sink','Powder exhaust','Stacked washer','Ceiling light 1','Ceiling light 2','Ceiling light 4','Header 3','Header 2','Header 1')
# Continue the dark floorboards through the threshold and into the entry.
group='D | Flooring'
random.seed(712)
for i in range(58):
 x=-.68+5.7*i
 if 23<x<65 or x>236:
  v=193.51
  while v<(260 if x>236 else 209):
   V=min(v+random.uniform(17,48),260 if x>236 else 209)
   if V-v>.08:B('Return plank',x,x+5.68,v,V-.024,-.075,0,'Smoked oak'+str(random.randrange(5)),.031)
   v=V
for o in list(a.col('Shell').objects):
 if o.name.startswith('Wing floor'):o.location.z-=.076*inch
group='D | Bedroom'
E=False
J=[0,55.2,107.04,163.68]
window('Bedroom sill',0,163.68,-.8,4.72,0,3)
window('Bedroom head',0,163.68,-.8,4.72,99,102)
for x in J:window('Bedroom jamb',x-.8,x+.8,-.65,4.65,2,100)
for i,(l,r) in enumerate(zip(J,J[1:])):
 pane(l+.41,r-.41,86,100,2.21,1)
 window('Transom',l,r,-.09,4.22,84.86,86.32)
 if i==1:
  pane(l+.41,r-.41,3,32.55,2,1.71)
  pane(l+.41,r-.41,32.55,85.42,2,1.16)
  window('Vent sash',l,r,-.19,4.31,32.1,33.72)
  window('Window latch',78,84,-1.25,.33,32.4,33.4,'Nickel')
 else:pane(l+.41,r-.41,3,85.54,2,1.29)
# Box-out over bed, ventilation over custom wardrobe
B('Bedroom perimeter soffit',0,22.51,0,146.04,93.9,102,'Matte white')
grille(139.2,42,96,17,6.18,-1)
skirt(0,.53,0,146.04);skirt(.5,26.03,145.5,146.04)
skirt(63.07,63.6,126.12,205.92)
skirt(102,139,83.93,84.48);skirt(163.1,163.68,0,7.2)
for v in [48,55.5,109]:switch(0,v,13,1,True)
for x in [108,114]:
 B('Data plate',x,x+2.71,84.22,84.48,11.12,15.43)
 B('Socket',x+.97,x+1.74,84.13,84.22,12.99,13.71,'Nickel')
B('Bedroom header',102,104.4,86.78,126.15,80,102,'Plaster')
casing(101.73,86.78,126.13,-1);casing(104.69,86.78,126.13,1)
B('Open bedroom door',65.08,102.14,124.14,125.62,.63,79.88,'Matte white',.091)
handle(67.92,124.14,36,(0,-1),-1)
handle(67.92,125.62,36,(0,1),1)
for z in (9,41,72):C('Butt hinge',102.09,125.57,z,z+3.5,.237,'Nickel')
group='D | Built-in wardrobe'
# The unit photo shows a partly open white wardrobe with narrow vertical grooves.
B('Closet rear',162.63,163.68,7,84,0,89.7,'Warm white paint')
for v in [7.2,32.45,57.85,83.47]:
 B('Melamine gable',140.89,162.67,v,v+.78,0,89.84)
for z in [.32,3.18,76.25,88.86]:
 B('Wardrobe shelf',140.84,162.66,7.2,84.19,z,z+.84)
for z in (3.38,87.87):B('Sliding channel',138.81,141.12,7.13,84.31,z,z+.61,alu)
for z in (39.61,40.67):
 B('Divider shelf',140.84,162.52,7.97,57.84,z,z+.69)
for v,V in [(8,32.45),(33.24,57.81)]:
 for z in (36.5,73.65):R('Clothes rail',(151.6,v,z),(151.6,V,z),.52,'Satin')
for i in range(4):
 z=9.5+i*7.39
 B('Drawer front',141.1,141.9,33.31,57.58,z,z+6.63,white,.065)
 B('Finger recess',141.78,142.04,33.36,57.54,z+6.59,z+7.34,'Gasket')
B('Open shoe shelf',141,162.5,33.26,57.74,8.56,9.27)
B('Recessed toe',141,141.75,7.91,84,.05,3.38,alu)
for x,v in [(139.98,44.2),(139.11,45.5)]:
 panelx('Grooved slider',x,v,v+38.5,3.89,87.89,'White splash')
 for j in range(1,14):
  u=v+38.5*j/14
  B('Reed',x-.365,x-.336,u-.039,u+.039,4.07,87.74,'Mortar',.009)
group='D | Closet passage'
B('Closet header',0,26.1,148.44,206.28,80,90,'Plaster')
for v,V,x in [(148.48,178.4,24.1),(177.02,206.2,25.56)]:
 B('Bypass panel',x-1.1,x,v,V,.57,79.91,'Matte white')
 for u in (v,V-.5):B('Slider stile',x-1.14,x+.09,u,u+.48,.41,80,alu)
B('Valance',23.21,26.38,148.43,206.27,77.58,80.02,white)
B('Lower track',22.56,26.27,148.43,206.28,0,.46,alu)
B('Linen shelf',2,22,148.6,205.99,68.2,69)
R('Clothes pole',(12,148.59,65),(12,205.86,65),.59)
switch(63.6,167,13,-1,True)
switch(63.6,197,45,-1)
spot(45.5,160,11)
light('Bedroom windows',(78,1.16,50),(71,102,31),144,85,371,(.826,.908,1))
light('Bedroom bounce',(58,88,70),(133,33,47),62,47,28,(.98,.94,.869))
light('Wardrobe spill',(42,137,65),(43,196,44),32,37,14,(1,.897,.783))
bedcam=view('09 | Bedroom',(38,129,53),(78,23,50),21.4,-.078)
wardcam=view('10 | Wardrobe',(59,66,53),(145,38,51),23.2,-.069)
hallcam=view('11 | Closet passage',(44.9,117,55),(43.5,208,49),24,-.055)
backcam=view('12 | Bedroom to bath',(55,9,54),(69,127,52),18.4,-.078)
# Trim entry flooring to the outside faces of the entry door and angled return.
def threshold(u):return 246.85+min(12.45,max(0,(u-300.63)*1.323))
for o in list(sc.objects):
 if o.name.startswith('Wing floor') and o.location.x/inch>200:
  bpy.data.objects.remove(o,do_unlink=True)
 elif o.name.startswith('Return plank') and o.location.x/inch>200:
  x,y,z=o.location/inch
  if -y-o.dimensions.y/(2*inch)>=threshold(x+2.84):
   bpy.data.objects.remove(o,do_unlink=True);continue
  for vert in o.data.vertices:
   u=x+vert.co.x/inch
   vert.co.y=max(vert.co.y,(-threshold(u)-y)*inch)
group='E | Entry'
a.prism('Entry substrate',[(x/12,v/12) for x,v in [(238,192),(327.6,192),(327.6,259.25),(310.04,259.25),(300.63,246.84),(238,246.84)]],-.097,-.007,'Ash',group)
