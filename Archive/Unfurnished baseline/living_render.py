sc.camera=main
sc.cycles.samples=6
if 'finish' in sys.argv:
 sc.cycles.samples=22;sc.cycles.adaptive_threshold=.032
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
 sc['Reference']='Modified one-bedroom plan. Unfurnished. Fixed finishes and fixtures only. Photographic daylight background. Dimensions inferred.'
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'August Living Study.blend'))
 bpy.ops.render.render(write_still=True)
 sc.cycles.samples=19
 sc.camera=lounge;render('Living room',880,880)
 sc.camera=dining;render('Dining',880,880)
 sc.camera=eye;sc.view_settings.exposure=-2.15;sc.view_settings.look='AgX - Medium High Contrast'
 render('Kitchen',810,1080)
else:
 render('Lounge proof',600,400)
 if 'all' in sys.argv:
  sc.camera=lounge;render('Living proof',460,460)
  sc.camera=dining;render('Dining proof',470,470)
