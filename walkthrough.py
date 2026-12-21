"""First-person walkthrough video, rendered in Eevee from the same scene as the site.
blender -b -P living_rug.py -- site walk             low-res preview (12 fps) to Layout studies/Previews/Walkthrough/
blender -b -P living_rug.py -- site walk final       1080p, 24 fps, to Layout studies/Walkthrough/
blender -b -P living_rug.py -- site walk frames=1,200   render only those frames as stills (for checking)
"""
import bpy,sys,subprocess
from math import atan2,hypot,pi
from mathutils import Vector

FPS=24
# (seconds, eye position, look-at point), plan inches. Eye height 62", seated 40".
EYE=62
POS=[(0,(262,254,EYE)),(1.6,(263,236,EYE)),(4.8,(263,230,EYE)),     # step in, stop by the desk
 (9.6,(259,160,EYE)),(10.6,(255,150,EYE)),(12.4,(252,144,EYE)),      # walk in, slow for the kitchen
 (15.8,(240,104,EYE)),(18.6,(214,68,EYE)),(19.6,(208,62,EYE)),       # through the living room to the sofa
 (22.4,(207,62,EYE)),(25.4,(189,32,40)),(30,(189,32,40))]            # turn around, sit
LOOK=[(0,(262,150,58)),(1.2,(262,150,58)),(2.8,(313,224,34)),(4.2,(313,224,34)),  # desk on the right
 (5.8,(232,40,52)),(8.6,(232,40,52)),(10.2,(172,168,40)),(12.0,(172,168,40)),       # living room, then kitchen on the left
 (14.0,(270,60,52)),(15.4,(310,86,40)),(16.6,(305,60,44)),(18.4,(168,46,36)),       # past the dining nook, to the sofa
 (19.8,(168,46,36)),(21.0,(200,-20,50)),(22.6,(255,150,42)),(30,(255,150,42))]        # turn by the window, view from the couch

def warm(sc):
    """Late-afternoon sun instead of the flat blue-white winter daylight."""
    sun_col=(1,.93,.84)  # near-neutral fill; the warmth comes from the sun itself
    for o in sc.objects:
        if o.type=='LIGHT' and any(k in o.name for k in ('daylight','window','windows')):
            o.data.color=sun_col;o.data.energy*=1.1
    bg=sc.world.node_tree.nodes['Background'];bg.inputs['Color'].default_value=(.95,.93,.9,1)
    # tint the city view outside toward golden hour
    for m in bpy.data.materials:
        if m.name.startswith('Day view'):
            nt=m.node_tree;t=nt.nodes['Image Texture'];em=nt.nodes['Emission']
            mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.blend_type='MULTIPLY';mix.inputs['Factor'].default_value=.25
            mix.inputs['B'].default_value=(1,.8,.58,1)
            nt.links.new(t.outputs['Color'],mix.inputs['A'])
            for l in list(nt.links):
                if l.from_node==t and l.from_socket.name=='Color' and l.to_node!=mix:
                    to=l.to_socket;nt.links.remove(l);nt.links.new(mix.outputs['Result'],to)
    # low sun through the east windows, throwing patches on the floor
    s=bpy.data.lights.new('Warm sun','SUN');s.energy=5;s.color=(1,.84,.66);s.angle=.03
    so=bpy.data.objects.new('Warm sun',s);sc.collection.objects.link(so)
    so.rotation_euler=(1.15,0,1.25)

def walk(sc,P):
    final='final' in sys.argv
    root=bpy.path.abspath('//')
    cam_data=bpy.data.cameras.new('Walk');cam_data.lens=20;cam_data.sensor_width=36;cam_data.clip_start=.05
    cam=bpy.data.objects.new('Walk camera',cam_data);sc.collection.objects.link(cam);sc.camera=cam
    yaw_prev=None
    def ang(p,q):
        d=P(*q)-P(*p);return atan2(d.y,d.x)-pi/2,pi/2+atan2(d.z,hypot(d.x,d.y))
    # Look keys are placed at the eye position the camera has at that moment.
    def pos_at(t):
        for (t0,a),(t1,b) in zip(POS,POS[1:]):
            if t0<=t<=t1:f=(t-t0)/(t1-t0);return tuple(a[i]+(b[i]-a[i])*f for i in range(3))
        return POS[-1][1]
    for t,p in POS:
        cam.location=P(*p);cam.keyframe_insert('location',frame=1+t*FPS)
    for t,q in LOOK:
        yaw,pitch=ang(pos_at(t),q)
        if yaw_prev is not None:
            while yaw-yaw_prev>pi:yaw-=2*pi
            while yaw-yaw_prev<-pi:yaw+=2*pi
        yaw_prev=yaw
        cam.rotation_euler=(pitch,0,yaw);cam.keyframe_insert('rotation_euler',frame=1+t*FPS)
    ad=cam.animation_data.action
    curves=ad.fcurves if hasattr(ad,'fcurves') else [c for l in ad.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
    for fc in curves:
        for k in fc.keyframe_points:k.interpolation='BEZIER';k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
        fc.update()
        # a faint handheld drift so it doesn't feel like a dolly
        n=fc.modifiers.new('NOISE');n.scale=40;n.phase=fc.array_index*7+(0 if fc.data_path=='location' else 3)
        n.strength=.004 if fc.data_path=='location' else .003
    sc.frame_start=1;sc.frame_end=int(1+POS[-1][0]*FPS);sc.render.fps=FPS
    sc.view_settings.exposure=-2.3
    for o in bpy.data.objects:
        if o.name.endswith('| glass'):o.visible_camera=o.name.startswith('Cooktop')  # art glass goes opaque grey in Eevee

    night_mode='night' in sys.argv
    if night_mode:sc.view_settings.exposure+=2.3  # Eevee reads darker than the Cycles night stills
    else:warm(sc)
    sc.render.engine='BLENDER_EEVEE'
    e=sc.eevee
    e.use_raytracing=True;e.ray_tracing_method='SCREEN';e.use_fast_gi=True
    e.use_shadows=True;e.shadow_ray_count=2;e.shadow_step_count=8
    e.taa_render_samples=48 if final else 12
    sc.render.resolution_x,sc.render.resolution_y=(1920,1080) if final else (854,480)
    sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='PNG'
    from pathlib import Path
    here=Path(__file__).resolve().parent/'Layout studies'
    out=here/'Walkthrough' if final else here/'Previews'/'Walkthrough'
    frames=out/(('frames' if final else 'preview frames')+(' night' if night_mode else ''));frames.mkdir(parents=True,exist_ok=True)
    pick=[a.split('=',1)[1] for a in sys.argv if a.startswith('frames=')]
    if pick:
        for f in map(int,pick[0].split(',')):
            sc.frame_set(f);sc.render.filepath=str(out/f'check {f:04d}{" night" if night_mode else ""}.png');bpy.ops.render.render(write_still=True)
        return
    step=1 if final else 2
    sc.frame_step=step
    sc.render.filepath=str(frames/'f')
    sc.render.use_overwrite=False  # resumable
    bpy.ops.render.render(animation=True)
    name=('Walkthrough' if final else 'Walkthrough preview')+(' - night' if night_mode else '')+'.mp4'
    subprocess.run(['ffmpeg','-y','-framerate',str(FPS//step),'-pattern_type','glob','-i',str(frames/'f*.png'),
        '-c:v','libx264','-pix_fmt','yuv420p','-crf','18' if final else '23','-movflags','+faststart',str(out/name)],check=True)
    print('WALK',out/name,flush=True)
