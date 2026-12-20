from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'sofa_studies.py').read_text().split('def furnish(')[0])
out=D/'Layout studies'/'Jonathan'
cam1=view('Matched kitchen angle',(208,162,62),(245,54,34),16.6,-.045)
group='Study | SKEJBY corner chaise'
x,v=167.5,4
width=92/2.54
depth=155/2.54
for i in [4,depth-4]:
 for j in [4,width-4]:C('Chaise foot',x+i,v+j,.1,1.53,1.09,'Feet')
block(x+.08,v+.08,8.52,width-.16,1.05,24.15,3.47)
block(x+8.6,v+.08,depth-8.68,width-.16,1.05,15.25,3.82)
block(x+8.6,v+.08,28,8.52,15.55,9.65,3.47)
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
