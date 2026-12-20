# Removable approximation of the listing accessories, independent of the kitchen.
group='K | Listing accessories'
# Boards, kitchen roll and toaster
box('Cutting board',1.1,15.4,.42,1.37,36.01,49.48,'End grain',.46)
box('Small board',1.8,12.5,1.36,2.05,36.02,45.5,'White splash',.28)
for r,z,Z,m in [(3.02,36,36.48,chrome),(.48,36.42,49,chrome),(2.74,36.47,47.65,'Linen')]:
 cyl('Paper towel stand',12.61,4.99,z,Z,r,m,.13)
box('Paper edge',10.08,12.64,7.64,7.76,36.52,47.58,'Linen')
box('Toaster foot',2.2,9.55,8.46,19.5,36,36.77,'Gasket',.27)
box('Toaster',2,9.82,8.11,19.97,36.53,43.27,'Inox',.93)
for x in (4.15,7.6):
 box('Toaster slot',x-.96,x+.96,9.42,18.7,43.25,43.32,'Gasket')
box('Slider',5.5,5.88,19.95,20.03,38.36,42.6,'Gasket')
box('Toast lever',4.8,6.59,19.98,20.92,42.13,42.48,black)
rod('Toast control',(7.95,19.84,38.21),(7.95,20.62,38.21),.65,chrome)
# Stovetop kettle
x,y=19.7,34.71
lathe('Whistling kettle',x,y,[(3.72,36.34),(4.03,36.5),(4.16,37.56),(4.05,39.27),(3.63,40.51),(2.88,41.56),(2.16,41.92)],chrome)
cyl('Kettle lid',x,y,41.84,42.21,2.28,'Satin',.145)
cyl('Knob',x,y,42.13,42.86,.73,black,.23)
circle('Base seam',x,y,37.29,4.17,.051,'Ring')
tube('Kettle grip',[(x-1.54*sin(t*pi/48),y+3.81*cos(t*pi/48),39.77+5.02*sin(t*pi/48)) for t in range(49)],.5,black)
rod('Spout',(x,31.69,38.41),(x,28.89,41.63),1.25,chrome,.1,.77)
rod('Whistle',(x,28.93,41.59),(x,28.67,41.91),.88,'Nickel',.12)
# Coffee machine, capsules and espresso cups
box('Coffee base',2.74,19.06,52.73,57.9,36.03,36.69,black,.32)
box('Coffee machine',3.12,13.73,52.81,57.81,36.66,45.11,black,1.26)
rod('Brew group',(6,55.32,44.03),(14.2,55.32,44.03),2.53,'Obsidian',.23)
rod('Brew trim',(13.98,55.32,44.03),(14.32,55.32,44.03),2.3,chrome,.12)
rod('Brew head',(14.32,55.32,44.03),(14.56,55.32,44.03),1.93,black,.12)
cyl('Spout',14.16,55.31,41.21,42.74,.53,chrome)
cyl('Drip tray',17.04,55.34,36.64,37.3,2.58,'Ring',.21)
for i in range(6):circle('Grille',17,55.34,37.31,.35+i*.35,.043,chrome)
for j,m in enumerate(['Dusk','Gold']):
 v=59.43+j*2.16
 for i in range(5):
  z=37.73+i*1.57
  rod('Capsule',(1.54,v,z),(3.03,v,z),.82,m,.094,.56)
  rod('Foil',(1.51,v,z),(1.62,v,z),.93,chrome)
 for d in [-.86,.86]:cyl('Capsule stand',2.21,v+d,36.25,45.33,.062,chrome)
box('Capsule holder',.9,3.86,58.15,62.8,36,36.84,'Satin',.26)
mat('Clear tumbler',(.79,.91,.88),.072).inputs['Transmission Weight'].default_value=1
for u,v in [(16,60),(19.32,61.46)]:
 lathe('Glass cup',u,v,[(1.24,36.01),(1.36,36.18),(1.5,39.04),(1.39,39.04),(1.2,36.43)],'Clear tumbler')
# Two folded tea towels draped around the handle, with rippling hems
for start,width,m in [(29.76,5.73,'Linen'),(35.69,5.19,'Graphite')]:
 def clothpoint(u,v):
  y=start+width*u
  x=27+1.25*sin((y-29.5)*pi/21)
  ripple=.19*sin(15*u+.9*v)+.113*sin(27*u-1.7*v)
  if v<0: return (x-.78*cos(pi*(1+v)),y,28.64+.78*sin(pi*(1+v)))
  return (x+.78+ripple*min(1,v*6)+.21*v,y+.32*v*sin(u*8),28.64-(14.13+.32*sin(6*u)+.22*sin(u*13))*v)
 vv=[-1+t/20 for t in range(20)]+[t/32 for t in range(33)]
 pts=[clothpoint(i/44,v) for v in vv for i in range(45)]
 ob=mesh('Tea towel',pts,[(k,k+1,k+46,k+45) for k in range(len(pts)-45) if k%45!=44],m,smooth=True)
 ob.modifiers.new('Thickness','SOLIDIFY').thickness=.0018
 if m=='Linen':
  for v in [.84,.89,.95]:
   tube('Woven stripe',[(x+.03,y,z) for x,y,z in [clothpoint(i/44,v) for i in range(45)]],.054,'Graphite')
  for u in [.09,.17]:
   tube('Woven stripe',[(x+.04,y,z) for x,y,z in [clothpoint(u,v) for v in vv]],.045,'Graphite')
