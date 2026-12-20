"""Working 9 ft option. Run with Blender -b -P ceiling_review.py."""
from pathlib import Path
import sys
sys.argv.append('height-study')
D=Path(__file__).resolve().parent
exec((D/'white_study.py').read_text().split('for side,cam in shots:')[0])
out=out/'Height study'
out.mkdir(exist_ok=True)
bpy.context.view_layer.update()
trim=('Bedroom header','Door casing','Lintel trim','Raised trim','Open bedroom door','Powder lintel','Open powder leaf','Casing','Jamb','Outer bead','Head trim','Bath door open','Header 4','Bypass panel','Slider stile','Interlock seal','Valance','Closet jamb','Jamb cap','Closet header')
soffits=('Bulkhead - closet hall','Bulkhead - passage entrance','Bedroom perimeter soffit','Valance return','Closet header')
for ob in list(sc.objects):
 n=ob.name
 if ob.type not in ('MESH','CURVE') or n.startswith('Day view'):continue
 matw=ob.matrix_world
 center=matw@Vector(tuple(sum(p[i] for p in ob.bound_box)/8 for i in range(3)))/inch
 x,y,z=center.x,-center.y,center.z
 if n.startswith(('Cylinder spot','Pivot','White surface track','Channel','Escutcheon','Sprinkler')) and ob.users_collection[0].name=='Study | White lighting':
  ob.location.z+=6*inch
  continue
 if n.startswith(('Sprinkler','Recessed trim','Reflector','Diffuser')) and ((x<35 and 10<y<137) or (x<64 and 145<y<206)) and 86<z<97:
  ob.location.z-=2*inch
  continue
 if n.startswith(('Register flange','Air return','Blade','Grille wire','Louvre','Grille','Duct')) and z<100:continue
 if ob.type!='MESH':continue
 if ob.data.users>1:ob.data=ob.data.copy()
 inv=matw.inverted().to_3x3()
 if max((matw@Vector(p)).z for p in ob.bound_box)<inch*76:continue
 for vert in ob.data.vertices:
  h=(matw@vert.co).z/inch
  dz=0
  if n.startswith('Open linen curtain'):dz=6*max(0,(h-.6)/100.15)
  elif h>=98.95:dz=6
  elif n.startswith(trim) and 77<h<85 and x<155:dz=4
  elif n.startswith(soffits) and abs(h-90)<.1:dz=-2
  if dz:vert.co+=inv@Vector((0,0,dz*inch))
 ob.data.update()
sc['Height assumptions']='9 ft main, 88 inch kitchen and door passages, 84 inch bedroom, powder and bath doors. Photo estimates only.'
sc.cycles.samples=6
sc.cycles.max_bounces=5
sc.render.resolution_x,sc.render.resolution_y=960,640
for name,camera,exp in [('Hall',hallcheck,-2.55),('Bedroom',passagecam,-1.77),('Passage',hallcam,-1.77),('Kitchen',shots[0][1],-2.68),('Living',shots[3][1],-1.99)]:
 sc.camera=camera
 sc.view_settings.exposure=exp
 if name=='Passage':sc.render.resolution_x,sc.render.resolution_y=540,720
 else:sc.render.resolution_x,sc.render.resolution_y=960,640
 sc.render.filepath=str(out/(name+' - 9ft.png'))
 if name=='Hall':bpy.ops.wm.save_as_mainfile(filepath=str(out/'Layout L - 9ft.blend'))
 bpy.ops.render.render(write_still=True)
