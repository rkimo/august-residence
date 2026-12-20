from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'sofa_studies.py').read_text().split('def furnish(')[0])
out=D/'Layout studies'/'Jonathan'
cam1=view('Matched kitchen angle',(208,162,62),(245,54,34),16.6,-.045)
group='Study | SKEJBY corner chaise'
x,v=167.5,4
width=92/2.54
depth=155/2.54
furniture(x,v,'LT',chaise=True)
group='Study | SKEJBY corner seat'
seat(x,v+width,'LB')
sc.view_settings.exposure=-1.94
sc.cycles.samples=12
sc.cycles.adaptive_threshold=.045
bpy.context.preferences.filepaths.save_version=0
for cam,side in [(cam1,'Kitchen'),(cam2,'Dining')]:
 sc.camera=cam
 sc.render.resolution_x,sc.render.resolution_y=1008,672
 sc.render.filepath=str(out/('J - '+side+'.png'))
 if cam==cam1:bpy.ops.wm.save_as_mainfile(filepath=str(out/'SKEJBY J.blend'))
 bpy.ops.render.render(write_still=True)
