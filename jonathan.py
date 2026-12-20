from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'sofa_studies.py').read_text().split("exec((D/'skejby_fabric.py')")[0])
def block(x,v,w,h,z,t,r):
 rows=[]
 for dz,inset in [(0,.99),(.11,.64),(.36,.32),(.7,.12),(1.25,.035)]:
  rows.append(rect(x+w/2,-v-h/2,w-2*inset,h-2*inset,z+dz,r-inset*.59))
 rows.append(rect(x+w/2,-v-h/2,w,h,z+t*.54,r))
 for dz,inset in [(1.85,.1),(1,.29),(.45,.68),(.15,1.23),(.02,2.05),(0,2.45)]:
  rows.append(rect(x+w/2,-v-h/2,w-2*inset,h-2*inset,z+t-dz,max(1,r-inset*.65)))
 ob=rings('Rounded upholstery',rows,'Flax')
 for f in ob.data.polygons:
  if len(f.vertices)>4:f.use_smooth=False
out=D/'Layout studies'/'Jonathan'
grain('Lichen',(420,420,420),[(.21,(.115,.102,.066)),(.49,(.283,.254,.171)),(.76,(.484,.442,.322))],.84,bump=.0013,detail=3)
mat('Welt',(.207,.181,.12),.9)
def pad(x,v,w,h,z,H,r=1.65):
 block(x+.055,v+.055,w-.11,h-.11,z,H-z,r)
 ob=list(a.col(group).objects)[-1]
 ob.data.materials[0]=M['Lichen']
 tube('Tailored seam',rect(x+w/2,-v-h/2,w-.48,h-.48,H-1.55,r-.14),.055,'Welt',True)
def feet(x,v,w,h):
 for u in (x+3,x+w-3):
  for t in (v+3,v+h-3):C('Recessed foot',u,t,0,1.1,1,'Feet')
# local coordinates increase along the run and toward the seat front
def unit(x,v,width,arm='',chaise='',wall=False):
 before=set(sc.objects)
 feet(0,0,width,39.4)
 l=10.3 if arm=='left' else 0
 r=width-(10.3 if arm=='right' else 0)
 if arm:pad(0 if l else r,0,10.3,39.4,1,21.9)
 pad(l,0,r-l,39.4,1,16.1)

 if chaise:
  start=0 if chaise=='right' else 34.6

 pad(l+(20.1 if chaise=='right' else 0),0,34.6,14.6,15.94,27.6)
 rotate_set(before,x,v+width if wall else v,90 if wall else 0)
def corner(x,v):
 feet(x,v,39.4,39.4)
 pad(x,v,39.4,39.4,1,16.1)

 pad(x,v,39.4,15.8,15.94,27.6)
 pad(x,v+15.8,15.8,23.6,15.94,27.6)
def puff(x,v):
 feet(x,v,36.6,30.7)
 pad(x,v,36.6,30.7,1,15,2)
def arrange(k):
 x=167.5;v=4
 if k=='H':
  corner(x,v)
  unit(x+39.4,v,54.7,chaise='left')
  unit(x,v+39.4,44.9,arm='left',wall=True)
 if k in 'AE':
  unit(x,v,44.9,'right',wall=True)
  unit(x,v+44.9,54.7 if k=='A' else 34.6,chaise='right' if k=='A' else '',wall=True)
  puff(215,30)
 if k in 'BF':
  unit(x,v,44.9,'left')
  unit(x+44.9,v,54.7 if k=='B' else 34.6,chaise='left' if k=='B' else '')
  puff(194,52)
 if k in 'CDG':
  corner(x,v)
  unit(x+39.4,v,54.7 if k in 'CG' else 34.6,chaise='left' if k in 'CG' else '')
  unit(x,v+39.4,34.6 if k=='C' else 54.7,chaise='right' if k in 'DG' else '',wall=True)
cam1=view('Jonathan from kitchen',(208,162,62),(245,54,34),16.6,-.045)
sc.view_settings.exposure=-1.94
sc.cycles.samples=10 if 'final' in sys.argv else 4
sc.cycles.adaptive_threshold=.045
bpy.context.preferences.filepaths.save_version=0
for k in 'ABCDEFGH':
 if any(u in sys.argv for u in 'ABCDEFGH') and k not in sys.argv:continue
 group='Jonathan | '+k
 prev=set(sc.objects)
 arrange(k)
 for cam,side in [(cam1,'Kitchen'),(cam2,'Dining')]:
  if 'one' in sys.argv and cam==cam2:continue
  sc.camera=cam
  sc.render.resolution_x,sc.render.resolution_y=(1008,672) if 'final' in sys.argv else (504,336)
  sc.render.filepath=str(out/('%s - %s%s.png'%(k,side,'' if 'final' in sys.argv else ' proof')))
  if 'final' in sys.argv and cam==cam1:bpy.ops.wm.save_as_mainfile(filepath=str(out/('Jonathan '+k+'.blend')))
  bpy.ops.render.render(write_still=True)
 for o in set(sc.objects)-prev:bpy.data.objects.remove(o,do_unlink=True)
