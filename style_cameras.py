import bpy,ast,sys
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
root=D/'Layout studies'/'Styles'
src=(D/'style_studies.py').read_text()
angles=ast.literal_eval('['+src.split('for title,p,q,lens,shift in [')[1].split(']:')[0]+']')
def P(x,y,z):return Vector((x,-y,z))*.0254
for i in sys.argv[sys.argv.index('--')+1:]:
 path=root/f'Style {i}.blend'
 bpy.ops.wm.open_mainfile(filepath=str(path))
 sc=bpy.context.scene
 assert all(sc.objects.get(n) is not None for n in ['Microwave front','Bar carcass','Pedestal','Coffee maker','Continuous arm and back','Open end seat'])
 assert all(ob.active_material.name.startswith('Voile') for ob in sc.objects if ob.name.startswith('Open linen curtain'))
 assert len([ob for ob in sc.objects if ob.name.startswith('Open linen curtain')])==4
 assert len([ob for ob in sc.objects if ob.name.startswith('Library shelf')])==3
 if not bpy.data.collections.get('Interior views'):
  c=bpy.data.collections.new('Interior views');sc.collection.children.link(c)
  old=sc.camera
  for j,(title,p,q,lens,shift) in enumerate(angles):
   cam=bpy.data.objects.new('View '+str(j+1)+' | '+title,old.data.copy());c.objects.link(cam)
   cam.location=P(*p);cam.rotation_euler=(P(*q)-cam.location).to_track_quat('-Z','Y').to_euler()
   cam.data.lens=lens;cam.data.shift_y=shift
   cam['Suggested exposure']=sc.view_settings.exposure-(.36 if title=='Kitchen' else 0)
   if j==0:sc.camera=cam
  old.location=P(241,95,50);old.rotation_euler=(P(117,151,50)-old.location).to_track_quat('-Z','Y').to_euler()
  old.data.lens=26;old.data.shift_y=-.013
  for screen in bpy.data.screens:
   for a in screen.areas:
    if a.type=='VIEW_3D':
     a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False
     a.spaces.active.shading.color_type='MATERIAL'
  sc.render.filepath='//Previews/Interior '+i+'.png'
  bpy.context.preferences.filepaths.save_version=0
  bpy.ops.wm.save_as_mainfile(filepath=str(path))
 print('VERIFIED',path.name,len(bpy.data.collections['Interior views'].objects))
