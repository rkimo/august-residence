# Front entry. Rest the door against its jamb to show the peephole and hardware.
group='E | Entry'
grain('Fumed ash',(26,4,1.6),[(.19,(.133,.107,.093)),(.42,(.176,.145,.13)),(.63,(.193,.163,.144)),(.82,(.236,.206,.19))],.5,bump=.0002,detail=6)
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
# Entry glazing and slot diffuser
E=True;east=327.6
window('Nook sill',202.75,258,-.8,4.76,0,2.33)
window('Nook head',202.75,258,-.8,4.76,88,90)
for u in (202.99,256.63):window('Nook jamb',u,u+1.46,-.8,4.76,2.26,88)
pane(204.16,256.88,2.1,88.23,2.25,1.19)
B('Diffuser trim',315.15,320,211.5,230.3,89.76,90,'Ceramic')
B('Diffuser',315.67,319.47,212.36,229.42,89.7,89.81,'Vent dark')
for i in range(6):B('Fin',315.84+i*.61,315.95+i*.61,212.32,229.55,89.61,89.77,alu)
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
B('Open powder leaf',132.09,133.54,128.44,158.58,.83,79.82,'Matte white')
handle(132.09,155.84,36,(-1,0),1)
handle(133.54,155.84,36,(1,0),-1)
for h in (10,39.62,71.17):C('Hinge',132.88,128.77,h,h+3.2,.18,'Satin')
B('Powder grout bed',66.36,137.04,127,192.6,.01,.19,'Mortar',0)
for i in range(6):
 for j in range(6):
  x=66.36+12*i;v=128.52+12*j
  B('Stone square',x+.062,min(x+11.936,137.04),v+.062,min(v+11.936,192.6),.19,.31,'Limestone',.043)
B('Saddle',102,132.66,126.68,128.58,.02,.34,'Satin')
skirt(66.36,66.85,128.6,192.53,'Limestone')
skirt(66.36,105.25,192.1,192.61,'Limestone')
skirt(104.77,105.24,168.86,192.41,'Limestone')
skirt(66.36,101.96,128.5,129,'Limestone')
B('Divider shoe',105.1,107.71,168.38,168.86,.3,3.42,'Limestone')
# Reuse the main bath china at the plan position.
bpy.context.view_layer.update()
transform=Matrix.Translation(pos(P(85.64,192.6,0))) @ Matrix.Rotation(pi/2,4,'Z') @ Matrix.Translation(-pos(P(0,304.08-44.21,0)))
for ob in list(a.col('B | Sanitary fixtures').objects):
 new=ob.copy();new.name='WC '+ob.name;a.col(group).objects.link(new);new.matrix_world=transform@ob.matrix_world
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
U('Bottle trap',[(73.44,140,26.95),(73.44,140,21.28),(73.06,140,20.33),(72.14,140,19.76),(71.11,140,19.76),(70.25,140,20.13),(69.78,140,20.98),(69.78,140,23.5),(69.41,140,24.18),(68.66,140,24.51),(66.38,140,24.51)],.81,'Ring')
for v in [135.89,144.5]:
 R('Angle stop',(66.38,v,24.18),(68.83,v,24.18),.48,chrome)
 R('Valve flange',(66.41,v,24.18),(66.78,v,24.18),1.06,'Satin')
 U('Supply hose',[(68.51,v,24.22),(68.51,v,26.28),(68.43,140+(v-140)*.21,29.87)],.17,'Satin')
B('Mirror edge',66.37,66.81,129.58,150.25,42.86,76.1,'Satin')
B('Powder mirror',66.8,66.94,129.62,150.21,42.89,76.06,'Silvered glass',.039)
switch(66.4,154.32,45,1,True)
B('Fan flange',85.5,95.5,148,158,89.73,90)
B('Fan inset',86.25,94.75,148.75,157.25,89.62,89.78,'Vent dark')
for i in range(23):B('Fan louvre',86.22,94.76,148.84+i*.369,149.01+i*.369,89.51,89.63)
for x,X in [(86.17,94.89),(94.89,86.17)]:R('Fan brace',(x,148.6,89.49),(X,157.41,89.49),.174,white)
spot(85,137.15,19)
light('Frosted light',(102,147,86.4),(100,155,10),29,31,33,(1,.861,.703))
light('Powder door spill',(118,124.05,62),(99,186,31),25,43,12,(.869,.935,1))
group='P | Laundry'
# White stacked laundry centre, top load washer under front loading dryer
mat('Appliance white',(.779,.79,.804),.251)
en='Appliance white'
mat('Dial ink',(.038,.061,.094),.46)
B('Washer feet',110,135.1,165.2,191,.32,1.43,'Gasket')
B('Enamel washer',109.16,135.88,164.76,191.24,1.07,34.4,en,.41)
B('Washer rim',109.13,135.94,164.59,191.22,34.33,35.42,en,.27)
B('Loading recess',110.69,134.4,166.16,188.62,35.32,35.55,'Ring',.093)
B('Top loading lid',110.86,134.22,166.33,188.41,35.42,35.88,en,.19)
B('Lid catch',117,128,166.17,167.14,35.48,35.91,'Gasket')
B('Catch edge',117,128,166.23,167.17,35.89,36.15,en,.11)
B('Laundry spine',109.2,135.8,188.65,191.5,35.23,54.21,en,.09)
B('Sloping bulkhead',109.26,135.79,169.4,188.79,42.27,51.4,en,.236).rotation_euler.x=radians(25)
B('Dryer unit',109.16,135.89,164.51,191.44,49.21,76.42,en,.413)
B('Dryer seal',110.38,134.53,164.29,164.62,55.11,74.11,'Gasket',.147)
B('Dryer hatch',110.56,134.37,164.11,164.51,55.29,73.94,en,.188)
B('Recessed handle',131.14,133.48,163.61,164.21,61.34,70.35,'Mark',.222)
B('Handle',131,133.02,162.97,163.83,61.37,70.35,en,.26)
B('Control panel',109.19,135.84,163.74,164.64,49.11,54.43,en,.222)
ink='Dial ink'
for i,(x,r,txt) in enumerate([(111.81,1.37,'DRYER'),(117.62,.724,'TEMP'),(121.75,.724,'LOAD'),(125.4,.724,'WASH'),(132.4,1.49,'CYCLE')]):
 z=51.59
 R('Dial surround',(x,163.72,z),(x,163.59,z),r*1.08,ink)
 R('Selector',(x,163.58,z),(x,162.66,z),r*.854,white,.074,r*.73)
 B('Raised grip',x-.154,x+.154,162.35,162.78,z-.64*r,z+.68*r,'Satin',.075)
 label(txt,x,-163.68,53.64,.389,ink,False)
 for j in range(11):
  t=(j-5)*.436
  xx=x+sin(t)*r*1.21;zz=z+cos(t)*r*1.21
  R('Cycle mark',(xx,163.79,zz),(xx,163.68,zz),.056,ink,.006)
for z in [31.46,32.05,32.64]:B('Specification',110.62,114.76,164.64,164.83,z,z+.13,ink)
for x in (111.5,114.1):U('Service hose',[(x,190,34),(x,187,40),(x,185,41),(108.4,184,41),(108.4,182,40)],.37,'Ring')
C('Exhaust duct',126.4,182.37,76.22,90,2.16,'Satin')
for j in range(21):circle('Duct spiral',126.4,-182.37,76.7+j*.61,2.17,.059,'Nickel')
powcam=view('16 | Powder room',(123.2,130.9,54),(80.57,159.5,44),16.5,-.084)
laundrycam=view('17 | Laundry',(82.1,136.4,54),(120,172.5,45),19,-.065)
views.extend([('Powder room',powcam,550,420),('Laundry',laundrycam,425,470)])
