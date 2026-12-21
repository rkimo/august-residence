"""Dining variants for the furnished living scene. Units in inches."""
import bpy
from math import sin,cos,pi

def sheers(sc):
    # Full-height S folds. Keep the right return behind the burl cabinet.
    m=bpy.data.materials['Voile'].copy();m.name='Dining | white voile'
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Emission Color'].default_value=(1,1,1,1)
    b.inputs['Emission Strength'].default_value=.42
    for side,anchor in enumerate((45.55,146.45)):
        obj=sc.objects['Open linen curtain.%03d'%(side+2)]
        obj.data.materials[0]=m
        cols,rows=112,34
        assert len(obj.data.vertices)==(cols+1)*(rows+1)
        for v in obj.data.vertices:
            row,col=divmod(v.index,cols+1)
            f,u=row/rows,col/cols
            # The track holds the folds at the top. Let them relax toward the hem.
            phase=2*pi*(3.15*u+.054*sin(8*u+side+2*f)+.035*sin(5*f+6*u))
            across=u*(12.5+1.5*side+(2.4+side)*f)+.27*f*sin(phase+.5)
            depth=(1.63+.32*f)*sin(phase)+.24*f*sin(5*f+11*u)
            x=322.85+depth
            y=anchor+(1-2*side)*across
            v.co=(x*.0254,-y*.0254,(107.26*(1-f))*.0254)
        obj.data.update()
    # Bring the original balcony hems down to the same finished floor.
    for name in ('Open linen curtain','Open linen curtain.001'):
        obj=sc.objects[name]
        for v in obj.data.vertices:
            v.co.z=max(0,(v.co.z-.87*.0254)*106.75/(106.75-.87))
        obj.data.update()

def wall(sc,P,flat,slab):
    art=[o for o in sc.objects if any(c.name=='03 | Coffee bar' for c in o.users_collection)
         and o.name.startswith(('Frame stile','Frame rail','Mat','Painting','Frame glass'))]
    assert len(art)==11,[o.name for o in art]
    start=set(sc.objects)
    def finish(name,c,r,metal=0,trans=0):
        m=flat(name,c,r)
        b=m.node_tree.nodes['Principled BSDF']
        b.inputs['Metallic'].default_value=metal
        b.inputs['Transmission Weight'].default_value=trans
        return m
    steel=finish('Satin steel',(.65,.64,.61),.32,1)
    silver=finish('Cocktail silver',(.77,.76,.73),.16,1)
    clear=finish('Crystal',(.96,.98,1),.06,0,1)
    smoke=finish('Smoke',(.26,.34,.31),.09,0,.85)
    amber=finish('Amber',(.45,.11,.027),.14,0,.7)
    porcelain=finish('Oat glaze',(.78,.7,.55),.22)
    def turn(name,m,x,y,z,profile,flute=0):
        N=112
        verts=[]
        for r,h in profile:
            for j in range(N):
                a=j*2*pi/N
                R=r*(1+flute*cos(28*a))
                verts.append(P(x+R*cos(a),y-R*sin(a),z+h))
        faces=[(i+j,i+(j+1)%N,i+N+(j+1)%N,i+N+j) for i in range(0,len(verts)-N,N) for j in range(N)]
        me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
        ob=bpy.data.objects.new(name,me);sc.collection.objects.link(ob);me.materials.append(m)
        for f in me.polygons:f.use_smooth=True
        if m in (clear,smoke,amber):ob.visible_shadow=False
    for z in (55,65):
        slab('Folded steel | shelf',steel,292,319,140,147.5,z-.105,z,.0009)
        slab('Folded steel | back',steel,292,319,147.36,147.5,z-1.9,z,.0009)
        for x in (295,305.5,316):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.005,location=P(x,147.33,z-1))
            o=bpy.context.object;o.scale.y=.35;o.data.materials.append(silver)
    for x in (295,300):
        turn('Martini',silver,x,143,65,[(0,0),(1.5,0),(1.55,.06),(1.48,.13),(.21,.22),(.09,.4),(.075,4.65),(.18,4.9),(2.34,7.24),(2.34,7.3),(2.27,7.3),(.08,5),(0,5)])
    for x in (305,308.6):
        turn('Smoked footed glass',smoke,x,142,65,[(0,0),(1.34,0),(1.45,.13),(1.4,.42),(.49,.55),(.42,.87),(.97,1.06),(1.42,1.55),(1.59,2.22),(1.59,3.8),(1.5,3.8),(1.47,2.22),(1.3,1.6),(.76,1.22),(0,1.15)])
    def cup(m,x,y,z,h,r,rib=0):
        turn('Tumbler',m,x,y,z,[(0,0),(.85*r,0),(.89*r,.1),(r,h-.05),(r,h),(r-.09,h),(r-.1,h-.06),(.85*r-.08,.27),(0,.26)],rib)
    # Bushy money tree (Pachira), a few stems in a matte stone footed bowl. Refs: refs/furniture items/dining nook/plant
    from mathutils import Vector
    from random import Random
    rng=Random(4417)
    x,y=314.6,143.6
    stone=finish('Matte stone',(.085,.08,.072),.92)
    tree=stone.node_tree
    tex=tree.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=60;tex.inputs['Detail'].default_value=8
    ramp=tree.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position=.35;ramp.color_ramp.elements[0].color=(.05,.047,.043,1)
    ramp.color_ramp.elements[1].position=.7;ramp.color_ramp.elements[1].color=(.15,.14,.125,1)
    b=tree.nodes['Principled BSDF']
    bump=tree.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.0012;bump.inputs['Strength'].default_value=.6
    for a_,b_ in [(tex.outputs[0],ramp.inputs[0]),(ramp.outputs[0],b.inputs['Base Color']),(tex.outputs[0],bump.inputs['Height']),(bump.outputs[0],b.inputs['Normal'])]:tree.links.new(a_,b_)
    turn('Stone | footed bowl',stone,x,y,65,[(0,0),(1.25,0),(1.3,.1),(1.2,.9),(1.35,1.05),(2.6,1.5),(3.2,2.4),(3.3,3.3),(3.2,3.55),(3.0,3.55),(2.95,3.3),(0,3.25)])
    turn('Soil',flat('Earth',(.03,.022,.016),.95),x,y,68.25,[(0,.08),(2.95,0)])
    bark=flat('Pachira bark',(.16,.11,.06),.8)
    green=flat('Petiole',(.09,.16,.03),.5)
    foliage=[finish('Leaf',c,.32) for c in [(.022,.085,.012),(.045,.15,.016),(.07,.19,.02),(.03,.11,.018),(.055,.13,.012)]]
    def twig(m,pts,r):
        cr=bpy.data.curves.new('Stem','CURVE');cr.dimensions='3D';cr.bevel_depth=r*.0254;cr.bevel_resolution=3
        line=cr.splines.new('POLY');line.points.add(len(pts)-1)
        for i,p in enumerate(pts):
            line.points[i].co=(*P(*p),1);line.points[i].radius=1-.55*i/(len(pts)-1)
        obj=bpy.data.objects.new('Money tree',cr);sc.collection.objects.link(obj);cr.materials.append(m)
    def fan(base,count,scale,heading):
        for j in range(count):
            a=2*pi*j/count+heading+rng.uniform(-.3,.3)
            length=scale*rng.uniform(2.3,3.6)*(1.15 if j%2 else 1)
            width=scale*rng.uniform(.5,.85)
            bend=rng.uniform(-.6,.6);arch=rng.uniform(.25,.9);rise=rng.uniform(-1.9,-.2);twist=rng.uniform(-.8,.8)
            vs=[];fs=[]
            for i in range(13):
                t=i/12;w=width*sin(pi*t)**.8*(1.2-.45*t);q=t*length
                for side in (-1,0,1):
                    cross=side*w+bend*t*t
                    z=scale*(arch*sin(pi*t)+rise*t)+w*(side*twist*t-abs(side)*.35)
                    vs.append(P(*(base+Vector((cos(a)*q-sin(a)*cross,sin(a)*q+cos(a)*cross,z)))))
                if i:
                    for k in (3*i-3,3*i-2):fs.append((k,k+1,k+4,k+3))
            me=bpy.data.meshes.new('Pachira');me.from_pydata(vs,[],fs);me.materials.append(foliage[rng.randrange(5)])
            ob=bpy.data.objects.new('Leaflet',me);sc.collection.objects.link(ob)
            for f in me.polygons:f.use_smooth=True
    soil=Vector((x,y,68.3))
    # (top offset dx,dy,height, wobble, side fans as (t along stem, dx,dy,dz, scale))
    stems=[((-5.8,-1.4,15.5),.7,[(.4,-2.4,-1.8,1.4,1),(.62,2.2,-1.6,1.2,.95),(.82,-2.8,.6,1.1,.9)]),
           ((2.4,-.9,18.5),.5,[(.45,2.9,-1.4,1.1,1.05),(.66,-2.6,-.8,1.5,1),(.86,2.4,.8,.8,.9)]),
           ((-1.4,.5,12.5),.9,[(.5,-2.6,-2,.6,.95),(.75,2.2,-1.4,.9,.9)]),
           ((5.4,-1.8,13.5),.6,[(.55,2.2,-1.6,1.2,.95),(.8,-1.6,-2.2,.8,.85)]),
           ((-3.6,-2.6,9.5),.5,[(.6,-2,-2.4,.6,.85)])]
    for k,((dx,dy,h),wob,sides) in enumerate(stems):
        top=soil+Vector((dx,dy,h))
        ph=rng.uniform(0,pi)
        def at(t):return soil.lerp(top,t)+Vector((wob*sin(3.1*t+ph),.4*wob*cos(2.3*t+ph),0))*sin(pi*t)
        twig(bark,[at(i/30) for i in range(31)],.2 if k<2 else .15)
        fan(at(1),8,1.35 if k<2 else 1.15,k*1.1)
        for t,sx,sy,sz,sc_ in sides:
            st=at(t);tip=st+Vector((sx,sy,sz))
            twig(green,[st.lerp(tip,i/8)+Vector((0,0,.5*sin(pi*i/8))) for i in range(9)],.07)
            fan(tip,rng.choice((6,7,8)),sc_*1.2,rng.uniform(0,2*pi))
    for x in (295,298.5):cup(amber,x,142.8,55,3.55,1.56)
    for x in (305,309):
        for i in range(2):
            turn('Espresso bowl',porcelain,x,143,55+i*1.36,[(0,0),(1,0),(1,.24),(1.5,.62),(1.79,1.43),(1.81,2.2),(1.66,2.2),(1.55,1.37),(1,.52),(0,.4)])
    for i in range(3):
        turn('Bar bowl',silver,315.4,143.4,55+i*1.14,[(0,0),(1.5,0),(1.52,.17),(1.34,.4),(2.36,1.04),(2.68,1.9),(2.7,2.2),(2.6,2.2),(2.28,1.12),(1.3,.51),(0,.4)])
    shelves=set(sc.objects)-start
    def choose(bar):
        for o in art:o.hide_render=o.hide_viewport=bar
        for o in shelves:o.hide_render=o.hide_viewport=not bar
    return choose
