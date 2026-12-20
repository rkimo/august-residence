"""Plan based combined interior. Run in Blender background with -- finish.
Coordinates in inches from inside bedroom partition at north window. +Y is outside.
"""
from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'bathroom.py').read_text().split("if 'white' in sys.argv:")[0])
stripped()
wall=WALLS['bedroom right (new)']
base=wall[0]+max(wall[2],.2)
origin=a.to_bl(base,0,0)
east=(27.3-base)*12
end=(a.SLIDER[1]-base)*12
joint=(a.SLIDER[0]-base)*12
edge=(WALLS['column top-right'][0]-base)*12
far=WALLS['column top-right'][3]*12+WALLS['column top-right'][1]*12
near=WALLS['coat closet'][1]*12
ledge=a.H['bulkhead_high']*12
for ob in list(sc.objects):
 if ob.name.startswith(('Bulkhead - dining nook','Sprinkler 4 ','Glass N4','Mullion N 13.84','Mullion N 18.3','Glass E1','Glass E2','Mullion E 3.7','Mullion E 7.95','Mullion E 12.25','Window sill E1','Window sill E2','Window head E1','Window head E2','Slider','HVAC grille - living','HVAC grille - dining','Railing','Balcony slab','Balcony ceiling','Window sill N','Window head N')):
  bpy.data.objects.remove(ob,do_unlink=True)
# Keep the original bedroom sill and head
for z,Z in [(0,3),(99,102)]:box('Bedroom glazing trim',-166,0,.55,4.8,z,Z,'Aluminum')
mat('Pearl aluminium',(.624,.64,.65),.32,.41)
mat('Rail charcoal',(.043,.055,.062),.29,.62)
mat('Seal',(.029,.03,.032),.49)
mat('Trim white',(.83,.829,.796),.335)
mat('Vent dark',.055,.6)
mat('Matte white',(.815,.807,.775),.81)
grain('Weathered slab',(27,27,24),[(.22,(.281,.25,.2)),(.45,(.469,.437,.4)),(.71,(.59,.566,.527))],.84,bump=.0012,detail=6)
for n,colr,r in [('Low iron',(.963,.976,.99,1),.058),('Mint safety glass',(.62,.829,.831,1),.069)]:
 m=mat(n,colr[:3],.16,.4)
 tree=M[n].node_tree
 tr=tree.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=colr
 mix=tree.nodes.new('ShaderNodeMixShader')
 mix.inputs[0].default_value=r
 tree.links.new(tr.outputs[0],mix.inputs[1]);tree.links.new(m.outputs[0],mix.inputs[2]);tree.links.new(mix.outputs[0],tree.nodes['Material Output'].inputs[0])
group='L | Window wall'
alu='Pearl aluminium';seal='Seal';white='Trim white'
def window(n,u,U,d,D,z,Z,ma=alu,b=.045):
 return box(n,d+east,D+east,-U,-u,z,Z,ma,b) if E else box(n,u,U,d,D,z,Z,ma,b)
def pane(l,r,b,t,d,sash):
 window('Window pane',l,r,d,d+.12,b,t,'Low iron',0)
 for x in (l,r-sash):
  window('Glazing bead',x-.15,x+sash+.15,d-.27,d+.29,b,t,seal)
  window('Frame upright',x,x+sash,d-1,d+.97,b,t)
 for z in (b,t-sash):
  window('Glazing bead',l+sash,r-sash,d-.27,d+.29,z-.15,z+sash+.15,seal)
  window('Frame rail',l+sash,r-sash,d-1,d+.97,z,z+sash)
for E,start,split,finish,h in [(False,0,joint,end,102),(True,far,7.95*12,near,102)]:
 window('Window base',start,finish,-.81,4.75,0,3)
 window('Upper channel',start,finish,-.8,4.75,h-2,h)
 for x in (start,split-1,finish-2):
  window('Aluminium jamb',x,x+2,-.8,4.73,3,h-2)
 for x,X in [(start+1,split),(split,finish-1)]:
  pane(x,X,86,h-1,2.2,1.065)
  window('Transom',x,X,-.08,4.42,84.9,86.55)
 if E:
  for x,X in [(start+1,split),(split,finish-1)]:pane(x,X,2.9,85,2.27,1.12)
 else:
  pane(1,split,3,32.55,2,1.66);pane(1,split,32.55,85.6,2,1.19)
  window('Awning sash',1,split,-.2,4.4,32.1,33.8)
  window('Awning catch',23,29,-1,.21,31.8,32.55,'Nickel')
  mid=(split+finish)*.5
  pane(split,mid+1.11,3.06,85.1,3.3,1.88);pane(mid-1.11,finish-1,3.08,85.1,.72,2.1)
  for d in (-.55,1.83,4.23):window('Patio track',split,finish,d,d+.31,2.97,3.53,'Satin')
  window('Lock plate',finish-4.3,finish-2.4,-.65,-.26,35,46,'Nickel')
  for z in (36.6,44.4):rod('Pull spacer',(finish-3.32,-.61,z),(finish-3.32,-2.79,z),.32,alu)
  cyl('Sliding door pull',finish-3.32,-2.74,36.44,44.6,.42,alu,.14)
group='L | Balcony'
rail='Rail charcoal'
west=(a.BALCONY[0][0]-base)*12
R=(a.BALCONY[0][2]-base)*12
Y=-a.BALCONY[0][1]*12
for z,Z in [(-10.3,-3),(102,109)]:
 box('North slab',west,R,4.75,Y,z,Z,'Weathered slab',.13)
 box('East slab',east+4.38,R,-360,4.75,z,Z,'Weathered slab',.13)
# Full height glazing continues either side of the corner column
box('Column cladding',edge,east+4.4,.01,4.8,-3,102,'Rail charcoal')
box('Column return',east,east+4.4,-far,1,-3,102,'Rail charcoal')
for E,start,finish,d in [(False,west+2,R-1.65,Y-1.65),(True,-Y+1.65,357,R-east-1.65)]:
 count=round((finish-start)/44)
 for j in range(count+1):
  u=start+(finish-start)*j/count
  window('Post base',u-2.02,u+2.02,d-2,d+2,-3,-2.49,rail)
  window('Rail post',u-.86,u+.86,d-.91,d+.91,-2.6,39.2,rail)
  if j<count:window('Balustrade',u+.85,u+(finish-start)/count-.85,d-.12,d+.14,1,37.9,'Mint safety glass',0)
 window('Lower shoe',start,finish,d-.63,d+.63,.12,1.56,rail)
 window('Rounded cap',start,finish,d-1.4,d+1.4,37.82,39.95,rail,.79)
group='L | Trim'
for x,X,y,Y in [(0,.515,-86.8,0),(end,edge,-.51,0),(edge-.52,edge,-far,0),(edge,east,-far-.52,-far),(120.95,east,-near,-near+.52),(120.34,120.95,-202,-near)]:
 box('Painted baseboard',x,X,y,Y,.01,3.36,white,.052)
 box('Pencil edge',x,X,y,Y,3.36,3.58,white,.063)
for x,y,z,w,h,side in [(121.91,-22,97.82,15.7,5.21,0),(141,-147.4,81,15.2,6.52,1)]:
 def vent(n,u,U,d,D,v,V,m):
  return box(n,x+u,x+U,y+d,y+D,z+v,z+V,m) if side else box(n,x-D,x-d,y+u,y+U,z+v,z+V,m)
 vent('Register flange',-w/2,w/2,-.19,.17,-h/2,h/2,white)
 vent('Air return',-w/2+.53,w/2-.53,.17,.23,-h/2+.51,h/2-.51,'Vent dark')
 for i in range(8):
  zz=-h/2+.63+i*(h-1.37)/7
  vent('Blade',-w/2+.54,w/2-.54,.21,.32,zz,zz+.079,alu)
 for i in range(18):
  s=-w/2+.6+i*(w-1.27)/17
  vent('Grille wire',s,s+.04,.23,.31,-h/2+.52,h/2-.54,alu)
for x,y,z in [(137,-near,45),(149,-near,13),(132,-.02,13),(141,-.02,13)]:
 box('Wall plate',x-1.38,x+1.38,y-.14,y+.22,z-2.24,z+2.24,white)
 box('Rocker',x-.7,x+.7,y-.27,y+.33,z-1.32,z+1.32,'Ceramic')
for y in (-22,-69):
 box('Receptacle',0,.26,y-1.36,y+1.36,10.87,15.19,white)
 for z in [12.3,13.87]:
  box('Outlet',.26,.33,y-.65,y+.65,z-.66,z+.66,'Ceramic')
  for d in [-.25,.25]:box('Slot',.32,.36,y+d-.04,y+d+.04,z,z+.26,seal)
# Dropped band above the dining nook stops short of the window.
box('Bulkhead - dining band',288-base*12,310-base*12,-near,2.4,ledge,102,'Wall',.035)
cyl('Sprinkler trim',132,-96,ledge-.25,ledge,1.55,white)
cyl('Sprinkler head',132,-96,ledge-1.63,ledge-.25,.39,'Nickel')
for y in [-72,-122]:
 cyl('Recessed trim',132,y,ledge-.23,ledge+.03,2.58,white)
 cyl('Spot',132,y,ledge-.27,ledge-.23,1.99,'Lens')
# UV mapping for the supplied references. No external images needed after packing.
def picture(n,pattern,verts,uv,indices,power=0):
 m=mat(n,(.69,.58,.47),.71)
 tree=M[n].node_tree
 tex=tree.nodes.new('ShaderNodeTexImage')
 tex.image=bpy.data.images.load(str(next(D.glob(pattern))));tex.image.pack();tex.extension='EXTEND'
 tex.location=(-650,220)
 if power:
  em=tree.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=power
  tree.links.new(tex.outputs[0],em.inputs[0]);tree.links.new(em.outputs[0],tree.nodes['Material Output'].inputs[0])
  M[n].cycles.emission_sampling='NONE'
 else:tree.links.new(tex.outputs[0],m.inputs['Base Color'])
 ob=mesh(n,verts,indices,n)
 layer=ob.data.uv_layers.new()
 for l in ob.data.loops:
  u,v=uv[l.vertex_index];layer.data[l.index].uv=(u,1-v)
 if power:
  ob.visible_shadow=ob.visible_diffuse=ob.visible_glossy=False
 return ob
group='L | Distant view'
def panorama(idx,angle1,angle2,start,stop):
 pts=[];uv=[];faces=[]
 nx=140;ny=64
 for j in range(ny+1):
  k=(j-ny/2)*.048
  for i in range(nx+1):
   t=i/nx;theta=radians(angle1+(angle2-angle1)*t)
   pts.append((74+980*sin(theta),-62+980*cos(theta),56+980*k))
   u=start+t*(stop-start)
   if idx==33:
    top=max(.006,.76-u*1.7)
    bot=min(.984,.315+.688*u)
    horizon=.516
   else:
    top=max(.008,(u-.545)*2.25)
    bot=min(.986,1.404-.93*u)
    horizon=.495
   amount=horizon-top if k>0 else bot-horizon
   v=horizon-amount*math.tanh(k*.63/amount)
   uv.append((u,v))
   l=j*(nx+1)+i
   if j<ny and i<nx:faces.append((l,l+1,l+nx+2,l+nx+1))
 picture('Day view '+str(idx),'refs/other*/10*_'+str(idx)+'.webp',pts,uv,faces,10.15)
panorama(33,-58,47,.31,.997)
panorama(34,47,146,.003,.681)
group='L | Daylight'
sc.view_settings.exposure=-1.77
bpy.data.lights['Balcony daylight'].energy=410
bpy.data.lights['Dining daylight'].energy=343
for i in range(5):
 M['Smoked oak'+str(i)].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.324
sc.view_settings.look='AgX - High Contrast'
for light in a.col('K | Daylight').objects:light.visible_glossy=False
area('Plaster bounce',(49,-104,89),(82,-21,43),81,45,20,(1,.945,.9))
area('Floor bounce',(93,-74,11),(25,-34,88),79,76,8,(1,.86,.734))
for light in a.col(group).objects:light.visible_glossy=False
def camera_at(n,p,q,lens,shift=-.047):
 c=a.camera(n,pos(p),pos(q),lens)
 c.data.shift_y=shift
 c.data.clip_end=120
 return c
main=camera_at('06 | Great room',(43,-162,54),(84,-48,49),16.35)
lounge=camera_at('07 | Living room',(74,-126,53),(25,-41,43),24.8)
dining=camera_at('08 | Dining',(6,-97,53),(133,-95,51),32)
for ob in a.col('L | Distant view').objects:
 ob.display_type='WIRE'
 ob.hide_select=True
exec((D/'living_render.py').read_text())
