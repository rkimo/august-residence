"""Night mode for the furnished scene: dark sky with lit windows outside, daylight off, lamps on."""
import bpy

DAYLIGHT=('daylight','Nook window','Bedroom windows','Powder door spill')
FILLS=('bounce','Bounce','reflection','Soft reflected')

def night_view(m):
    t=m.node_tree;n=t.nodes;link=t.links.new
    img=next(x for x in n if x.type=='TEX_IMAGE');em=next(x for x in n if x.type=='EMISSION')
    def node(k,**kw):
        a=n.new('ShaderNode'+k)
        for key,v in kw.items():setattr(a,key,v)
        return a
    def math(op,a,b):
        v=node('Math',operation=op)
        for i,x in enumerate((a,b)):
            if hasattr(x,'node'):link(x,v.inputs[i])
            else:v.inputs[i].default_value=x
        return v.outputs[0]
    sep=node('SeparateColor');link(img.outputs[0],sep.inputs[0])
    r,g,b=sep.outputs
    lum=math('ADD',math('MULTIPLY',r,.3),math('ADD',math('MULTIPLY',g,.59),math('MULTIPLY',b,.11)))
    # Sky: blue or very bright, mostly the top of the photo.
    blue=math('MULTIPLY',math('SUBTRACT',b,r),9)
    bright=math('MULTIPLY',math('SUBTRACT',lum,.7),5)
    sky=node('Math',operation='MAXIMUM',use_clamp=True);link(blue,sky.inputs[0]);link(bright,sky.inputs[1]);sky=sky.outputs[0]
    # Buildings: the photo, very dark and cool.
    dark=node('Mix',data_type='RGBA',blend_type='MULTIPLY');dark.inputs[0].default_value=1
    link(img.outputs[0],dark.inputs[6]);dark.inputs[7].default_value=(.022,.026,.045,1)
    mix=node('Mix',data_type='RGBA');link(sky,mix.inputs[0]);link(dark.outputs[2],mix.inputs[6]);mix.inputs[7].default_value=(.004,.007,.02,1)
    # Lit windows: a grid of cells, about one in eight on, only on buildings.
    uv=node('TexCoord').outputs['UV']
    vor=node('TexVoronoi');vor.inputs['Scale'].default_value=1;vor.inputs['Randomness'].default_value=0
    sc=node('VectorMath',operation='MULTIPLY');link(uv,sc.inputs[0]);sc.inputs[1].default_value=(260,420,1)
    link(sc.outputs[0],vor.inputs['Vector'])
    pick=node('SeparateColor');link(vor.outputs['Color'],pick.inputs[0])
    on=math('GREATER_THAN',pick.outputs[0],.965)
    notsky=math('SUBTRACT',1,sky)
    solid=math('GREATER_THAN',notsky,.92)
    lit=math('MULTIPLY',math('MULTIPLY',on,solid),math('ADD',.08,math('MULTIPLY',pick.outputs[1],.22)))
    warm=node('Mix',data_type='RGBA');link(lit,warm.inputs[0]);link(mix.outputs[2],warm.inputs[6]);warm.inputs[7].default_value=(1,.62,.32,1)
    link(warm.outputs[2],em.inputs['Color'])
    em.inputs['Strength'].default_value=1.6

def night(sc):
    for m in bpy.data.materials:
        if m.name.startswith('Day view'):night_view(m)
    w=sc.world.node_tree.nodes['Background']
    w.inputs['Color'].default_value=(.01,.015,.035,1);w.inputs['Strength'].default_value=.05
    for o in bpy.data.objects:
        if o.type!='LIGHT':continue
        if any(k in o.name for k in DAYLIGHT):o.data.energy=0
        elif any(k in o.name for k in FILLS):o.data.energy*=.12
    def boost(prefix,k):
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.name.startswith(prefix):o.data.energy*=k
    boost('Floor lamp',2.5);boost('265 | bulb',2.5);boost('Warm LED',1.6);boost('Akari',1.1);boost('Glass lamp',1.3);boost('Table pool',1.5)
    # Sheers: no self-glow at night (the dining copy is lifted for daylight).
    for m in bpy.data.materials:
        if 'voile' in m.name.lower():m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
    # Coffee bar moon lamp: a downward pool of light on the burl top.
    from mathutils import Vector
    g=bpy.data.objects['Glass lamp | light']
    sp=bpy.data.lights.new('Glass lamp | down','SPOT');sp.energy=140;sp.color=(1,.66,.38);sp.spot_size=2.0;sp.spot_blend=.6;sp.shadow_soft_size=.03
    o=bpy.data.objects.new('Glass lamp | down',sp);sc.collection.objects.link(o)
    o.location=g.location-Vector((0,0,.03));o.rotation_euler=(0,0,0)
    # Kitchen track: four heads, two aimed at the counters, two out into the living room.
    for i,(x,aim) in enumerate([(173,(168,150,36)),(190,(200,70,10)),(203,(196,152,36)),(221,(225,55,14))]):
        L=bpy.data.lights.new(f'Track | head {i}','SPOT');L.energy=40 if aim[1]>100 else 220
        L.color=(1,.74,.48);L.spot_size=1.3 if aim[1]>100 else .9;L.spot_blend=1 if aim[1]>100 else .5;L.shadow_soft_size=.1 if aim[1]>100 else .02
        o=bpy.data.objects.new(f'Track | head {i}',L);sc.collection.objects.link(o)
        o.location=Vector((x,-138,101))*.0254
        o.rotation_euler=(Vector((aim[0],-aim[1],aim[2]))*.0254-o.location).to_track_quat('-Z','Y').to_euler()
    hall(sc,True)

def hall(sc,on):
    """Entry hallway ceiling light by the front door; on a dimmer at night."""
    import bmesh
    from mathutils import Vector
    me=bpy.data.meshes.new('Hall flush mount');bm=bmesh.new()
    bmesh.ops.create_cone(bm,cap_ends=True,segments=48,radius1=.14,radius2=.12,depth=.05)
    bm.to_mesh(me);bm.free()
    glow=bpy.data.materials.new('Hall flush | opal');b=glow.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(.9,.88,.84,1);b.inputs['Emission Color'].default_value=(1,.78,.55,1);b.inputs['Emission Strength'].default_value=2.5 if on else 0
    me.materials.append(glow)
    bpy.context.view_layer.update()
    hit,loc,*_=sc.ray_cast(bpy.context.view_layer.depsgraph,Vector((262,-222,60))*.0254,Vector((0,0,1)))
    top=loc.z if hit else 108*.0254
    f=bpy.data.objects.new('Hall flush mount',me);sc.collection.objects.link(f);f.location=(262*.0254,-222*.0254,top-.025)
    for p in me.polygons:p.use_smooth=True
    L=bpy.data.lights.new('Hall flush | light','AREA');L.shape='DISK';L.size=.25;L.energy=14;L.color=(1,.76,.52)
    o=bpy.data.objects.new('Hall flush | light',L);sc.collection.objects.link(o);o.location=(262*.0254,-222*.0254,top-.055)
    if not on:bpy.data.objects.remove(o)
