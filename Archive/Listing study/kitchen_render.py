group='K | Daylight'
def area(n,p,q,w,h,power,color):
 light=bpy.data.lights.new(n,'AREA');light.shape='RECTANGLE';light.size=w*inch;light.size_y=h*inch
 light.energy=power;light.color=color
 o=bpy.data.objects.new(n,light);a.col(group).objects.link(o)
 o.location=pos(p);o.rotation_euler=(pos(q)-pos(p)).to_track_quat('-Z','Y').to_euler()
area('Balcony daylight',(84,191,55),(41,5,34),97,81,352,(.75,.86,1))
area('Dining daylight',(183,99,51),(0,35,33),88,80,294,(.84,.92,1))
area('Bounce',(95,94,69),(36,27,40),75,58,12,(1,.945,.89))
area('Hall bounce',(-21,88,52),(32,32,40),30,57,42,(1,.785,.57))
area('Soft reflected daylight',(76,78,26),(42,5,25),62,34,21,(1,.901,.79))
area('Ceiling bounce',(72,98,73),(48,25,40),58,45,28,(.98,.93,.88))
sc.world.node_tree.nodes['Background'].inputs['Strength'].default_value=1.55
sc.view_settings.exposure=-2.15
sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.use_denoising=True
sc.cycles.max_bounces=7;sc.cycles.diffuse_bounces=4;sc.cycles.glossy_bounces=4;sc.cycles.sample_clamp_indirect=4
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.render.image_settings.file_format='PNG'
sc.render.resolution_percentage=100
def render(name,w,h):
 sc.render.resolution_x=w;sc.render.resolution_y=h
 sc.render.filepath=str(D/'renders'/('August - '+name+'.png'))
 bpy.ops.render.render(write_still=True)
def cam(n,p,t,pitch,lens):
 return a.camera(n,pos(p),pos(p)+Vector((-sin(t)*cos(pitch),-cos(t)*cos(pitch),-sin(pitch))),lens)
eye=cam('01 | Kitchen',(115,131,60),.608,.131,26.4)
top=a.camera('02 | Plan section',pos((49,34,51)),pos((49,34,0)),ortho=118*inch)
if 'plan' in sys.argv:
 sc.camera=top;sc.cycles.samples=4;render('Plan',590,460)
sc.camera=eye
if 'final' in sys.argv:
 sc.cycles.samples=56;sc.cycles.adaptive_threshold=.018
 sc.render.resolution_x=1080;sc.render.resolution_y=1440
 sc.render.filepath='//renders/August - Kitchen.png'
 bpy.context.preferences.filepaths.save_version=0
 for screen in bpy.data.screens:
  for ar in screen.areas:
   if ar.type=='VIEW_3D':
    ar.spaces.active.region_3d.view_perspective='CAMERA'
    ar.spaces.active.overlay.show_overlays=False
    ar.spaces.active.shading.color_type='MATERIAL'
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'August Kitchen.blend'))
 bpy.ops.render.render(write_still=True)
 a.col('K | Listing accessories').hide_render=True
 sc.cycles.samples=36
 render('Clear counters',900,1200)
else:render('Proof',450,600)
