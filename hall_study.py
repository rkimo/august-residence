from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'white_study.py').read_text().split('for side,cam in shots:')[0])
out=out/'Height study'
out.mkdir(exist_ok=True)
sc.camera=hallcheck
sc.render.resolution_x,sc.render.resolution_y=960,640
sc.view_settings.exposure=-2.55
sc.cycles.samples=6
sc.render.filepath=str(out/f'Hall {hall_z}.png')
if hall_z==84:bpy.ops.wm.save_as_mainfile(filepath=str(out/'Lower hall test.blend'))
bpy.ops.render.render(write_still=True)
