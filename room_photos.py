import bpy,sys
from pathlib import Path
from mathutils import Vector
folder=Path(__file__).resolve().parent/'Layout studies'/'Jonathan'/'Height study'
bpy.ops.wm.open_mainfile(filepath=str(folder/'Layout L - 9ft.blend'))
sc=bpy.context.scene
done='finish' in sys.argv
sc.cycles.samples=12 if done else 3
sc.cycles.adaptive_threshold=.035 if done else .08
sc.render.resolution_x,sc.render.resolution_y=(1296,864) if done else (480,320)
sc.render.use_persistent_data=True
def pt(x,y,z):return Vector((x,-y,z))*.0254
for name,p,q,lens,ex,shift in [
 ('From the kitchen',(209,164,56),(244,47,56),16.8,-2.28,-.117),
 ('From the balcony',(273,15,53),(207,129,53),18.8,-2.58,-.073),
 ('Sofa',(278,105,47),(209,43,47),21.5,-2.27,-.158),
 ('Kitchen',(102+142.32,63,53),(189,171,53),18.8,-2.77,.014),
 ('Bistro',(190,76,49),(300,97,49),22,-2.16,-.018)]:
 if 'pick' in sys.argv and name not in sys.argv:continue
 c=sc.camera;c.location=pt(*p);c.rotation_euler=(pt(*q)-c.location).to_track_quat('-Z','Y').to_euler()
 c.data.lens=lens;c.data.shift_y=shift
 sc.view_settings.exposure=ex
 sc.render.filepath=str((folder/'Room views' if done else Path('/tmp'))/(name+'.png'))
 bpy.ops.render.render(write_still=True)
