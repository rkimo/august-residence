# Soft staggered woven yarns. Use a packed tile to keep the .blend portable.
fabric='SKEJBY | oatmeal weave'
def skejby_weave():
 import numpy as np
 rng=np.random.default_rng(1720)
 n=768
 y,x=np.mgrid[0:n,0:n]/n
 def jitter(k):
  a=rng.normal(size=(k,k))
  u,v=x*k,y*k
  i,j=u.astype(int),v.astype(int)
  u-=i;v-=j
  return sum(a[(j+b)%k,(i+c)%k]*(u if c else 1-u)*(v if b else 1-v) for b in range(2) for c in range(2))
 u=x*68+.11*jitter(16)+.035*jitter(85)
 v=y*64+.10*jitter(14)+.04*jitter(78)
 row=np.floor(v)
 u+=row*.5
 yarn=rng.normal(size=(64,68))[row.astype(int)%64,np.floor(u).astype(int)%68]
 du=(u%1-.5)*2;dv=(v%1-.5)*2
 h=np.sqrt(np.clip(1-(du+.14*dv)**2*.94-dv**2*.72,0,1))
 f=np.clip(.16+.56*h+.065*yarn+.036*jitter(12)+.06*rng.normal(size=x.shape)+.035*np.cos(du*10+dv*4),0,1)
 tile=bpy.data.images.new('SKEJBY • 12 cm weave',width=n,height=n,alpha=False)
 tile.colorspace_settings.name='Non-Color'
 tile.pixels.foreach_set(np.stack((f,f,f,np.ones_like(f)),axis=2).astype('f').ravel())
 tile.update();tile.pack()
 b=mat(fabric,(.46,.39,.32),.85)
 b.inputs['Sheen Weight'].default_value=.112
 t=M[fabric].node_tree
 def node(kind,x,y):
  o=t.nodes.new('ShaderNode'+kind);o.location=(x,y);return o
 def wire(a,i,b,j):t.links.new(a.outputs[i],b.inputs[j])
 g=node('TexCoord',-1310,320)
 s=node('VectorMath',-1100,320);s.operation='SCALE';s.inputs['Scale'].default_value=1/.12
 wire(g,'Object',s,0)
 tex=node('TexImage',-870,320);tex.image=tile;tex.projection='BOX';tex.projection_blend=.32
 wire(s,0,tex,0)
 ramp=node('ValToRGB',-525,390)
 for e,p,c in zip(ramp.color_ramp.elements,(.09,.91),((.142,.107,.079),(.658,.555,.468))):
  e.position=p;e.color=(*c,1)
 wire(tex,0,ramp,0);wire(ramp,0,b,'Base Color')
 bump=node('Bump',-410,30);bump.inputs['Distance'].default_value=.00054;bump.inputs['Strength'].default_value=.55
 wire(tex,0,bump,'Height');wire(bump,0,b,'Normal')
skejby_weave()
mat('Stitched edge',(.412,.342,.27),.93)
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
 tube('Fine upholstery seam',rows[seam],.044,'Stitched edge',True)
def furniture(x,v,edges,chaise=False):
 open_end=edges=="T"
 w=92/2.54 if chaise or open_end else (93 if edges else 71)/2.54
 length=155/2.54 if chaise else 122/2.54 if open_end else w
 def place(u,t,z):
  return P(x+(length-u if 'R' in edges else u),v+(w-t if 'B' in edges else t),z)
 for a1 in [3.0,length-3.0]:
  for b1 in [3.0,w-3.0]:
   C('Inset foot',x+a1,v+b1,.01,1.03,1.08,'Feet')
 arm=8.53
 # Estimate open-end back length from the front product view.
 stop=71/2.54 if open_end else 36.28
 if edges:
  def wrap(z,d):
   # One closed, L-shaped shell. The inner bend continues into the arm.
   u=36.56-d*.65;t=w-d*.62;inside=arm-d+.55*math.exp(-((z-19)/3.15)**2)
   r=max(.08,2.05-d*.41)
   if open_end:
    u=stop+.25-d*.65
    return contour([(d,d,r),(u,d,r),(u,inside,r),(d,inside,r)],z,place)
   return contour([(d,d,r+1),(u,d,r),(u,inside,r),(inside,inside,1.6+d*.65),(inside,t,r),(d,t,r)],z,place)
  profile=[(.79,1.05),(.85,.74),(1.16,.48),(2.35,.3),(5,.145),(10,.053),(15,.018),(19,.03),(21.8,.14),(23.28,.31),(23.47,.38),(23.55,.43),(23.60,.39),(23.98,.59),(24.4,1.06),(24.8,1.81),(25.06,2.86),(25.17,3.74),(25.19,4.22)]
  upholstered('Open end back' if open_end else 'Continuous arm and back',[wrap(z,d) for z,d in profile],11)
 def cushion(z,d):
  l=arm-.5 if edges and not open_end else .065
  top=arm-.55 if edges else .065
  X=length-.055;V=w-.055
  # Domed seat. The chaise has a single upholstered nose extending beyond the arm.
  if (chaise or open_end) and d<=1.27:
   pts=[(l+d*.3,top+d*.3,1),(stop,top+d*.3,1.1),(stop,d+.08,1),(X-d,d+.08,1.8),(X-d,V-d,1.7),(l+d*.3,V-d,1.45)]
  elif chaise or open_end:
   a1=l+d;b1=.08+d;u=X-d;t=V-d
   q=max(.07,(top-.08)*max(0,1-d/5.5))
   m=stop+(d*.25)
   pts=[(a1,b1+q,1.4),(m,b1+q,1.1),(m,b1,1),(u,b1,2.5),(u,t,1.7),(a1,t,1.5)]
  else:
   pts=[(l+d,top+d,1.6),(X-d,top+d,1.9),(X-d,V-d,1.55),(l+d,V-d,1.9)]
  return contour(pts,z,place)
 profile=[(.79,.68),(.87,.34),(1.12,.18),(2.6,.10),(6,.035),(9,.01),(11,.06),(12.23,.14),(12.48,.19),(12.54,.23),(12.59,.20),(12.92,.32),(13.42,.69),(13.82,1.26),(14.19,2.07),(14.51,3.2),(14.88,5.1),(15.14,7.5),(15.3,10.4),(15.35,12.2)]
 if open_end or chaise:profile=[(z+.4*max(0,(z-1)/14.35),d) for z,d in profile]
 upholstered('Open end seat' if open_end else 'Continuous chaise seat' if chaise else 'Crowned seat',[cushion(z,d) for z,d in profile],9)
def seat(x,v,edges):furniture(x,v,edges)
