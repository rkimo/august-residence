# Overhead cutaway. Use the camera ray to remove ceilings without changing the saved room views.
over=a.camera('18 | Plan cutaway via script',pos((177,-135,631)),pos((177,-135,0)),ortho=431*inch)
def cutaway():
 sc.camera=over
 bpy.context.view_layer.update()
 for ob in list(sc.objects):
  if ob.type not in ('MESH','CURVE','FONT'):continue
  mm=[ob.matrix_world@Vector(p) for p in ob.bound_box]
  bottom=min(p.z for p in mm)/inch
  if bottom>78.7 or ob.name.startswith(('Ceiling','Bulkhead','Header','Smoke','Sprinkler','HVAC','Hood','Track head','Spot stem','Pivot light','Day view','Duct spiral','Exhaust duct','Air return','Grille wire','Louvre','Vertical wire','Wardrobe shelf.003','Opal glass','Sconce','Top tie','Angular','Monitor')):
   ob.hide_render=True
  if ob.name.startswith(('Back cabinet','Upper carcass','Over fridge','Corner closure','Dryer unit','Dryer hatch','Dryer seal','Sloping bulkhead','Control panel','Laundry spine','Coat closet')):
   ob.hide_render=False
  if ob.users_collection[0].name in ("P | Dryer and controls","P | Exposed services"):ob.hide_render=True
  if ob.users_collection[0].name=='K | Microwave' or (ob.users_collection[0].name=='K | Millwork' and bottom>50):ob.hide_render=True
  if ob.name.startswith(('Dryer unit','Dryer seal','Dryer hatch','Sloping bulkhead','Control panel','Raised grip','Dial surround','Selector','Cycle mark','Laundry spine','Recessed handle','Exhaust duct','Duct spiral','Handle.','Service hose')) and bottom>36:ob.hide_render=True
  if ob.name.startswith('Service hose') or (ob.type=='FONT' and bottom>40):ob.hide_render=True
  if ob.name.startswith('Wall -') and ob.type=='MESH':ob.location.z+=.005*inch*list(a.col('Shell').objects).index(ob)
 sc.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.836,.813,.778,1)
 sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=1.31
 sc.view_settings.exposure=-1.39
 sc.view_settings.look='AgX - Medium High Contrast'
 sc.render.film_transparent=True
 for ob in sc.objects:
  if ob.type=='LIGHT':ob.data.energy*=.23
 area('Overview softbox',(46,54,352),(144,-136,0),289,213,835,(1,.94,.873))
 box('Backdrop',-601,882,-834,814,-14,-13.7,'Matte white')
