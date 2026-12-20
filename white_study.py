from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'living_setup.py').read_text().split('shots=[')[0])
# In this design variant use the centre marker as the user's indicated hookup.
for ob in a.col('Layout L | Pendant').objects:
 ob.location+=Vector((-2.92,-8,0))*inch
for ob in sc.objects:
 if ob.name.startswith(('Sprinkler head','Sprinkler trim')) and abs(ob.location.x/inch-298.08)<.1 and abs(ob.location.y/inch+96)<.1:
  ob.hide_render=True; ob.hide_viewport=True
group='Study | Balcony corner'
# Close only the slot over the solid column. Keep the high dining window recess.
B('Bulkhead to column',309.95,313.25,-2.4,44.64,93.96,102,'Wall',.015)
C('Corner footprint',300.7,23,0,24,8.6,'Pale stone',.4)
C('Corner top',300.7,23,24,24.7,9,oak,.27)
shots=[('Corner',view('Column and bar',(194,141,55),(290,64,49),18,-.015)),('Room',view('Living layout',(175,131,59),(260,68,43),15.6,-.018))]
for o in list(sc.objects):
 g=o.users_collection[0].name
 if g in ['K | Millwork','K | Cold storage','K | Dishwasher','K | Electric range','K | Microwave'] or (g=='K | Four spot rail' and not o.name.startswith(('Escutcheon','Sprinkler'))):
  bpy.data.objects.remove(o,do_unlink=True)
 elif o.name.startswith(('Granite with sink','Corner slab','Drawer slab','Splash back','Splash return')):
  o.data.materials[0]=M['Matte white']
origin=a.to_bl(WALLS['powder right'][0]+WALLS['powder right'][2],WALLS['core wall (behind kitchen)'][1],0)
group='Study | White kitchen'
wht='Porcelain lacquer'
mat(wht,(.81,.805,.779),.36)
def slab(s,u,U,d,z,Z,n='Push front'):
 panel(s,'Shadow reveal',u,U,d-.77,d-.745,z-.05,Z+.05,'Ring',.01)
 panel(s,n,u+.083,U-.083,d-.73,d,z,Z,wht,.047)
for s,end0 in [(False,71),(True,64)]:
 panel(s,'Toe recess',.45,end0,1,21.3,0,4,wht)
 panel(s,'Base cabinet',.42,end0,.45,23.06,4,34.8,wht)
 for lo,hi,z0 in ([(.45,28,54),(28,52,68.55),(52,64,54)] if s else [(.45,end0,54)]):
  panel(s,'Wall unit',lo,hi,.45,11.48,z0,hall_z,wht)
 panel(s,'Blind filler',23.1,28,23.02,23.84,4,34.7,wht)
for i in range(4):slab(False,12.28+14.68*i,12.28+14.68*(i+1),12.27,54.07,hall_z-.1)
for lo,hi,h0 in [(12.28,28,54),(28,40,68.55),(40,52,68.55),(52,64,54)]:slab(True,lo,hi,12.27,h0+.07,hall_z-.1)
group='Study | Microwave hood'
panel(True,'Microwave housing',28.08,51.92,.42,14.22,56.15,68.48,'Inox',.14)
panel(True,'Microwave front',28.12,51.88,14.22,15.28,56.29,68.37,'Inox',.12)
panel(True,'Microwave border',29,47.48,15.28,15.34,57.38,67.22,'Obsidian',.12)
panel(True,'Microwave window',30.2,46.28,15.34,15.37,58.55,66.05,'Oven glass',.09)
panel(True,'Control seam',48.23,48.29,15.28,15.31,56.41,68.22,'Ring')
panel(True,'Microwave display',48.69,51.46,15.28,15.34,64.9,66.35,'Obsidian')
label('0:00',15.36,50.07,65.63,.54,'LED')
for z0 in (59,60.5,62,63.5):
 for yy in (49.5,50.6):rod('Touch key',(15.28,yy,z0),(15.32,yy,z0),.105,'Nickel')
for i in range(7):box('Extractor slot',3+i,3.24+i,30,50,56.08,56.17,'Ring')
group='Study | White kitchen'
slab(False,28,46,23.84,4,34.7,'Integrated dishwasher')
for xx in [46,58.5]:slab(False,xx,xx+12.5,23.84,4,34.7)
for z,Z in [(4,16),(16.13,26),(26.13,34.7)]:slab(True,52,64,23.84,z,Z)
box('End cheek',.4,23.85,63.99,64.12,.1,34.8,wht)
box('Fridge tower',71.04,95.93,.3,23.13,.05,hall_z-.02,wht)
for z,Z in [(4,30),(30.14,73.25),(73.4,hall_z-.1)]:slab(False,71,96,23.9,z,Z,'Panelled fridge tower')
box('White counter bridge',.4,24.87,27.98,52.01,34.81,36,'Matte white',.04)
slab(True,28,52,23.84,4,16.64)
panel(True,'Compact oven',28.1,51.9,23.07,23.85,16.8,34.71,'Obsidian',.13)
panel(True,'Oven glazing',30,50,23.846,23.9,18.6,29,'Oven glass',.07)
panel(True,'Recessed oven grip',28.6,51.4,23.86,23.93,30.08,30.65,'Ring')
label('12:00',23.92,40,32.6,.67,'LED')
box('Two zone induction',2.45,22.65,34,46,36,36.16,'Obsidian',.07)
for xx,rr in [(7.5,3.9),(16.25,3.26)]:circle('Induction zone',xx,40,36.17,rr,.024,'Satin')
for yy in [38,40,42]:cyl('Touch control',21.15,yy,36.16,36.18,.12,'Satin')
group='Study | White lighting'
box('White surface track',30,80,54.38,55.62,101.1,102,wht,.1)
box('Channel',30.2,79.8,54.79,55.21,101.05,101.13,'Nickel')
for xx,dx,dy in [(32,-.66,-.22),(48,.05,-.43),(61,-.38,-.36),(78,.4,.2)]:
 cyl('Pivot',xx,55,99.9,101.08,.29,wht)
 h=Vector((xx,55,100));direction=Vector((dx,dy,-1)).normalized()
 for lo,hi,r,m in [(0,4,.87,wht),(4,4.07,.71,'Ring'),(4.07,4.1,.61,'Milk glass')]:rod('Cylinder spot',h+direction*lo,h+direction*hi,r,m,.035)
area("Counter strip",(9,38,55.7),(6,38,36),2,21,7,(1,.92,.82))
for xx in (29,56):area('Task wash',(xx,9,53.7),(xx,6,36),24,2,6,(1,.91,.79))
shots=[('White',camera_at('White kitchen',(96,145,54),(48,22,56),20,-.012)),('Cook',camera_at('Built ins',(85,86,55),(19,36,47),26,-.04))]+shots+[('Bedroom',passagecam),('Hall',hallcheck)]
sc.view_settings.exposure=-2.08
final='finish' in sys.argv
sc.cycles.samples=7 if final else 3
sc.cycles.adaptive_threshold=.055
sc.cycles.max_bounces=5
bpy.context.preferences.filepaths.save_version=0
for side,cam in shots:
 if side in ('Room','Corner','Bedroom') or (not final and side=='Cook'):continue
 sc.view_settings.exposure=-2.68 if side in ("White","Cook") else -1.99
 if side=='Bedroom':sc.view_settings.exposure=-1.77
 sc.camera=cam
 sc.render.resolution_x,sc.render.resolution_y=(1050,700) if final else (510,340)
 sc.render.filepath=str((out if final else Path('/tmp'))/('Draft - '+side+'.png'))
 if final and side=='White':bpy.ops.wm.save_as_mainfile(filepath=str(out/'Layout L - white kitchen.blend'))
 bpy.ops.render.render(write_still=True)
