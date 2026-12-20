"""Oiled white oak for the C table. Waterfall grain: runs front to back across the
top and foot, then straight down the upright, lined up across the bend."""
import bpy
from math import tau

def oak_board(vertical=False):
    m=bpy.data.materials.new('C table | oiled oak')
    m.use_nodes=True
    t=m.node_tree;n=t.nodes;link=t.links.new
    b=n['Principled BSDF']
    def node(name,*inputs,**props):
        a=n.new('ShaderNode'+name)
        for k,v in props.items():setattr(a,k,v)
        for i,v in enumerate(inputs):
            if v is None:continue
            if hasattr(v,'node'):link(v,a.inputs[i])
            else:a.inputs[i].default_value=v
        return a
    def math(op,a,c=None):
        v=node('Math',a,c,operation=op)
        return v.outputs[0]
    def vec(x,y,z):return node('CombineXYZ',x,y,z).outputs[0]
    def noise(v,scale,detail=4,rough=.55):
        return node('TexNoise',v,None,scale,detail,rough).outputs[0]
    def remap(v,a,c,lo=0,hi=1):
        return node('MapRange',v,a,c,lo,hi).outputs[0]
    x,y,z=node('SeparateXYZ',node('TexCoord').outputs['Object']).outputs
    along,depth=(z,y) if vertical else (y,z)
    across=x
    # Slow sideways drift of the grain plus small kinks, so the lines never run ruler straight.
    drift=math('SUBTRACT',noise(vec(math('MULTIPLY',across,1.5),math('MULTIPLY',along,.9),depth),2.2,3),.5)
    kink=math('SUBTRACT',noise(vec(math('MULTIPLY',across,4),math('MULTIPLY',along,2.5),depth),11,2),.5)
    u=math('ADD',math('ADD',across,math('MULTIPLY',depth,.45)),math('ADD',math('MULTIPLY',drift,.005),math('MULTIPLY',kink,.0008)))
    # Growth rings: uneven spacing (~3-8 mm), thin dark latewood lines.
    spacing=remap(noise(vec(math('MULTIPLY',u,30),0,0),1,2),.3,.7,.8,1.25)
    phase=math('MULTIPLY',math('MULTIPLY',u,spacing),tau/.012)
    ring=math('MULTIPLY',math('ADD',math('SINE',phase),1),.5)
    late=math('POWER',ring,4)
    soft=math('POWER',ring,2.2)
    # Open pores: fine streaks stretched hard along the grain.
    pv=vec(math('MULTIPLY',u,1),math('MULTIPLY',along,.035),depth)
    pores=remap(noise(pv,1600,2,.5),.56,.72)
    # Quarter-sawn ray fleck: small lighter dashes.
    fv=vec(math('MULTIPLY',u,1),math('MULTIPLY',along,.22),depth)
    fleck=remap(noise(fv,420,2,.4),.63,.72)
    # Board-scale tone so it isn't one flat colour.
    tone=remap(noise(vec(math('MULTIPLY',u,2),math('MULTIPLY',along,.4),depth),3.5,2),.38,.62)
    # Long darker streaks that survive at room scale.
    streak=remap(noise(vec(u,math('MULTIPLY',along,.03),depth),90,3,.6),.42,.66)
    dark=math('ADD',math('MULTIPLY',late,.75),math('MULTIPLY',soft,.2))
    dark=math('ADD',dark,math('MULTIPLY',pores,.2))
    dark=math('ADD',dark,math('MULTIPLY',tone,.18))
    dark=math('ADD',dark,math('MULTIPLY',streak,.28))
    dark=math('SUBTRACT',dark,math('MULTIPLY',fleck,.12))
    r=node('ValToRGB',dark)
    c=r.color_ramp.elements
    stops=[(0,(.37,.22,.10)),(.25,(.30,.175,.075)),(.5,(.21,.115,.045)),(.8,(.105,.054,.021))]
    c[0].position,c[0].color=stops[0][0],(*stops[0][1],1)
    c[1].position,c[1].color=stops[-1][0],(*stops[-1][1],1)
    for p,col in stops[1:-1]:c.new(p).color=(*col,1)
    link(r.outputs[0],b.inputs['Base Color'])
    # Oiled: soft satin sheen, a touch rougher in the pores.
    link(math('ADD',.34,math('MULTIPLY',pores,.2)),b.inputs['Roughness'])
    b.inputs['Coat Weight'].default_value=.18
    b.inputs['Coat Roughness'].default_value=.3
    h=math('ADD',math('MULTIPLY',late,.5),math('MULTIPLY',pores,-.8))
    bump=node('Bump');link(h,bump.inputs['Height']);bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.0003
    link(bump.outputs['Normal'],b.inputs['Normal'])
    return m
