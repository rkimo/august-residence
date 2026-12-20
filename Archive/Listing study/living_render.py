def empty():
 for c in a.COLS:
  if c.startswith('Option |'):a.col(c).hide_render=True
sc.camera=main
sc.cycles.samples=6
if 'finish' in sys.argv:
 sc.cycles.samples=32;sc.cycles.adaptive_threshold=.032
 sc.render.resolution_x=1350;sc.render.resolution_y=900
 sc.render.filepath='//renders/August - Living and dining.png'
 bpy.context.preferences.filepaths.save_version=0
 for screen in bpy.data.screens:
  for ar in screen.areas:
   if ar.type=='VIEW_3D':
    ar.spaces.active.region_3d.view_perspective='CAMERA'
    ar.spaces.active.overlay.show_overlays=False
    ar.spaces.active.shading.color_type='MATERIAL'
 for o in sc.objects:o.select_set(False)
 sc['Reference']='Modified one-bedroom plan. Optional listing furniture and photographic daylight background. Dimensions inferred.'
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'August Apartment.blend'))
 bpy.ops.render.render(write_still=True)
 sc.cycles.samples=25
 sc.camera=lounge;render('Sectional',880,880)
 sc.camera=dining;render('Dining',880,880)
 empty();sc.camera=main;render('Unfurnished',1152,768)
else:
 if 'empty' in sys.argv:empty()
 render('Lounge proof',600,400)
 if 'all' in sys.argv:
  sc.camera=lounge;render('Sofa proof',460,460)
  sc.camera=dining;render('Dining proof',470,470)
