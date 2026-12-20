from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'apartment.py').read_text().split('def setup_view')[0])
out=D/'Layout studies'/'Facing chairs'

group='Study | Dining'
grain('Flax',(510,510,510),[(.2,(.37,.285,.208)),(.48,(.63,.513,.393)),(.76,(.815,.73,.596))],.84,bump=.0015,detail=3)
grain('Toasted oak',(8,58,5),[(.2,(.129,.067,.032)),(.46,(.255,.133,.067)),(.76,(.348,.204,.103))],.43,bump=.0003)
mat('Olive',(.125,.166,.097),.39,.21)
mat('Feet',.029,.42)
oak='Toasted oak';olive='Olive'
def rotate_set(prev,x,v,deg):
 bpy.context.view_layer.update()
 t=Matrix.Translation(pos(P(x,v,0)))@Matrix.Rotation(radians(deg),4,'Z')
 for ob in set(sc.objects)-prev:ob.matrix_world=t@ob.matrix_world
def chair(x,v,deg):
 prev=set(sc.objects)
 for i in [-1,1]:
  for j in [-1,1]:R('Splayed leg',(i*8,j*8,0),(i*6.75,j*6.3,17),.56,oak,.06,.79)
  R('Back support',(i*6.8,6.4,16),(i*7,8.6,31),.64,oak)
 B('Chair seat',-8.25,8.25,-8.3,8.25,16.6,18,oak,.69)
 B('Seat pad',-7.9,7.9,-8,8,17.96,19.26,'Flax',.62)
 rings('Bent back',[[(j,-(9.3-j*j*.034+k),z) for k,z in [(-.52,25),(.52,25),(.52,31),(-.52,31)]] for j in range(-9,10)],oak,.31,smooth=False)
 rotate_set(prev,x,v,deg)
C('Bistro foot',294,91,0,.65,9.7,olive,.28)
C('Stem',294,91,.5,28.95,1.67,olive,.19)
C('Bistro top',294,91,28.68,29.66,13.78,olive,.42)
chair(302,69,160);chair(286,113,-20)
# A small open console at the entry end of the window
for z in (5,32.5):B('Coffee shelf',299,326,135,146.6,z,z+1.24,oak,.22)
for x in [300,325]:
 for v in (136,145.6):C('Console post',x,v,0,32.6,.55,olive)
group='Study | Cameras'
cam1=view('Wide from kitchen',(198,162,61),(247,54,37),16.8,-.04)
cam2=view('From dining window',(318,56,56),(210,55,35),19,-.045)
cam3=view('Bistro from hall',(170,111,56),(295,92,41),28,-.025)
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
def seat(x,v,edges):
 size=36.61 if edges else 27.95
 for i in (4,size-4):
  for j in (4,size-4):C('Recessed foot',x+i,v+j,.1,1.53,1.09,'Feet')
 l=x+.08;u=v+.08;w=h=size-.16
 for e in edges:
  if e in 'LR':
   block(l if e=='L' else l+w-8.52,u,8.52,h,1.05,24.15,3.47)
   w-=8.52
   if e=='L':l+=8.52
  else:
   block(l,u if e=='T' else u+h-8.52,w,8.52,1.05,24.15,3.47)
   h-=8.52
   if e=='T':u+=8.52
 block(l,u,w,h,1.05,15.25,3.82)
def furnish(k):
 if k=='A':
  seat(168,5,'LT');seat(168,41.61,'LB');seat(204.61,13.58,'')
 if k=='B':
  seat(168,5,'LT');seat(204.61,5,'RT');seat(176.58,41.61,'')
 if k=='C':
  seat(174,54,'BL');seat(210.61,54,'BR');seat(182.58,26.05,'')
 if k=='D':
  seat(168,5,'LT');seat(168,41.61,'LB');seat(204.61,5,'TR')
sc.view_settings.exposure=-1.94
sc.cycles.samples=9 if 'final' in sys.argv else 4
sc.cycles.adaptive_threshold=.045
bpy.context.preferences.filepaths.save_version=0
for k in "ABCD":
 if any(q in sys.argv for q in 'ABCD') and k not in sys.argv:continue
 group='Study | Sofa '+k
 old=set(sc.objects)
 furnish(k)
 for cam,side in [(cam1,'Kitchen'),(cam2,'Dining'),(cam3,'Bistro')]:
  if cam==cam3 and k!='A':continue
  if 'one' in sys.argv and cam==cam2:continue
  sc.camera=cam
  sc.render.resolution_x,sc.render.resolution_y=(1080,720) if 'final' in sys.argv else (504,336)
  sc.render.filepath=str(out/('%s - %s%s.png'%(k,side,'' if 'final' in sys.argv else ' proof')))
  if 'final' in sys.argv and cam==cam1:
   bpy.ops.wm.save_as_mainfile(filepath=str(out/('Orientation '+k+'.blend')))
  bpy.ops.render.render(write_still=True)
 for ob in set(sc.objects)-old:bpy.data.objects.remove(ob,do_unlink=True)
