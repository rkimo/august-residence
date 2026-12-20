"""Rebuild the local room tour from the archived selection pages and current renders."""
from pathlib import Path
import html,re
from urllib.parse import quote,unquote
root=Path(__file__).resolve().parent
folder=Path('Layout studies/Selections')
sel=root/folder
old=root/'Archive/Before room tour'/folder
def read(name):return (old/(name+'.html')).read_text()
def sources(n):
 s=read(n)
 return list(dict.fromkeys(unquote(x) for x in re.findall(r'<img [^>]*?src="([^"]+)"',s)))[1:]
def links(n):return re.findall('href="(https[^"]+)"',read(n))
def href(src):return quote(src,safe='()/-.')
def photo(src,alt,attr=''):
 return f'<a class="photo" href="{href(src)}" {attr}><img src="{href(src)}" alt="{html.escape(alt)}" loading="lazy"></a>'
def buy(*pairs):
 return '<div class="links">'+''.join(f'<a href="{u}" target="_blank" rel="noopener">{t} ↗</a>' for t,u in pairs)+'</div>' if pairs else ''
def item(key,img,title,note,*pairs):
 return f'<article class="item" id="{key}">'+photo(img,title)+f'<h3>{title}</h3><p>{note}</p>'+buy(*pairs)+'</article>'
def feature(key,img,title,note,*pairs):
 return f'<section class="feature" id="{key}">'+photo(img,title)+f'<article><h2>{title}</h2><p>{note}</p>'+buy(*pairs)+'</article></section>'
def inspire(paths):
 return '<section><h2>Inspiration</h2><div class="strip">'+''.join(photo(src,Path(src).stem.replace('_',' ')) for src in paths)+'</div></section>'
def page(title,body,prefix='../../'):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><link rel="stylesheet" href="{prefix}rooms.css"></head><body><main>{body}</main><dialog aria-label="Full image"><img alt=""><button aria-label="Close">×</button></dialog><script src="{prefix}nav.js"></script><script src="{prefix}rooms.js"></script></body></html>'''
choices='''<div class="switches"><div class="group" role="group" aria-label="Art" data-pick="art"><span>Art</span><button aria-pressed="true">Bull</button><button aria-pressed="false">Greyhounds</button></div><div class="group" role="group" aria-label="Lamp" data-pick="lamp"><span>Lamp</span><button aria-pressed="true">Floor</button><button aria-pressed="false">Wall</button></div></div>'''
def hero(title,img,pins,caption,controls=False):
 dots=''.join(f'<button class="pin" data-x="{x}" data-y="{y}" aria-label="{label}" data-note="{note}" data-link="{key if "." in key else "#"+key}" aria-expanded="false" aria-controls="detail"></button>' for x,y,label,note,key in pins)
 camera='data-camera="From the kitchen"' if controls else ''
 return f'''<div class="tour"><div class="bar"><h1>{title}</h1>{choices if controls else ''}</div><div class="stage"><a class="photo" {camera} href="{href(img)}"><img fetchpriority="high" src="{href(img)}" alt="{caption}"></a>{dots}<div id="detail" class="tip" hidden><a></a><span></span></div></div><div class="row"><span>{caption}</span><button type="button" class="more" onclick="this.closest('.tour').querySelector('.photo').click()">Full image ↗</button></div></div>'''
def save(file,title,s):
 (sel/(file+'.html')).write_text(page(title,s))
L=links('living');R=sources('living')
def living(n):return 'Living/'+n+' - Tolomeo lamp.png'
s=hero('Living room',living('From the kitchen'),[
 (25,52,'Sofa','Low, firm modules keep the skyline in view.','sofa'),
 (48,72,'Rug','Olive pile with a soft sheen.','materials'),
 (14,30,'Art','Bull in white.','art'),(18.7,45,'Reading light','Chrome floor lamp.','lighting'),
 (30,66,'Arm table','A wooden C wraps the sofa arm.','table'),
 (64.5,34,'Shelf wall','Three shelves, warm light and a miniature bonsai.','shelves'),
 (84,51,'Dining nook','Marble, walnut and a paper pendant.','index.html')],'From the kitchen',True)
s+='''<section id="sofa" class="feature">'''+photo(living('Sofa'),'SKEJBY sofa','data-camera="Sofa"')+'''<article><h2>Keep the view</h2><p>A 64 cm back keeps the windows in sight from the kitchen. Firm, fixed cushions hold their shape in a room you see as soon as you walk in.</p><p><strong>JYSK SKEJBY · 215 × 186 cm</strong><br>Two 93 cm corners along the bedroom wall. One 122 cm end seat along the window. Shown in charcoal, sold in beige.</p>'''+buy(('Two corners · CAD $798 regular','https://www.jysk.ca/skejby-2-seater-modular-sofa-beige.html'),('End seat · priced separately',L[1]))+'''<div class="samples">'''
for i,name,url in [(7,'SKEJBY',L[1]),(4,'Castlery Jonathan',L[13]),(5,'Gus Nest',L[14])]:
 s+='<div>'+photo(R[i],name)+f'<a href="{url}" target="_blank" rel="noopener">{name} ↗</a></div>'
s+='</div></article></section>'
s+='<section class="feature" id="materials"><div class="finishes">'+photo(R[0],'Olive rug inspiration')+photo(living('Materials'),'Charcoal upholstery and the olive rug')+'</div><article><h2>Olive and charcoal</h2><p>The rug catches the window light as you move around the room. A soft sheen keeps the olive from disappearing against the dark floor and matte upholstery.</p><p>Shown at 82″ × 77″.</p>'+buy(('Similar finish · CB2 Kole',L[0]))+'</article></section>'
s+='<section id="art"><div class="bar"><h2>Art and light</h2>'+choices+'</div><div class="feature" id="lighting">'+photo(living('From the kitchen'),'Artwork and light comparison','data-camera="From the kitchen"')+'<article><div class="finishes">'+photo('../../refs/furniture items/art/drool bull.jpg','Bull','id="print"')+photo(R[8],'Chrome floor lamp','id="lampref"')+'</div><h3 id="framing">Bull · white frame</h3><p>One 54″ print with a wide white mat.</p>'+buy(('DROOL',L[2]))+'<br><h3 id="lightname"></h3><p id="lightnote"></p><div id="floorbuy">'+buy(('Artemide',L[3]),('IKEA alternative',L[4]))+'</div><div id="wallbuy" hidden>'+buy(('The 265 · 205 cm arm','https://thorvalddesign.com/product/the-265/'))+'</div></article></div></section>'
s+='<section class="items">'+item('table',living('Arm table'),'A table over the arm','A wooden C slides under the sofa. There’s room for a coffee table, but this keeps the centre open.',('Curnin at Wayfair',L[5]))+item('shelves',living('Shelves'),'The shelf wall','White storage blends into the wall. A tall opening for the bonsai, a narrow one for the speaker.',('EKET · 70 cm',L[6]),('BOAXEL · 80 cm',L[7]),('MITTLED',L[8]))+'</section>'
s+='<section class="items three">'+item('bonsai',living('Shelf detail'),'A little greenery','A miniature bonsai below, a trailing plant above.',('Bonsai',L[11]),('Pothos',L[12]))+item('matches',living('Objects'),'Collected over dinner','Restaurant matchboxes in a silver dish beside a green dome lamp.',('Similar lamp',L[10]))+item('books',living('Books'),'Glass and black metal','A clear speaker keeps the narrow shelf feeling open.',('Transparent speaker',L[9]))+'</section>'
s+=feature('curtains',living('Curtains'),'A clean S-wave','White sheers on a ceiling track. The fabric needs enough body to hold each fold.',('Rikki’s design notes','../../Notes.html'))
s+=inspire([R[i] for i in [0,1,2,3,6,8,9,10,11,12,13,14]]+['../../refs/furniture items/inspo/sheen rug - wool viscose organic solid.PNG'])
save('living','Living room',s)
D=links('desk')
s=hero('Entry','Desk.png',[(39,51,'Standing desk','A 48″ white top facing the window.','desk'),(51,34,'Monitor','A white arm frees up the shallow desktop.','setup'),(18,16,'Wall light','Oak and a stone-look shade.','light'),(61,77,'Chair','Black mesh with space to swivel.','plan')],'From the front door')
s+=feature('desk','Office.png','White against white','A white frame and desktop blend into the trim. The top spans the window at 48″ × 15¾″. The JOY worker Mini is a narrower 31½″ option.',('JOY worker Mini',D[0]),('Dimensions',D[1]))
s+='<section class="items">'+item('setup','Setup.png','Room for a keyboard','A side-mounted arm lifts the 27″ screen above the closed MacBook.')+item('light','Lamp.png','Light from the left','A small oak sconce on the closet wall angles toward the desk.',('Wall light',D[2]))+'</section>'
s+='<section id="plan" class="feature">'+re.search('<svg.*?</svg>',read('desk'),re.S)[0]+'<article><h2>At the door</h2><p>The chair faces the window and rolls back into the hall.</p></article></section>'+inspire(sources('desk')+['light.avif'])
save('desk','Entry',s)
s=hero('Kitchen','Kitchen/Kitchen.png',[(32,50,'Fridge','24″ stainless steel with a bottom freezer.','fridge'),(49,48,'Cabinets','Handleless doors and a continuous white backsplash.','white'),(63,62,'Cooking','Four induction zones over a compact oven.','hob'),(50,79,'Lighting','A line of light under the cabinets.','fridge')],'From the living room')
s+=feature('white',sources('kitchen')[0],'One continuous white','Matching the doors, counters and backsplash to the walls keeps the kitchen quiet in the view from the sofa. Colour comes from the furniture and art.')
s+='<section class="items">'+item('hob','Kitchen/Cooktop.png','Four zones in 24 inches','The induction top, oven and microwave share one width.')+item('fridge','Kitchen/Fridge and toe light.png','Steel and warm light','A 24″ freestanding fridge with a bottom freezer. A warm strip under the toe kick lights the floor.')+'</section>'
s+=feature('track',living('Track'),'A finer line','A slim white track blends into the ceiling.',('Rikki’s design notes','../../Notes.html'))
s+=inspire(sources('kitchen'))
save('kitchen','Kitchen',s)
T=links('index');I=sources('index')
s=hero('Dining nook','Nook.png',[(47,57,'Bistro table','30″ marble top on a single pedestal.','table'),(35,67,'Chairs','Two curved backs in dark brown.','chairs'),(51,31,'Paper pendant','Akari 16A at the ceiling hookup.','pendant'),(73,54,'Coffee bar','Dark burl, chrome trim and a black plinth.','coffee'),(78,33,'Art','A dog, a beer and a slim white frame.','painting')],'From the sofa')
s+=feature('table','Bistro.png','A table for two','A 30″ Carrara top with a slim bevel. The white tulip base gives both chairs room to tuck in.',('France &amp; Son · CAD $1,927',T[0]))
s+='<section class="items">'+item('chairs','Detail.png','Classic Café','Two West Elm chairs, shown in a deeper brown than Acorn. Close to the floor colour, just a little warmer.',('West Elm · Acorn',T[1]))+item('pendant','Nook.png','Akari 16A','A 20½″ paper lantern hangs from the existing ceiling point.',('Finnish Design Shop',T[2]))+'</section>'
s+=feature('coffee','Coffee bar.png','The coffee bar','Look for a vintage burl cabinet with straight sides and thin chrome trim. The grain brings warmth to the white nook. Aim for 32″ wide × 17″ deep × 33″ high.',('Burl cabinets on Marketplace',T[3]))
s+='<section class="items three">'+item('espresso','Espresso.png','The espresso machine','Polished steel and a grinder, side by side.',('La Pavoni Cellini Evolution',T[4]))+item('moon',I[7],'Smoked glass','A low dome lights the counter after dark.',('Simons Moon lamp',T[5]))+item('painting',I[8],'Dog and beer','A slim white frame and mat. 16¼″ × 20″ overall.')+'</section>'+inspire(I[:7])
save('index','Dining nook',s)
base='Layout%20studies/Selections/'
s='<div class="bar homebar"><h1>August’s apartment</h1><a class="more" href="Notes.html">Rikki’s design notes ↗</a></div><div class="home">'
for title,file,img in [('Entry','desk','Desk.png'),('Kitchen','kitchen','Kitchen/Kitchen.png'),('Dining nook','index','Nook.png'),('Living room','living',living('From the kitchen'))]:
 s+=f'<a href="{base}{file}.html"><div class="photo"><img src="{base}{href(img)}" alt=""></div><h2>{title}</h2></a>'
s+='</div><section class="row"><a href="Unfurnished.html">Original apartment &amp; floor plan ↗</a><a href="Reference%20board.html">Listing photos ↗</a></section>'
(root/'Start here.html').write_text(page('August’s apartment',s,''))
def render(name):return 'Layout studies/Selections/'+name
notes='<div class="bar homebar"><h1>Rikki’s design notes</h1></div>'
notes+='<div class="items">'+item('paint',render('Kitchen/Kitchen.png'),'Start with the walls','Patch the holes and repaint in clean builder’s white. Hold a swatch beside the desk and cabinet fronts in daylight so the whites work together.')+item('glass',render('Living/From the kitchen - Tolomeo lamp.png'),'Clean the windows','The view is the first thing you see from the kitchen. Clean the glass before the curtains go up.')+'</div>'
notes+=feature('waves',render(living('Curtains')),'The folds matter','White sheers on a ceiling track give the window one clean line. I want enough light to pass through, and enough body for the fabric to hold a soft, continuous S-wave.',('Living room','Layout%20studies/Selections/living.html#curtains'))
notes+='<section class="feature"><div class="finishes">'+photo('refs/furniture items/white standing desk.PNG','White standing desk')+photo('refs/IMG_5667.PNG','White ceramic and chrome')+'</div><article><h2>Let practical things blend in</h2><p>Match the desk and kitchen to the walls. Keep the powder room basin white and the plumbing chrome. Save colour for the art, textiles and pieces you want to notice.</p>'+buy(('Entry','Layout%20studies/Selections/desk.html'),('Kitchen','Layout%20studies/Selections/kitchen.html'))+'</article></section>'
notes+=feature('lighting',render(living('Track')),'Keep the ceiling simple','A slim white track with four small adjustable heads is my first lighting choice for the kitchen.',('Kitchen lighting','Layout%20studies/Selections/kitchen.html#track'))
notes+='<aside class="guard"><strong>Sprinkler guards</strong><p>I prefer the look without cages. Leave them in place unless management and a fire protection contractor confirm they can come off.</p><a href="https://www.ontario.ca/laws/regulation/070213">Ontario Fire Code · 6.5.6.1 ↗</a></aside>'
(root/'Notes.html').write_text(page('Rikki’s design notes',notes,''))
