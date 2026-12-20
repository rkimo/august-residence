"""Selected layout L. All furniture dimensions and positions use plan inches."""
from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'sofa_studies.py').read_text().split("C('Bistro foot'")[0])
exec((D/'skejby_fabric.py').read_text())
out=D/'Layout studies'/'Jonathan'
group='Layout L | SKEJBY'
x,v=167.5,9
seat(x,v,'LT')
seat(x,v+93/2.54,'LB')
seat(x+93/2.54,v,'T')
group='Layout L | Bistro'
tx,tv=301,88
def profile_zr(n,x,y,points,m):return lathe(n,x,y,[(r,z) for z,r in points],m)
C('Bistro foot',tx,tv,0,.55,9.7,olive,.22)
profile_zr('Pedestal',tx,-tv,[(.45,9),(.72,8.8),(2,7.5),(5,5.25),(9,3.35),(13,2.22),(17,1.74),(20,1.58),(28.8,1.58)],olive)
C('Bistro top',tx,tv,28.95,29.66,13.78,olive,.29)
chair(312.5,69.8,148);chair(289.5,106.2,-32)
group='Layout L | Coffee bar'
mat('Pale stone',(.73,.652,.537),.44)
mat('Espresso',(.054,.039,.027),.39,.22)
mat('Chalk',(.43,.405,.365),.45)
mat('Milk glass',(.95,.635,.32),.48,0,3)
B('Bar shadow toe',290,318,134.3,146.6,0,4,'Espresso')
B('Bar carcass',289.3,318.7,133.05,146.6,3.75,34.93,oak,.13)
for i in range(2):
 u=289.32+14.76*i
 B('Oak cupboard door',u,u+14.61,132.32,133.03,3.79,34.78,oak,.10)
 C('Pull',303.1+1.8*i,131.65,27.45,31.2,.17,'Espresso')
 for z in (27.7,31):R('Pull fixing',(303.1+1.8*i,131.65,z),(303.1+1.8*i,132.42,z),.09,'Espresso')
B('Coffee counter',289,319,131.8,146.8,34.9,36,'Pale stone',.13)
# Compact machine and two cups establish scale.
B('Coffee maker',306,315.5,137,145.2,36,48.5,'Espresso',.62)
B('Brew head',306,315.5,133.4,141,44.12,48.55,'Nickel',.55)
B('Drip tray',306,315.5,133.3,139,36,36.78,'Nickel',.19)
for xx in (308,310.75,313.5):R('Dial',(xx,133,46.2),(xx,133.65,46.2),.5,'Espresso')
C('Spout',310.75,135.37,43.34,44.2,.8,'Espresso')
for xx,vv,zz in [(310.75,135.42,36.78),(296,137.7,36)]:
 profile_zr('Cup',xx,-vv,[(zz,1.13),(zz+.3,1.34),(zz+2.8,1.59),(zz+2.84,1.44),(zz+.38,1.12)],'Chalk')
 U('Handle',[(xx+1.36+.9*sin(t*pi/16),vv,zz+1.53+.84*cos(t*pi/16)) for t in range(17)],.15,'Chalk')
C('Canister',299.9,143.2,36,41.2,1.97,'Chalk',.2)
C('Canister lid',299.9,143.2,41.15,41.65,2,oak,.1)
group='Layout L | Pendant'
# Photo centres the canopy under the band. Preserve the independent sprinkler.
C('Estimated light connection',tx,tv,92.86,93.96,2.47,'Chalk',.15)
C('Woven cord',tx,tv,68,93,.085,'Chalk')
C('Socket',tx,tv,65,68.3,1.31,'Chalk',.12)
for r,z,h in [(9.5,62.9,3.25),(6.8,61.29,2.3),(4.9,60.2,1.8),(3.3,66.22,1.08)]:
 profile_zr('Pendant shade',tx,-tv,[(z,r),(z+.14,r),(z+.47*h,.76*r),(z+.85*h,.48*r),(z+h,.28*r)],'Chalk')
 C('Warm diffuser',tx,tv,z-.06,z+.01,r*.93,'Milk glass')
C('Opal centre',tx,tv,59.75,60.21,2.55,'Milk glass',.19)
light('Table pool',(tx,tv,59.56),(tx,tv,29),8,8,13,(1,.67,.37))
group='Layout L | Open track curtains'
cloth='Ivory linen'
b=grain(cloth,(311,311,45),[(.19,(.48,.408,.313)),(.5,(.74,.667,.553)),(.8,(.88,.828,.741))],.93,bump=.0005)
b.inputs['Sheen Weight'].default_value=.23
tree=M[cloth].node_tree
tr=tree.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.85,.79,.68,1)
mix=tree.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.36
tree.links.new(b.outputs[0],mix.inputs[1]);tree.links.new(tr.outputs[0],mix.inputs[2]);tree.links.new(mix.outputs[0],tree.nodes['Material Output'].inputs[0])
def drapes(side,start,finish,width):
 def p(t,d,z):return (327.6-d,-t,z) if side else (t,-d,z)
 def rail(u,U,d,D,z,Z,n,m):
  if side:B(n,327.6-D,327.6-d,u,U,z,Z,m,.048)
  else:B(n,u,U,d,D,z,Z,m,.048)
 rail(start,finish,4.08,5.42,101.24,102,'Curtain track','Matte white')
 rail(start,finish,4.63,4.87,101.20,101.25,'Runner channel','Nickel')
 for k in (0,1):
  N=112;pts=[];faces=[]
  for j in range(35):
   f=j/34
   for i in range(N+1):
    u=i/N
    theta=2*pi*(7*u+.04*sin(9*u+f*2+k)+.06*sin(f*6+u*5))
    t=(finish if k else start)+(1-2*k)*(.25+u*width*(.85+.15*f)+.24*sin(theta+.5)*f)
    d=4.75+(1.55+.62*f)*sin(theta)+.26*sin(f*7+u*11)
    z=100.75-100.08*f+.18*sin(18*u+2*k)*f
    pts.append(p(t,d,z))
    if i*j:
     idx=j*(N+1)+i
     faces.append((idx-N-2,idx-N-1,idx,idx-1))
  mesh('Open linen curtain',pts,faces,cloth,smooth=True)
  for i in range(8):
   t=(finish if k else start)+(1-2*k)*(.25+i/7*width*.85)
   xx,yy,_=p(t,4.75,0)
   cyl('Glider',xx,yy,100.5,101.4,.145,'Matte white')
drapes(False,167,287.5,14)
drapes(True,45.3,146.7,11)
group='Layout L | Views'
shots=[
 ('Overview',view('Living room from hall',(175,131,59),(260,68,43),15.6,-.018)),
 ('Kitchen',view('Living and dining',(208,162,60),(247,54,44),16.6,-.018)),
 ('Nook',view('Dining elevation',(175,92,50),(301,94,50),23,-.015)),
 ('Bar',view('Coffee corner',(220,49,54),(304,112,44),20,-.03)),
 ('Track',view('Curtain allowance',(275,24,76),(205,27,31),23,-.025))]
sc.view_settings.exposure=-1.94
final='final' in sys.argv
sc.cycles.samples=13 if final else 4
sc.cycles.adaptive_threshold=.032 if final else .065
bpy.context.preferences.filepaths.save_version=0
for side,cam in shots:
 if any(q in sys.argv for q,_ in shots) and side not in sys.argv:continue
 sc.camera=cam
 sc.render.resolution_x,sc.render.resolution_y=(1296,864) if final else (600,400)
 sc.render.filepath=str((out if final else Path('/tmp/reviewL'))/('Room - '+side+'.png'))
 if final and side=='Overview':bpy.ops.wm.save_as_mainfile(filepath=str(out/'Layout L - living and dining.blend'))
 bpy.ops.render.render(write_still=True)
