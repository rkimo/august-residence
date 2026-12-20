"""Complete the unfurnished shell. Coordinates in plan inches, +v toward front door."""
origin=Vector((0,0,0))
from mathutils import Matrix
def B(n,x,X,v,V,z,Z,m=white,b=.045):return box(n,x,X,-V,-v,z,Z,m,b)
def C(n,x,v,z,Z,r,m=white,b=.03,r2=None):return cyl(n,x,-v,z,Z,r,m,b,r2)
def P(x,v,z):return (x,-v,z)
def R(n,p,q,r,m=chrome,b=.025,r2=None):return rod(n,P(*p),P(*q),r,m,b,r2)
def U(n,pts,r,m=chrome):return tube(n,[P(*p) for p in pts],r,m)
def spot(x,v,power=7,h=90):
 C('Recessed trim',x,v,h-.25,h,2.52)
 C('Reflector',x,v,h-.33,h-.24,2.04,'Nickel')
 C('Diffuser',x,v,h-.39,h-.32,1.75,'Pearl light')
 light('Downlight',(x,v,h-.6),(x,v,0),6,6,power,(1,.797,.592))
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
# Maintain the existing bedroom door and case heights.
if hall_z!=90:
 remove_names('Bulkhead - bedroom hall')
 B('Bulkhead - bedroom hall',104.4,168.32,84.6,127.6,hall_z,102,'Wall',0)
 for ob in sc.objects:
  if ob.name.startswith(('Sprinkler 6 ','Smoke/CO detector 2')):
   ob.location.z+=(hall_z-90)*inch
group='D | Bedroom'
E=False
J=[0,55.2,107.04,163.68]
window('Bedroom sill',0,163.68,-.8,4.72,0,3)
remove_names('Bulkhead - over bedroom closet','Header 4','Sprinkler 7 ','Sprinkler 8 ','Sprinkler 1 ','Sprinkler 2 ','Bulkhead - closet hall','Bulkhead - powder')
# Adjacent drops have their own footprints to avoid overlapping undersides.
B('Bulkhead - powder',65,138,128.52,192.6,90,102,'Wall',0)
B('Bulkhead - bath',0,75,206.28,304.08,90,102,'Wall',0)
B('Header 4',30.84,61.68,206.28,208.68,80,102,'Wall',0)
B('Bulkhead - closet hall',0,64,146.04,206.28,90,102,'Matte white',0)
B('Bulkhead - passage entrance',35,64,137,146.04,90,102,'Matte white',0)
window('Bedroom head',55.2,163.68,-.8,4.72,99,102)
for x in J:window('Bedroom jamb',x-.8,x+.8,-.65,4.65,2,100)
for i,(l,r) in enumerate(zip(J,J[1:])):
 if i:
  pane(l+.41,r-.41,86,100,2.21,1)
  window('Transom',l,r,-.09,4.22,84.86,86.32)
  pane(l+.41,r-.41,3,18.85,2,1.12)
  pane(l+.41,r-.41,19.31,40.43,1.48,1.52)
  pane(l+.41,r-.41,41.13,85.42,2,1.16)
  for h in (18.65,40.23):window('Vent sash',l,r,-.41,4.31,h,h+1.12)
  x=(l+r)*.5
  window('Latch keeper',x-2.67,x+2.67,-1.01,.33,18.93,19.68)
  window('Awning handle',x-2.15,x+2.15,-1.68,-.86,19.17,19.83,'Nickel',.14)
 else:
  pane(l+.41,r-.41,3,85.54,2,1.29)
  window('Fixed panel cap',l,r,-.29,4.42,84.9,86.15)
# The first pane has an opaque head return. The two other bays retain glass above.
B('Bulkhead - first pane',0,55.26,-4.72,4.39,86.09,102,'Matte white',.035)
B('Bedroom perimeter soffit',0,35,4.39,146.04,90,102,'Matte white',0)
# The long soffit continues to the closet face, with a recessed cross return.
B('Bulkhead - over bedroom closet',127,163.8,0,84.6,90,102,'Matte white')
grille(127,42,96,17,6.18,-1)
def fire_head(x,v,z):
 C('Sprinkler flange',x,v,z-.24,z,1.45,white)
 C('Sprinkler fitting',x,v,z-1.7,z-.19,.395,'Nickel')
 for h,r in [(z-.29,1.39),(z-2.1,.9)]:circle('Sprinkler guard',x,-v,h,r,.061,white)
 for i in range(6):
  u=cos(i*pi/3);t=sin(i*pi/3)
  R('Sprinkler wire',(x+1.39*u,v+1.39*t,z-.28),(x+.9*u,v+.9*t,z-2.13),.058,white)
for loc in [(15,66,90),(135.1,69,90),(45.9,195,90),(24,106,90)]:fire_head(*loc)
R('Sprinkler side plate',(35.0,68,95.75),(35.24,68,95.75),1.53,white)
R('Sprinkler side head',(35.18,68,95.75),(36.87,68,95.75),.49,'Nickel')
for t in [-1,1]:R('Sprinkler guard',(35.25,68,95.75+t*1.1),(37.38,68,95.75+t*.61),.077,white)
R('Sprinkler guard',(37.38,68,95.14),(37.38,68,96.36),.077,white)
C('Smoke alarm',49,117,100.76,102,3.06,white,.19)
C('Smoke alarm vent',49,117,100.48,100.78,2.48,'Mortar')
C('Smoke alarm face',49,117,100.07,100.57,2.39,white,.18)
# Slotted register visible immediately past the bathroom casing in August's hall photo.
B('Air return frame',52.7,60.2,211,225,89.74,90,white)
B('Air return opening',53.32,59.58,211.64,224.36,89.62,89.74,'Vent dark')
for j in range(15):
 x=53.39+.42*j
 B('Grille wire',x,x+.09,211.62,224.37,89.54,89.66,'Satin')
# Short white return at the window end of the headboard wall.
B('Bedroom window return',0,5.35,.73,8.25,0,90,'Matte white',.055)
skirt(0,5.39,8.25,8.78);skirt(5.35,5.88,.8,8.78)
skirt(0,.53,8.25,146.04);skirt(.5,26.03,145.5,146.04)
skirt(63.07,63.6,126.12,205.92)
skirt(102,139,83.93,84.48);skirt(163.1,163.68,0,7.2)
for v in [15,48,55.5,109]:switch(0,v,13,1,True)
for x in [108,114]:
 B('Data plate',x,x+2.71,84.22,84.48,11.12,15.43)
 B('Socket',x+.97,x+1.74,84.13,84.22,12.99,13.71,'Nickel')
B('Bedroom header',102,104.4,86.78,126.15,80,102,'Plaster')
casing(101.73,86.78,126.13,-1);casing(104.69,86.78,126.13,1)
def door_pivot(name,x,v,prior):
 parts=set(sc.objects)-prior
 pivot=bpy.data.objects.new(name,None)
 a.col(group).objects.link(pivot)
 pivot.location=pos(P(x,v,0));pivot.empty_display_size=inch*2
 for part in parts:
  part.parent=pivot;part.location-=pivot.location
 return pivot
prior=set(sc.objects)
B('Open bedroom door',65.08,102.14,124.14,125.62,.63,79.88,'Matte white',.091)
handle(67.92,124.14,36,(0,-1),-1)
handle(67.92,125.62,36,(0,1),1)
bedpivot=door_pivot('Bedroom swing',102.09,125.57,prior)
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
for v,V,x in [(148.48,178.4,24.25),(176.72,206.2,25.56)]:
 B('Bypass panel',x-1.1,x,v,V,.57,79.91,'Matte white')
 for u in (v,V-.5):B('Slider stile',x-1.14,x+.09,u,u+.48,.41,80,alu)
B('Interlock seal',24.15,24.47,176.87,178.32,.43,79.9,'Mortar')
B('Valance',23.21,26.38,148.43,206.27,77.67,80.02,white)
B('Valance return',23.21,26.34,148.43,206.27,80,90,white)
B('Closet jamb',23.25,26.19,148.42,149.05,.36,78,white)
B('Jamb cap',23.25,26.19,205.59,206.29,.36,78,white)
B('Lower track',22.56,26.27,148.43,206.28,0,.46,alu)
B('Linen shelf',2,22,148.6,205.99,68.2,69)
R('Clothes pole',(12,148.59,65),(12,205.86,65),.59)
switch(63.6,167,13,-1,True)
switch(63.6,197,45,-1)
spot(45.5,161,12,90)
bpy.data.lights['Hall daylight'].energy=10
bpy.data.lights['Hall daylight'].color=(.79,.88,1)
light('Hall wash',(45,171,80),(46,200,32),21,13,8,(1,.736,.477))
light('Bedroom windows',(78,1.16,50),(71,102,31),144,85,276,(.826,.908,1))
light('Bedroom bounce',(58,88,70),(133,33,47),62,47,28,(.98,.94,.869))
light('Wardrobe spill',(42,137,65),(43,196,44),32,37,5,(1,.827,.667))
bedcam=view('09 | Bedroom',(38,129,53),(78,23,51),21.4,-.015)
wardcam=view('10 | Wardrobe',(59,66,53),(145,38,51),23.2,-.03)
hallcam=view('11 | Closet passage',(44.5,131,53),(42.6,208,44),22.7,-.091)
passagecam=view('Bedroom | Passage reference',(11,24,52),(47,139,52),19,.024)
backcam=view('12 | Bedroom to bath',(16,12,54),(81,121,51),17.6,-.045)
sashcam=view('21 | Bedroom window detail',(99.6,107,53),(35,31,51),18.6,-.022)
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
