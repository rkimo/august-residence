# Front entry. Rest the door against its jamb to show the peephole and hardware.
group='E | Entry'
grain('Fumed ash',(26,4,1.6),[(.19,(.052,.046,.036)),(.42,(.068,.057,.044)),(.63,(.076,.067,.052)),(.82,(.094,.08,.062))],.5,bump=.0002,detail=6)
mat('Bronze jamb',(.236,.204,.186),.41,.39)
B('Entry header',243.29,281.47,245.61,248.04,83.77,102,'Plaster')
B('Front door',243.69,281.14,245.82,247.68,.34,83.72,'Fumed ash',.094)
B('Seal',243.32,281.46,247.68,248.06,0,84.01,'Gasket')
B('Sill',243.36,281.3,244.63,248.18,0,.34,'Satin')
for x in (243.35,281.38):
 B('Steel casing',x-1.12,x+1.12,245.21,246,.2,85.66,'Bronze jamb')
 B('Door stop',x-.32,x+.32,245.1,245.38,.2,83.97,'Nickel')
B('Head frame',242.45,282.41,245.16,246,83.36,85.88,'Bronze jamb')
handle(277.1,245.82,36.34,(0,-1),1)
for x,z,r in [(277.1,42,1.32),(262.32,59.47,.61)]:
 R('Lock bezel',(x,245.88,z),(x,245.28,z),r,chrome,.061)
R('Door viewer',(262.32,245.23,59.47),(262.32,245.34,59.47),.355,'Obsidian')
B('Deadbolt turn',276.16,278.01,244.76,245.37,41.77,42.27,'Nickel',.151)
for z in [10,39.8,73.8]:
 for i in range(5):C('Front door hinge',244.62,245.02,z+i*.81,z+i*.81+.8,.318,'Satin')
switch(243.33,236.6,13,1,True)
B('Entry switch',286.1,289.1,245.37,245.66,42.54,47.05)
B('Paddle',286.97,288.27,245.16,245.36,43.29,46.31,'Ceramic')
skirt(282.5,300.55,245.12,245.64)
skirt(310.62,327.57,257.47,258.02)
skirt(286.92,327.62,203.02,203.54)
a.slab_between('Angled base', (25.02,20.45),(25.84,21.5),.055,.01,.286,white,group)
# Higher vestibule beyond the closet end.
remove_names('Bulkhead - corridor to front door','Bulkhead - entry nook','Sprinkler 10 ')
B('Bulkhead - corridor',241.2,286.92,147,203.04,90,102,'Wall',0)
B('Fridge partition extension',238.32,243.32,203.04,247.08,90,102,'Plaster',0)
fire_head(305,231,102)
# Entry glazing and slot diffuser
E=True;east=327.6
window('Nook sill',202.75,258,-.8,4.76,0,2.33)
window('Nook head',202.75,258,-.8,4.76,100,102)
for u in (202.99,256.63):window('Nook jamb',u,u+1.46,-.8,4.76,2.26,100)
pane(204.16,256.88,2.1,100.23,2.25,1.19)
B('Diffuser trim',315.15,320,211.5,230.3,101.76,102,'Ceramic')
B('Diffuser',315.67,319.47,212.36,229.42,101.7,101.81,'Vent dark')
for i in range(6):B('Fin',315.84+i*.61,315.95+i*.61,212.32,229.55,101.61,101.77,alu)
group='E | Mechanical and coat closet'
# Walkway-facing doors, grille and controls
B('Mechanical outer frame',286.37,287.06,149.04,172.48,4.17,63.03,white)
B('Shadow reveal',286.11,286.42,149.52,172.06,4.88,62.38,'Vent dark')
B('Service panel',285.91,286.24,150.04,171.54,5.47,61.83,'Matte white',.09)
for v in [150.72,170.78]:
 for z in (6.33,60.9):R('Panel screw',(285.84,v,z),(285.93,v,z),.096,'Nickel')
grille(286.91,160.53,81.04,18.16,8.02,-1)
B('Room thermostat',285.61,286.93,158.07,163.75,67.86,71.68,'Ceramic',.27)
B('LCD display',285.54,285.66,159.75,162.84,68.63,70.93,'Ring')
for z in (68.85,69.8,70.76):B('Control',285.49,285.65,158.55,159.15,z-.19,z+.19,white)
casing(286.57,175.33,200.56,-1)
B('Door reveal',286.58,286.95,175.31,200.64,.15,80.03,seal)
B('Coat closet',286.37,286.81,175.56,200.32,.57,79.82,'Matte white')
handle(286.35,197.52,36,(-1,0),1)
for z in (9,39,71):C('Closet hinge',286.08,175.69,z,z+3.28,.198,'Nickel')
light('Nook window',(326,230,53),(266,220,42),50,77,182,(.828,.91,1))
light('Passage reflection',(264,156,76),(266,234,32),30,30,16,(1,.918,.849))
entrycam=view('13 | Front hall',(261.4,87,54),(266.8,222,49),23,-.041)
entryangle=view('14 | Entrance glazing',(246.6,193.7,52),(291,235,50),15.7,-.035)
entryreverse=view('15 | Entry to living',(252,240.6,53),(296,148,49),16.4,-.054)
views.extend([('Front hall',entrycam,400,520),('Entrance glazing',entryangle,560,390),('Entry to living',entryreverse,560,390)])
group='P | Powder room'
# The door is fully open toward the washer alcove.
B('Powder jamb right',132.64,137.07,126.09,128.54,0,90,'Matte white')
B('Powder lintel',101.96,132.68,126.12,128.52,80,90,'Plaster')
for u in (99.63,132.45):
 for v in [125.52,128.52]:B('Casing',u,u+2.67,v,v+.61,0,82.63)
for v in [125.54,128.52]:B('Casing head',102.21,132.5,v,v+.6,80,82.63)
prior=set(sc.objects)
B('Open powder leaf',132.09,133.54,128.44,158.58,.83,79.82,'Matte white')
handle(132.09,155.84,36,(-1,0),1)
handle(133.54,155.84,36,(1,0),-1)
powpivot=door_pivot('Powder swing',132.62,128.44,prior)
for h in (10,39.62,71.17):C('Hinge',132.88,128.77,h,h+3.2,.18,'Satin')
B('Powder grout bed',66.36,137.04,127,192.6,.01,.19,'Mortar',0)
for i in range(6):
 for j in range(6):
  x=66.36+12*i;v=128.52+12*j
  B('Stone square',x+.062,min(x+11.936,137.04),v+.062,min(v+11.936,192.6),.19,.31,'Limestone',.043)
B('Saddle',102,132.66,126.68,128.58,.02,.34,'Satin')
skirt(66.36,66.85,150.52,192.53,'Limestone')
skirt(66.36,105.25,192.1,192.61,'Limestone')
skirt(104.77,105.24,168.86,192.41,'Limestone')
skirt(88.36,101.96,128.5,129,'Limestone')
B('Divider shoe',105.1,107.71,168.38,168.86,.3,3.42,'Limestone')
# Reuse the main bath china at the plan position.
bpy.context.view_layer.update()
transform=Matrix.Translation(pos(P(85.64,192.6,0))) @ Matrix.Rotation(pi/2,4,'Z') @ Matrix.Translation(-pos(P(0,304.08-44.21,0)))
for ob in list(a.col('B | Sanitary fixtures').objects):
 new=ob.copy();new.name='WC '+ob.name;a.col(group).objects.link(new);new.matrix_world=transform@ob.matrix_world
# Chamfer from the listing photo, local axes normal and tangent to the diagonal.
rings('Diagonal powder wall', [[P(x,v,z) for x,v in [(66.36,128.52),(88.36,128.52),(66.36,150.52)]] for z in [0,90]],'Wall',0,smooth=False)
before_basin=set(sc.objects)
skirt(66.36,66.86,124.49,155.59,'Limestone')
# Shallow wall hung basin, offset mixer, exposed trap and services
def basinrow(x,v,w,d,z,r):return rect(x,-v,w,d,z,r)
cap('Compact basin',[basinrow(*r) for r in [(72.58,140.04,12.31,21.4,30,.38),(72.58,140.04,12.42,21.62,30.17,.32),(72.58,140.04,12.48,21.66,34.97,.25),(72.58,140.04,12.41,21.57,35.23,.27),(72.58,140.04,12.15,21.4,35.37,.29),(73.65,140.04,8.1,19.35,35.39,.47),(73.65,140.04,7.89,19.18,35.27,.46),(73.51,140.04,7.11,18.14,31.15,.93),(73.46,140.04,6.58,17.12,30.97,1.16),(73.46,140.04,6.41,16.88,30.95,1.18)]],por)
C('Drain',73.43,140,30.94,31.14,1.14,chrome,.073)
C('Tap base',68.23,140,35.37,35.61,1.1,chrome)
C('Monobloc tap',68.23,140,35.61,41.71,.845,chrome,.063)
R('Tap nose',(68.36,140,39.89),(72.28,140,38.38),.63,chrome,.092,.51)
C('Control collar',68.23,140,41.75,42.63,.81,chrome)
B('Lever',67.91,70.91,139.55,140.45,42.41,42.76,chrome,.112)
C('Drain tail',73.44,140,25.91,30,.98,'Nickel')
for z in [25.74,28.63]:C('Trap nut',73.44,140,z,z+.69,1.179,'Satin')
C('Elbow nut',69.78,140,22.42,23.04,1.07,'Satin')
C('Aerator',72.12,140,37.72,38.27,.49,'Nickel')
U('Bottle trap',[(73.44,140,26.95),(73.44,140,21.28),(73.06,140,20.33),(72.14,140,19.76),(71.11,140,19.76),(70.25,140,20.13),(69.78,140,20.98),(69.78,140,23.5),(69.41,140,24.18),(68.66,140,24.51),(66.38,140,24.51)],.81,'Satin')
for v in [135.89,144.5]:
 R('Angle stop',(66.38,v,24.18),(68.83,v,24.18),.48,chrome)
 R('Valve flange',(66.41,v,24.18),(66.78,v,24.18),1.06,'Satin')
 U('Supply hose',[(68.51,v,24.22),(68.51,v,26.28),(68.43,140+(v-140)*.21,29.87)],.17,'Satin')
B('Mirror edge',66.37,66.81,129.58,150.25,42.86,76.1,'Satin')
B('Powder mirror',66.8,66.94,129.62,150.21,42.89,76.06,'Silvered glass',.039)
switch(66.4,153,45,1,True)
bpy.context.view_layer.update()
angled=Matrix.Translation(pos(P(77.36,139.52,0))) @ Matrix.Rotation(-pi/4,4,'Z') @ Matrix.Translation(-pos(P(66.36,140.04,0)))
for part in set(sc.objects)-before_basin:part.matrix_world=angled@part.matrix_world
B('Fan flange',85.5,95.5,148,158,89.73,90)
B('Fan inset',86.25,94.75,148.75,157.25,89.62,89.78,'Vent dark')
for i in range(23):B('Fan louvre',86.22,94.76,148.84+i*.369,149.01+i*.369,89.51,89.63)
for x,X in [(86.17,94.89),(94.89,86.17)]:R('Fan brace',(x,148.6,89.49),(X,157.41,89.49),.174,white)
spot(85,137.15,19)
light('Frosted light',(102,147,86.4),(100,155,10),29,31,33,(1,.861,.703))
light('Powder door spill',(118,124.05,62),(99,186,31),25,43,12,(.869,.935,1))
# The builder drawing shows the laundry bay continuing into the thicker core wall.
group='P | Laundry bay'
remove_names('Wall - core wall','Wall - W/D partition')
for x,X,v in [(63.6,107.64,192.6),(107.64,137.04,198.5),(137.04,243.36,192.6)]:
 B('Core return',x,X,v,208.68,0,102,'Wall',0)
B('Tile return',107.64,137.04,192.6,198.5,0,.31,'Limestone')
B('Ceiling return',105.24,137.04,192.6,198.5,90,102,'Wall')
# Cut a real recess into the divider for the supply box.
for v,V,z,Z in [(168.84,173.1,0,102),(181.1,192.6,0,102),(173.1,181.1,0,39.6),(173.1,181.1,48.6,102)]:
 B('Laundry divider',105.24,107.64,v,V,z,Z,'Wall',0)
B('Box back',105.24,105.64,173.1,181.1,39.6,48.6,'Wall')
B('Recess shadow',105.63,105.72,173.12,181.08,39.67,48.57,'Vent dark')
for v in [172.57,180.87]:B('Connection trim',107.58,107.96,v,v+.8,39.02,49.19)
for z in [39.02,48.39]:B('Connection trim',107.58,107.96,173.32,180.95,z,z+.8)
mat('Hose rubber',(.017,.014,.013),.38)
mat('Access steel',(.16,.15,.14),.45,.38)
B('Ceiling access',116,126,168,178,89.79,90,'Access steel')
C('Ceiling fitting',121,173,89.51,89.8,1.1,'Nickel')
C('Ceiling fitting pin',121,173,88.49,89.54,.37,'Satin')
group='P | Laundry'
mat('Appliance white',(.779,.79,.804),.251)
en='Appliance white'
ink='Dial ink'
mat(ink,(.021,.022,.024),.46)
# A nominal compact machine, offset toward the door hinge. Actual clearances unknown.
for x in (114,134.5):
 for v in (169,190):C('Washer foot',x,v,.31,1.59,.79,'Gasket')
# Form a deck with a true opening so the lid can be raised for design checks.
B('Enamel washer',112.36,136.16,166.9,193.65,1.14,28.51,en,.39)
def surround(n,x,X,v,V,z,Z,r,m):
 rows=[]
 for h,inside in [(Z,False),(Z,True),(z,True),(z,False)]:
  row=[]
  for j in range(128):
   t=(j+.5)*pi/64;u=cos(t);w=sin(t)
   if inside:row.append((124.26+r*u,-176.87+r*w,h))
   else:
    d=max(abs(u),abs(w))
    row.append(((x+X+(X-x)*u/d)*.5,(-v-V+(V-v)*w/d)*.5,h))
  rows.append(row)
 faces=[(k*128+j,k*128+(j+1)%128,((k+1)%4)*128+(j+1)%128,((k+1)%4)*128+j) for k in range(4) for j in range(128)]
 mesh(n,sum(rows,[]),faces,m,.07)
surround('Washer surround',112.36,136.16,166.9,193.65,28.31,34.51,8.26,en)
surround('Deck joint',112.56,135.96,166.97,193.61,34.44,34.65,8.35,ink)
surround('Washer rim',112.31,136.21,166.78,193.65,34.57,35.57,7.67,en)
C('Washer basket',124.26,176.87,28.42,29.32,8.22,'Ring')
C('Agitator',124.26,176.87,29,33.85,2.48,en,.19,1.65)
C('Agitator collar',124.26,176.87,33.81,34.22,1.66,'Satin')
C('Dispenser',124.26,176.87,34.14,34.26,1.21,'Vent dark')
for h in [29.48+i*.47 for i in range(10)]:circle('Drum rib',124.26,-176.87,h,8.12,.135,'Satin')
circle('Loading rim',124.26,-176.87,35.39,7.68,.195,'Ceramic')
for v in (168.26,184.34):B('Lid seal',113.91,134.67,v,v+.18,35.54,35.66,'Ring',.05)
for x in (113.91,134.49):B('Lid seal',x,x+.18,168.44,184.34,35.54,35.66,'Ring',.05)
hinge=bpy.data.objects.new('Washer lid hinge | rotate X 0 to 36 degrees',None)
a.col(group).objects.link(hinge)
hinge.location=pos(P(124.26,184.43,35.75))
hinge.empty_display_size=inch*1.25
hinge.lock_location=(True,)*3;hinge.lock_rotation=(False,True,True)
limit=hinge.constraints.new('LIMIT_ROTATION')
limit.name='Approximate travel of top loading lid'
limit.owner_space='LOCAL';limit.use_limit_x=True;limit.min_x=0;limit.max_x=radians(36)
limit.use_transform_limit=True
hinge['Reference']='Approximate movement from comparable listing C9417710 image 8. Actual lid travel unknown.'
lidparts=[
 B('Top loading lid',114.08,134.5,168.41,184.33,35.63,35.92,en,.14),
 B('Lid underside',114.54,134.04,168.9,184.02,35.589,35.66,en,.129),
 B('Lid pull recess',120.91,127.56,168.29,169.03,35.66,35.97,ink,.14),
 B('Catch lip',120.91,127.56,168.73,169.13,35.95,36.09,en,.065)]
for part in lidparts:
 part.parent=hinge;part.location-=hinge.location
B('Energy label paper',112.91,117.12,166.867,166.913,27.68,34.08,'Ceramic')
B('Energy label band',113.04,116.99,166.84,166.89,32.9,33.91,ink)
label('ENERGUIDE',115,-166.82,33.4,.56,white,False)
for z in (28,28.37,29.61,29.82,30.03,30.37,31.21,32.01,32.34):
 B('Printed rule',113.23,116.8,166.84,166.88,z,z+.064,ink)
for x in (113.1,114.96):
 for j in range(7):B('Label fine print',x,x+1.65,166.834,166.87,28.61+.114*j,28.66+.114*j,ink)
group='P | Dryer and controls'
B('Laundry spine',112.39,136.13,185.22,193.7,35.53,51.44,en,.1)
# Tapered panel connects the dryer fascia to the rear of the washer deck.
def ramp(n,x,X,d,z,D,Z,th,m):
 return rings(n,[[(u,-v,h) for v,h in [(d,z),(D,Z),(D+th,Z),(d+th,z)]] for u in [x,X]],m,.079,smooth=False)
ramp('Dryer apron',112.46,136.06,167.17,50,185.19,35.69,1.25,en)
ramp('Apron emboss',113.38,135.17,168.17,49.01,183.97,36.46,.42,en)
for x in (113.29,135.16):R('Apron screw',(x,167.72,49.32),(x,167.51,49.15),.116,'Nickel')
B('Dryer unit',112.36,136.16,167.04,193.62,49.94,74.86,en,.36)
# Door perimeter has a flat bottom between two rounded chamfers.
def hatch(n,d,D,inset,m):
 outline=[(113.48,72.13),(113.84,72.64),(114.43,72.83),(134.18,72.83),(134.91,72.56),(135.14,72.03),(135.14,58.87),(134.95,58.19),(132.69,56.31),(131.91,56.02),(116.93,56.02),(116.24,56.28),(113.75,58.21),(113.48,58.88)]
 return rings(n,[[(124.31+(x-124.31)*inset,-v,64.4+(z-64.4)*inset) for x,z in outline] for v in [d,D]],m,.119,smooth=False)
hatch('Dryer seal',166.74,167.16,1,ink)
hatch('Dryer hatch',166.47,166.92,.976,en)
for z in (59.8,68.9):C('Hatch hinge',113.64,166.66,z,z+1.25,.115,'Satin')
B('Recessed pull',131.92,134.19,166.27,166.54,61.22,69.43,'Ring',.126)
B('Handle block',132.21,134.11,165.51,166.47,61.25,69.41,en,.21)
B('Panel joint',112.46,136.07,166.83,167.31,50.01,55.1,'Ring')
B('Control panel',112.38,136.15,166.41,167.11,49.98,54.99,en,.16)
for x,r,txt in [(114.52,1.12,'DRYER'),(121.97,.74,'TEMPERATURE'),(125.37,.74,'LOAD SIZE'),(132.61,1.29,'WASHER')]:
 z=52.41
 R('Dial surround',(x,166.42,z),(x,166.32,z),r,ink)
 R('Selector',(x,166.31,z),(x,165.45,z),r*.91,white,.074,r*.75)
 B('Raised grip',x-.174,x+.174,165.09,165.61,z-.77*r,z+.8*r,en,.075)
 B('Dial index',x-.057,x+.057,165.08,165.14,z+.41*r,z+.79*r,ink)
 label(txt,x,-166.38,54.47,.345,ink,False)
 for j in range(15):
  t=(j-7)*.357
  xx=x+sin(t)*r*1.23;zz=z+cos(t)*r*1.23
  R('Cycle mark',(xx,166.44,zz),(xx,166.37,zz),.047,ink,.006)
for x,txt in [(118.44,'START'),(128.53,'RINSE')]:
 R('Push button',(x,166.5,52.13),(x,166.23,52.13),.278,'Nickel')
 label(txt,x,-166.38,51.45,.3,ink,False)
for x,txt in [(114.55,'TIMED DRY'),(132.59,'PERMANENT PRESS'),(129.04,'DELICATES'),(117.45,'AIR FLUFF')]:
 label(txt,x,-166.38,50.64 if x in [114.55,132.59] else 53.36,.275,ink,False)
group='P | Exposed services'
# Flexible connections remain separate from the appliance for future enclosure studies.
def smooth_run(n,knots,r,m):
 pts=[Vector(k) for k in [knots[0]]+knots+[knots[-1]]]
 path=[]
 for k in range(len(pts)-3):
  a0,b0,c0,d0=pts[k:k+4]
  for j in range(12):
   t=j/12
   path.append((2*b0+(c0-a0)*t+(2*a0-5*b0+4*c0-d0)*t*t+(-a0+3*b0-3*c0+d0)*t**3)*.5)
 return U(n,path+[knots[-1]],r,m)
for i,v in enumerate([175.44,178.66]):
 R('Water valve',(105.65,v,43),(107.44,v,43),.58,'Nickel')
 R('Hose collar',(107.22,v,43),(108.11,v,43),.49,'Satin')
 smooth_run('Supply hose',[(107.89,v,43),(109.73,v,42.38),(111.18,v+1,39),(111.5-i*.83,v+4.5,32),(111.09-i*.8,192,29),(113.79,195,30),(115+i*3,193.52,31)],.348,'Hose rubber')
smooth_run('Drain loop',[(106.2,176.58,40.9),(108.14,176.58,41.91),(109.08,177.74,40.49),(109.26,183,24),(109.4,191.9,14),(112.7,195,13),(115.4,193,15)],.51,'Gasket')
B('Receptacle plate',107.54,107.88,183.64,186.3,42.83,47.38)
R('Plug',(107.87,184.83,45),(109.15,184.83,45),.86,ink)
smooth_run('Power lead',[(109,184.8,45),(110.36,184.79,44.6),(110.88,185.9,40.5),(110.96,193,38),(113.27,195,42),(114.64,193.6,49)],.245,'Hose rubber')
# Reflective ribbed duct visible in the slot behind the hoses.
C('Exhaust duct',110.05,190.9,46.2,82,1.94,'Satin')
for j in range(92):circle('Duct spiral',110.05,-190.9,46.32+j*.389,1.94,.093,'Nickel')
smooth_run('Duct elbow',[(110.05,190.9,81.85),(110.05,190.9,83.4),(111,190.9,85.1),(113,190.9,86),(117,190.9,86),(117,190.9,90)],1.94,'Satin')
R('Side outlet',(110.04,190.9,46.57),(113.2,190.9,46.57),1.92,'Satin')
group='P | Powder room'
light('Laundry bounce',(123,144,60),(117,177,48),22,39,9,(1,.953,.91))
powcam=view('16 | Powder room',(127.6,130.9,53),(82.57,158.5,43),17.5,-.073)
laundrycam=view('17 | Laundry',(113.5,117,47),(120.5,170,46),19.3,-.012)
hosecam=view('19 | Supply connections',(130.1,143,49),(109.78,171,44),27,-.014)
baycam=view('20 | Powder doorway',(129,134,52),(97,166,52),14.7,.018)
views.extend([('Powder room',powcam,550,420),('Laundry',laundrycam,390,510),('Connections',hosecam,510,405),('Powder doorway',baycam,610,422)])
opencam=view('22 | Top load access',(117,141,52),(121,173,39),28,-.023)
views.append(('Loading access',opencam,510,405))

widek=view('23 | Kitchen bulkhead',(167.5,84,55),(235,192,55),17.6,.004)
views.append(('Kitchen bulkhead',widek,608,342))

cornercam=view('24 | Bedroom corner',(73,82,51),(8,27,44),29,-.045)
jogcam=view('25 | Door return',(278,193,47),(288,246,44),19,-.155)
views.extend([('Bedroom corner',cornercam,500,390),('Entry return',jogcam,540,405)])

crosscam=view('27 | Kitchen and doors',(281,84,53),(192,172,51),20.4,-.008)
views.append(('Kitchen and doors',crosscam,560,420))
hallcheck=view('Hall | Kitchen to bedroom',(241,95,50),(117,151,50),26,-.013)
views.append(('Door heights',hallcheck,540,360))
