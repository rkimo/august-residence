"""Limes dropped into the bistro bowl with rigid-body physics, so they settle like a real pile.
Peel: oil-gland dimples, faint mottling, small per-lime shifts toward yellow-green or a dull brown blush."""
import bpy
from mathutils import Vector
from random import Random
from math import cos,sin

def peel():
    m=bpy.data.materials.new('Lime peel');t=m.node_tree;n=t.nodes;link=t.links.new
    b=n['Principled BSDF']
    def node(k,**inp):
        a=n.new('ShaderNode'+k)
        for key,v in inp.items():a.inputs[key].default_value=v
        return a
    co=node('TexCoord').outputs['Object']
    rnd=n.new('ShaderNodeObjectInfo').outputs['Random']
    # Base green per lime: mostly mid to deep green, a few leaning yellow-green.
    base=n.new('ShaderNodeValToRGB');link(rnd,base.inputs[0]);e=base.color_ramp.elements
    e[0].position,e[0].color=0,(.025,.06,.008,1)
    e[1].position,e[1].color=1,(.085,.12,.018,1)
    e.new(.45).color=(.04,.085,.012,1);e.new(.8).color=(.06,.105,.015,1)
    # Mottling across the peel.
    mot=node('TexNoise',Scale=45,Detail=8,Roughness=.65);link(co,mot.inputs['Vector'])
    mix=n.new('ShaderNodeMix');mix.data_type='RGBA';mix.blend_type='MULTIPLY'
    mr=n.new('ShaderNodeMapRange');link(mot.outputs[0],mr.inputs[0]);mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.65;mr.inputs[3].default_value=.0;mr.inputs[4].default_value=.5
    link(mr.outputs[0],mix.inputs[0]);link(base.outputs[0],mix.inputs[6]);mix.inputs[7].default_value=(.75,.8,.6,1)
    # Dull yellow-brown blush patches, stronger on some limes than others.
    blot=node('TexNoise',Scale=22,Detail=3,Roughness=.5);link(co,blot.inputs['Vector'])
    bm=n.new('ShaderNodeMapRange');link(blot.outputs[0],bm.inputs[0]);bm.inputs[1].default_value=.55;bm.inputs[2].default_value=.75
    amt=n.new('ShaderNodeMath');amt.operation='MULTIPLY';link(bm.outputs[0],amt.inputs[0])
    pw=n.new('ShaderNodeMath');pw.operation='POWER';link(rnd,pw.inputs[0]);pw.inputs[1].default_value=3
    w=n.new('ShaderNodeMath');w.operation='MULTIPLY';link(pw.outputs[0],w.inputs[0]);w.inputs[1].default_value=.7
    link(w.outputs[0],amt.inputs[1])
    mix2=n.new('ShaderNodeMix');mix2.data_type='RGBA'
    link(amt.outputs[0],mix2.inputs[0]);link(mix.outputs[2],mix2.inputs[6]);mix2.inputs[7].default_value=(.11,.09,.03,1)
    link(mix2.outputs[2],b.inputs['Base Color'])
    # Oil glands: tiny dimples all over.
    vor=n.new('ShaderNodeTexVoronoi');vor.feature='DISTANCE_TO_EDGE';vor.inputs['Scale'].default_value=650;link(co,vor.inputs['Vector'])
    fine=node('TexNoise',Scale=700,Detail=4);link(co,fine.inputs['Vector'])
    h=n.new('ShaderNodeMath');h.operation='ADD';link(vor.outputs['Distance'],h.inputs[0]);link(fine.outputs[0],h.inputs[1])
    bump=node('Bump',Strength=.9,Distance=.0009);link(h.outputs[0],bump.inputs['Height']);link(bump.outputs['Normal'],b.inputs['Normal'])
    r=n.new('ShaderNodeMapRange');link(fine.outputs[0],r.inputs[0]);r.inputs[3].default_value=.26;r.inputs[4].default_value=.42
    link(r.outputs[0],b.inputs['Roughness'])
    b.inputs['Coat Weight'].default_value=0
    b.inputs['Subsurface Weight'].default_value=.08;b.inputs['Subsurface Radius'].default_value=(.4,.8,.2)
    b.inputs['Subsurface Scale'].default_value=.004
    return m

def drop(sc,P,count=13,seed=31):
    bowl=sc.objects['Lime bowl']
    for o in [o for o in sc.objects if o.name.startswith('Lime') and o is not bowl]:
        bpy.data.objects.remove(o,do_unlink=True)
    m=peel();rng=Random(seed)
    bx,by,bz=313.2,85.5,29.14
    limes=[]
    for k in range(count):
        r=rng.uniform(1.0,1.16)
        layer=k//6
        a=k*2.39996+rng.uniform(-.3,.3);rad=(0 if k%6==0 else 2.4+rng.uniform(-.4,.6))
        x=bx+rad*cos(a);y=by+rad*sin(a)
        z=bz+2.6+layer*2.6+rng.uniform(0,.4)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=r*.0254,location=P(x,y,z))
        o=bpy.context.object;o.name='Lime';o.data.materials.append(m)
        o.scale=(1,rng.uniform(.93,.98),rng.uniform(1.04,1.12))
        o.rotation_euler=(rng.uniform(0,3.14),rng.uniform(0,3.14),rng.uniform(0,6.28))
        # Small nubs at both ends.
        for v in o.data.vertices:
            zz=v.co.z/(r*.0254)
            if abs(zz)>.93:v.co.z*=1+.09*(abs(zz)-.93)/.07
        bpy.ops.object.shade_smooth()
        limes.append(o)
    bpy.ops.rigidbody.world_add()
    w=sc.rigidbody_world;w.substeps_per_frame=20;w.solver_iterations=20
    w.point_cache.frame_start=1;w.point_cache.frame_end=90
    bpy.context.view_layer.objects.active=bowl;bowl.select_set(True)
    bpy.ops.rigidbody.object_add(type='PASSIVE')
    bowl.rigid_body.collision_shape='MESH';bowl.rigid_body.mesh_source='BASE';bowl.rigid_body.collision_margin=.0005;bowl.rigid_body.friction=.7
    for o in limes:
        bpy.context.view_layer.objects.active=o
        bpy.ops.rigidbody.object_add(type='ACTIVE')
        rb=o.rigid_body;rb.collision_shape='CONVEX_HULL';rb.collision_margin=.0004;rb.mass=.07;rb.friction=.6;rb.restitution=.05
        rb.linear_damping=.4;rb.angular_damping=.6
    for f in range(1,91):sc.frame_set(f)
    mats={o:o.matrix_world.copy() for o in limes}
    for o in limes+[bowl]:
        bpy.context.view_layer.objects.active=o
        bpy.ops.rigidbody.object_remove()
    bpy.ops.rigidbody.world_remove()
    for o,mw in mats.items():o.matrix_world=mw
    sc.frame_set(1)
    return limes
