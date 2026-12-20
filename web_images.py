"""Build small web copies of tour photos, leaving the original files intact."""
from pathlib import Path
from urllib.parse import unquote
from PIL import Image, ImageOps
import re

root=Path(__file__).resolve().parent
sel=root/'Layout studies/Selections'
pages=[root/x for x in ('Start here.html','index.html','Notes.html')]+[sel/x for x in ('desk.html','index.html','living.html','kitchen.html')]
pattern=re.compile(r'(<img\b[^>]*?\bsrc=")([^"]+?\.(?:png|jpe?g))(?=")',re.I)
def optimize():
    files={root/'refs/furniture items/art/drool blue greyhounds.jpg'}
    for f in (sel/'Night').rglob('*.png'):
        files.update([f,sel/f.relative_to(sel/'Night')])
    pages_out={}
    for page in pages:
        text=page.read_text()
        for asset in ('nav.js','rooms.js','featured.js','rooms.css'):
            text=text.replace(asset+'"',asset+'?v=web1"')
        def image(match):
            prefix,src=match.groups()
            files.add((page.parent/unquote(src)).resolve())
            return prefix+src+'.webp'
        pages_out[page]=pattern.sub(image,text)
    for f in sorted(files):
        output=Path(str(f)+'.webp')
        if output.exists() and output.stat().st_mtime>=f.stat().st_mtime:continue
        with Image.open(f) as original:
            im=ImageOps.exif_transpose(original)
            im.thumbnail((1440,1600),Image.Resampling.LANCZOS)
            im.save(output,'WEBP',quality=86,method=5)
    for page,text in pages_out.items():
        page.write_text(text)
if __name__=='__main__':optimize()
