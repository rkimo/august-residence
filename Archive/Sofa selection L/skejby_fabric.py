# Shared by the modular comparison and the two JYSK/Jonathan views.
# The central fabric sample in 13-skejby-corner-module-sofa-03.jpg averages
# sRGB 202/190/180. Simulate its weave in world units to avoid repeating folds.
fabric='SKEJBY | warm greige weave'
bs=grain(fabric,(360,360,360),[(.24,(.244,.196,.165)),(.5,(.452,.374,.313)),(.77,(.727,.634,.554))],.81,bump=.00083,detail=2,dist=.32)
bs.inputs['Sheen Weight'].default_value=.21
mat('Stitched edge',(.351,.282,.236),.92)
def contour(points,z,place):
 out=[]
 for j,(u,v,r) in enumerate(points):
  def edge(i):
   x,y,_=points[i%len(points)]
   f=min(.492,r/math.hypot(x-u,y-v))
   return (u+(x-u)*f,v+(y-v)*f)
  a,b=edge(j-1),edge(j+1)
  for i in range(9):
   t=i/8;s=1-t
   out.append(place(s*s*a[0]+2*t*s*u+t*t*b[0],s*s*a[1]+2*t*s*v+t*t*b[1],z))
 return out
def upholstered(name,rows,seam):
 ob=rings(name,rows,fabric)
 for f in ob.data.polygons:
  if len(f.vertices)>4:f.use_smooth=False
 tube('Fine upholstery seam',rows[seam],.028,'Stitched edge',True)
def furniture(x,v,edges,chaise=False):
 open_end=edges=="T"
 w=92/2.54 if chaise or open_end else (93 if edges else 71)/2.54
 length=155/2.54 if chaise else 122/2.54 if open_end else w
 def place(u,t,z):
  return P(x+(length-u if 'R' in edges else u),v+(w-t if 'B' in edges else t),z)
 for a1 in [3.18,length-3.18]:
  for b1 in [3.18,w-3.18]:
   C('Inset foot',x+a1,v+b1,.03,1.27,1.06,'Feet')
 arm=8.53
 # Estimate open-end back length from the front product view.
 stop=71/2.54 if open_end else 36.28
 if edges:
  def wrap(z,d):
   # One closed, L-shaped shell. The inner bend continues into the arm.
   u=36.56-d*.65;t=w-d*.62;inside=arm-d
   r=max(.08,2.45-d*.41)
   if open_end:
    u=stop+.25-d*.65
    return contour([(d,d,r),(u,d,r),(u,inside,r),(d,inside,r)],z,place)
   return contour([(d,d,r+1),(u,d,r),(u,inside,r),(inside,inside,1.6+d*.65),(inside,t,r),(d,t,r)],z,place)
  profile=[(1,.93),(1.12,.58),(1.46,.35),(2.4,.21),(5,.11),(10,.065),(15,.025),(19,.03),(21.8,.20),(22.85,.31),(23.37,.46),(23.45,.51),(23.51,.48),(23.9,.69),(24.36,1.14),(24.74,1.82),(25.04,2.82),(25.17,3.74),(25.19,4.22)]
  upholstered('Open end back' if open_end else 'Continuous arm and back',[wrap(z,d) for z,d in profile],11)
 def cushion(z,d):
  l=arm-.5 if edges and not open_end else .065
  top=arm-.55 if edges else .065
  X=length-.055;V=w-.055
  # Domed seat. The chaise has a single upholstered nose extending beyond the arm.
  if (chaise or open_end) and z<=14.5:
   pts=[(l+d*.3,top+d*.3,1),(stop,top+d*.3,1.1),(stop,d+.08,1),(X-d,d+.08,2.5),(X-d,V-d,2.5),(l+d*.3,V-d,1.45)]
  elif chaise or open_end:
   a1=l+d;b1=.08+d;u=X-d;t=V-d
   q=max(.07,(top-.08)*max(0,1-d/5.5))
   m=stop+(d*.25)
   pts=[(a1,b1+q,1.4),(m,b1+q,1.1),(m,b1,1),(u,b1,2.5),(u,t,2.5),(a1,t,1.5)]
  else:
   pts=[(l+d,top+d,1.6),(X-d,top+d,1.9),(X-d,V-d,2.45),(l+d,V-d,1.9)]
  return contour(pts,z,place)
 profile=[(1.02,.77),(1.17,.38),(1.51,.21),(2.6,.13),(6,.046),(10,.015),(12,.07),(12.83,.17),(13.17,.25),(13.24,.32),(13.3,.29),(13.72,.43),(14.16,.74),(14.48,1.18),(14.79,1.82),(15.17,2.9),(15.6,4.74),(16,7.5),(16.26,10.4),(16.33,12.2)]
 upholstered('Open end seat' if open_end else 'Continuous chaise seat' if chaise else 'Crowned seat',[cushion(z,d) for z,d in profile],9)
def seat(x,v,edges):furniture(x,v,edges)
