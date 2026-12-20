from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'sofa_studies.py').read_text().split('def furnish(')[0])
out=D/'Layout studies'/'Jonathan'
cam1=view('Matched kitchen angle',(208,162,62),(245,54,34),16.6,-.045)
detail=view('SKEJBY arm detail',(259,111,41),(189,54,16),38,-.015)
sc.view_settings.exposure=-1.94
sc.cycles.samples=14 if 'final' in sys.argv else 5
sc.cycles.adaptive_threshold=.04
bpy.context.preferences.filepaths.save_version=0
for k in 'LJI':
 if any(c in sys.argv for c in 'LJI') and k not in sys.argv:continue
 prev=set(sc.objects)
 group='Study | SKEJBY '+k
 x,v=167.5,4
 furniture(x,v,'LT',k=='J')
 seat(x,v+(92 if k=='J' else 93)/2.54,'LB')
 if k=='L':seat(x+93/2.54,v,'T')
 if k=='I':seat(x+93/2.54,v+22/2.54,'')
 join=view('Window join',(267,109,54),(219,24,14),33,-.02) if k=='L' else detail
 for cam,side in [(cam1,'Kitchen'),(cam2,'Dining'),(join,'Detail')]:
  sc.camera=cam
  sc.render.resolution_x,sc.render.resolution_y=(1152,768) if 'final' in sys.argv else (600,400)
  sc.render.filepath=str((out if 'final' in sys.argv else Path('/tmp'))/(k+' - '+side+'.png'))
  if 'final' in sys.argv and cam==cam1:bpy.ops.wm.save_as_mainfile(filepath=str(out/('SKEJBY '+k+'.blend')))
  bpy.ops.render.render(write_still=True)
 for o in set(sc.objects)-prev:bpy.data.objects.remove(o,do_unlink=True)
