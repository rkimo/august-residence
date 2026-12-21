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
def href(src):return quote(src,safe='/-.')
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
 camera='data-camera="From the kitchen"' if controls is True else ''
 return f'''<div class="tour"><div class="bar"><h1>{title}</h1>{choices if controls is True else controls or ''}</div><div class="stage"><a class="photo" {camera} href="{href(img)}"><img fetchpriority="high" src="{href(img)}" alt="{caption}"></a>{dots}<div id="detail" class="tip" hidden><a></a><span></span></div></div><div class="row"><span>{caption}</span><button type="button" class="more" onclick="this.closest('.tour').querySelector('.photo').click()">Full image ↗</button></div></div>'''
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
s+='''<section id="sofa" class="feature">'''+photo(living('Sofa'),'SKEJBY sofa','data-camera="Sofa"')+'''<article><h2>Keep the view</h2><p>A 64 cm back keeps the windows in sight from the kitchen. Firm, fixed cushions hold their shape in a room you see as soon as you walk in.</p><p><strong>JYSK SKEJBY · 215 × 186 cm</strong><br>I used the exact measurements of two corner seats and one end seat from JYSK Canada for this layout. Their SKEJBY comes in beige, but I’ve shown it here in charcoal, with folded seams like the Castlery Jonathan. There are lots of sofas with this look, so if you like the charcoal, I could find you a similar configuration in that colour.</p>'''+buy(('Two corners · CAD $798 regular','https://www.jysk.ca/skejby-2-seater-modular-sofa-beige.html'),('End seat · priced separately',L[1]))+'''<div class="samples">'''
for img,name,url in [('../../refs/skejby-sofa/SKEJBY room.jpeg','SKEJBY',L[1]),(R[4],'Castlery Jonathan',L[13]),(R[5],'Gus Nest',L[14])]:
 s+='<div>'+photo(img,name)+f'<a href="{url}" target="_blank" rel="noopener">{name} ↗</a></div>'
s+='</div></article></section>'
s+='<section class="feature" id="materials"><div class="finishes">'+photo(R[0],'Olive rug inspiration')+photo(living('Materials'),'Charcoal upholstery and the olive rug')+'</div><article><h2>Olive and charcoal</h2><p>The rug catches the window light as you move around the room. The soft sheen sets the olive apart from the grey-brown floor and matte upholstery.</p><p>Shown at 82″ × 77″.</p>'+buy(('Similar finish · CB2 Kole',L[0]))+'</article></section>'
s+='<section id="art"><div class="bar"><h2>Art and light</h2>'+choices+'</div><div class="feature" id="lighting">'+photo(living('From the kitchen'),'Artwork and light comparison','data-camera="From the kitchen"')+'<article><div class="finishes">'+photo('../../refs/furniture items/art/drool bull.jpg','Bull','id="print"')+photo('../../refs/furniture items/living room/chrome floor lamp crop.jpg','Chrome floor lamp','id="lampref"')+'</div><h3 id="framing">Bull · white frame</h3><p>One 54″ print with a wide white mat.</p>'+buy(('DROOL',L[2]))+'<br><h3 id="lightname"></h3><p id="lightnote"></p><div id="floorbuy">'+buy(('Artemide',L[3]),('IKEA alternative',L[4]))+'</div><div id="wallbuy" hidden>'+buy(('Flos 265 Small · 150 cm arm','https://flos.com/en/wo/265-small/M-265-small.html'))+'</div></article></div></section>'
s+='<section class="items">'+item('table',living('Arm table'),'A table over the arm','A wooden C slides under the sofa. There’s room for a coffee table, but this keeps the centre open.',('Curnin at Wayfair',L[5]))+item('shelves',living('Shelves'),'The shelf wall','White storage blends into the wall. A tall opening for the bonsai, a narrow one for the speaker.',('EKET · 70 cm',L[6]),('BOAXEL · 80 cm',L[7]),('MITTLED',L[8]))+'</section>'
s+='<section class="items three">'+item('bonsai',living('Shelf detail'),'A little greenery','A miniature bonsai below, a trailing plant above.',('Bonsai',L[11]),('Pothos',L[12]))+item('matches',living('Objects'),'Collected over dinner','Restaurant matchboxes in a silver dish beside a green dome lamp.',('Similar lamp',L[10]))+item('books',living('Books'),'Glass and black metal','A clear speaker keeps the narrow shelf feeling open.',('Transparent speaker',L[9]))+'</section>'
s+=feature('curtains',living('Curtains'),'A clean S-wave','White sheers on a ceiling track. The fabric needs enough body to hold each fold.',('Rikki’s design notes','../../Notes.html'))
s+=inspire([R[i] for i in [0,1,2,3,6,8,9,10,11,12,13,14]]+['../../refs/furniture items/inspo/sheen rug - wool viscose organic solid.PNG','../../refs/furniture items/inspo/Jonathan-Left-Arm-Sofa.avif','../../refs/furniture items/inspo/martinnmet_jonathanchaise.avif'])
save('living','Living room',s)
D=links('desk')
entry_choices='<div class="switches"><div class="group" role="group" aria-label="Entry view" data-pick="entry"><button aria-pressed="true">Looking in</button><button aria-pressed="false">Desk nook</button></div></div>'
s=hero('Entry','Entry.png',[(39,51,'Standing desk','A 48″ white top facing the window.','desk'),(51,34,'Monitor','A white arm frees up the shallow desktop.','setup'),(18,16,'Wall light','Oak and a stone-look shade.','light'),(61,69,'Chair','Black mesh with space to swivel.','plan')],'From the front door',entry_choices).replace('class="pin"', 'class="pin" hidden')
s+=feature('desk','Office.png','White against white','A white frame and desktop blend into the trim. The top spans the window at 48″ × 15¾″. The JOY worker Mini is a narrower 31½″ option.',('JOY worker Mini',D[0]),('Dimensions',D[1]))
s+='<section class="items">'+item('setup','Setup.png','Room for a keyboard','A side-mounted arm lifts the 27″ screen above the closed MacBook.')+item('light','Lamp.png','Light from the left','A small oak sconce on the closet wall angles toward the desk.',('Wall light',D[2]))+'</section>'
s+='<section id="plan" class="feature">'+re.search('<svg.*?</svg>',read('desk'),re.S)[0]+'<article><h2>At the door</h2><p>The chair faces the window and rolls back into the hall.</p></article></section>'
s+=inspire(sources('desk')+['light.avif'])
save('desk','Entry',s)
s=hero('Kitchen','Kitchen/Kitchen.png',[(32,50,'Fridge','24″ stainless steel with a bottom freezer.','fridge'),(49,48,'Cabinets','All-white IKEA kitchen · About CAD $5,500–$8,000 including appliances and finishes, before labour, delivery and tax.','white'),(63,62,'Cooking','Four induction zones over a compact oven.','hob'),(50,79,'Lighting','A line of light under the cabinets.','fridge')],'From the living room')
s+=feature('white',sources('kitchen')[0],'An all-white IKEA kitchen','I know this looks really simple, but the living space is so small and the kitchen is basically part of the living room. That’s why I’d want it to blend in as much as possible.</p><p>I’d go with plain white VALLSTENA fronts, white laminate counters and a white backsplash.</p><p><strong>Roughly CAD $2,000–$3,000</strong><br>For SEKTION cabinets, fronts, hardware and counters.</p><p><strong>Roughly CAD $5,500–$8,000 total</strong><br>That includes the cabinets and counters above, plus a fridge, integrated dishwasher, induction cooktop, built-in oven, microwave, sink, faucet and a simple white tile backsplash. Both estimates exclude labour, delivery and tax.',('IKEA cabinet pricing','https://www.ikea.com/ca/en/rooms/kitchen/kitchen-front-gallery-pubd2a6ecd0/'),('JÄRSTORP countertop','https://www.ikea.com/ca/en/p/jaerstorp-countertop-white-laminate-00589655/'))
s+='<section class="items">'+item('hob','Kitchen/Cooktop.png','Four zones in 24 inches','The induction top, oven and microwave share one width.')+item('fridge','Kitchen/Fridge and toe light.png','Steel and warm light','A 24″ freestanding fridge with a bottom freezer. A warm strip under the toe kick lights the floor.')+'</section>'
s+=feature('track',living('Track'),'A finer line','A slim white track blends into the ceiling.',('Rikki’s design notes','../../Notes.html'))
s+=inspire(sources('kitchen'))
save('kitchen','Kitchen',s)
T=links('index');I=sources('index')
wall_choices='<div class="switches"><div class="group" role="group" aria-label="Above the coffee bar" data-pick="wall"><button aria-pressed="true">Painting</button><button aria-pressed="false">Bar shelves</button></div></div>'
def preview(name):return 'Dining/'+name+'.png'
wide=preview('Dining - painting')
def pair(markup,alt):
 return markup.replace('class="photo"',f'class="photo" data-shelves="{href(alt)}"',1)
s=pair(hero('Dining nook',wide,[(54,58,'Bistro table','30″ marble top on a single pedestal.','table'),(44,65,'Chairs','Two curved backs in dark brown.','chairs'),(59,34,'Paper pendant','Akari 16A at the ceiling hookup.','pendant'),(87,65,'Coffee bar','Dark burl, chrome trim and a black plinth.','coffee'),(86,36,'Painting','A dog, a beer and a slim white frame.','painting')],'From the sofa',wall_choices),preview('Dining - shelves'))
s+=pair(feature('table',preview('Bistro - painting'),'Keep the table small','This one’s really important. It needs to be a small bistro table. The round table you have now is too big for the nook.</p><p><strong>24″ to 30″ across</strong> (a 12″ to 15″ radius). Any bigger and the nook feels crowded.</p><p>The one shown is a 30″ Carrara top on a white tulip base, so both chairs can tuck in.',('France &amp; Son · CAD $1,927',T[0])),'Bistro.png')
def nook_plan():
 # Top-down plan of the nook, to scale (1″ = 5 px), from the model. Window at the top.
 X=lambda y:(y-40)*5+20; Y=lambda x:(334-x)*5+30
 cx,cy=88,313
 def circle(d,cls):return f'<circle cx="{X(cx)}" cy="{Y(cy)}" r="{d*2.5}" class="{cls}"/>'
 def chair(y0,y1):return f'<rect x="{X(y0+1)}" y="{Y(313)}" width="{(y1-y0-2)*5}" height="{18*5}" rx="10" class="chair"/>'
 return ('<svg class="plan" viewBox="0 0 600 420" role="img" aria-label="Top-down plan of the dining nook comparing 24, 30 and 36 inch round tables">'
  '<style>.plan{width:100%;height:auto;font:16px -apple-system,Arial,sans-serif}.plan text{fill:#24261f}.plan .win{stroke:#9fb9c4;stroke-width:6}.plan .wall{fill:#d9d7cf}'
  '.plan .bar{fill:#6b4a33}.plan .chair{fill:#7a5640;opacity:.85}.plan .t30{fill:#eeebe4;stroke:#24261f;stroke-width:1.5}.plan .t24{fill:none;stroke:#69764b;stroke-width:2;stroke-dasharray:6 5}'
  '.plan .t36{fill:none;stroke:#b0563f;stroke-width:3;stroke-dasharray:7 5}.plan .r{stroke:#24261f;stroke-width:1.2}.plan .muted{fill:#7b7c74}</style>'
  f'<line x1="{X(47)}" y1="{Y(330)}" x2="{X(145)}" y2="{Y(330)}" class="win"/><text x="{X(96)}" y="{Y(330)-12}" text-anchor="middle" class="muted">Window</text>'
  f'<rect x="{X(40)}" y="{Y(332)}" width="{(44.6-40)*5}" height="{(332-313)*5}" class="wall"/>'
  f'<rect x="{X(130)}" y="{Y(319.7)}" width="{17*5}" height="{32*5}" class="bar"/><text x="{X(138.5)}" y="{Y(287)+18}" text-anchor="middle" class="muted">Coffee bar</text>'
  +chair(60,80)+chair(96,116)+circle(36,'t36')+circle(30,'t30')+circle(24,'t24')
  +f'<line x1="{X(cx)}" y1="{Y(cy)}" x2="{X(cx+15)}" y2="{Y(cy)}" class="r"/><circle cx="{X(cx)}" cy="{Y(cy)}" r="2.5"/>'
  f'<text x="{X(cx+7.5)}" y="{Y(cy)-6}" text-anchor="middle">15″</text>'
  f'<g transform="translate(24,340)"><circle cx="8" cy="0" r="8" class="t24"/><text x="26" y="5">24″ · 12″ radius · fine</text>'
  f'<circle cx="8" cy="24" r="8" class="t30"/><text x="26" y="29">30″ · 15″ radius · shown, the most I’d go</text>'
  f'<circle cx="8" cy="48" r="8" class="t36"/><text x="26" y="53">36″ · 18″ radius · too big</text></g>'
  '</svg>')
s+='<section class="feature" id="size"><div>'+nook_plan()+'</div><article><h2>How big is too big</h2><p>Drawn to scale from above. Anything over 30″ across squeezes the chairs against the coffee bar and into the walkway.</p></article></section>'
s+='<section class="items">'+item('chairs','Detail.png','Classic Café','Two West Elm chairs, shown in a deeper brown than Acorn. The wood is a little warmer than the grey-brown floor.',('West Elm · Acorn',T[1]))+pair(item('pendant',wide,'Akari 16A','A 20½″ paper lantern hangs from the existing ceiling point. It’s expensive, but I can find you a similar one for less.',('Finnish Design Shop',T[2])),preview('Dining - shelves'))+'</section>'
s+=pair(feature('coffee',preview('Barware - painting'),'The coffee bar','Look for a vintage burl cabinet with straight sides and thin chrome trim. The grain brings warmth to the white nook. Aim for 32″ wide × 17″ deep × 33″ high.',('Burl cabinets on Marketplace',T[3])),preview('Barware')).replace('<article>','<article>'+wall_choices)
s+='<section class="items three">'+pair(item('espresso',preview('Espresso - painting'),'The espresso machine','Polished steel and a grinder, side by side.',('La Pavoni Cellini Evolution',T[4])),'Espresso.png')+item('moon',I[7],'A fun lamp','Pick a fun, architectural lamp for here. This one’s just an example.',('Example · Simons Moon lamp',T[5]))+'<div id="painting"><div data-variant="1" hidden>'+item('glassware','IMG_5674 2.PNG','Bar shelves','Two slim steel shelves, blue glasses and a small money tree.')+'</div><div data-variant="0">'+item('dog',I[8],'Dog and beer','A slim white frame and mat. 16¼″ × 20″ overall.')+'</div></div></section>'+inspire(I[:7]+['IMG_5674 2.PNG'])
save('index','Dining nook',s)
base='Layout%20studies/Selections/'
import json
views=['Entry.png',living('From the kitchen'),wide,'Kitchen/Kitchen.png','Living/Sofa - Greyhounds - 265 Small.png',living('Shelves')]
views+=sorted(f.relative_to(sel/'Night').as_posix() for f in (sel/'Night').rglob('*.png') if f.relative_to(sel/'Night').as_posix() not in views and (sel/f.relative_to(sel/'Night')).is_file())
def label(file):
 names={'Entry':'Looking in','From the kitchen':'Living room','Dining - painting':'Dining nook','Dining - shelves':'Dining nook · Shelves','Barware - painting':'Coffee bar','Barware':'Coffee bar · Shelves','Bistro':'Bistro · Shelves','Espresso':'Espresso · Shelves','Nook':'Dining window','Detail':'Table detail','Lamp':'Desk light','Setup':'Monitor','Office':'Workstation'}
 name=Path(file).stem.removesuffix(' - Tolomeo lamp')
 return names.get(name,name.replace(' - ',' · '))
options=html.escape(json.dumps([(file,label(file)) for file in views]))
s='<div class="bar homebar"><div class="home-links"><a href="#rooms">Browse rooms ↓</a><a class="more" href="Notes.html">Rikki’s design notes ↗</a></div></div>'
s+=f'''<section id="featured" aria-label="Apartment gallery" data-views="{options}">
<a class="photo" href="{base}Entry.png"><img src="{base}Entry.png" alt="Looking in" fetchpriority="high"></a>
<div class="controls"><span class="scene-name">Looking in</span><div class="transport"><button class="prev" aria-label="Previous photo">←</button><span class="count"></span><button class="next" aria-label="Next photo">→</button><button class="auto">Pause</button></div><button aria-controls="picker" aria-expanded="false" class="pick-edit" hidden>Choose photos</button></div>
<div class="picks" id="picker" hidden><label>Selected photos <input class="pick-list" readonly onclick="this.select()"></label><div class="grid"></div><div class="pick-actions"><span class="save-note">Saved in this browser</span><button class="reset">Reset to defaults</button><button class="done">Done</button></div></div>
</section><script defer src="featured.js"></script><div class="home" id="rooms">'''
for title,file,img in [('Entry','desk','Desk.png'),('Kitchen','kitchen','Kitchen/Kitchen.png'),('Dining nook','index',wide),('Living room','living',living('From the kitchen'))]:
 s+=f'<a href="{base}{file}.html"><div class="photo"><img src="{base}{href(img)}" alt=""></div><h2>{title}</h2></a>'
for title,src in [('Bedroom','renders/August - Bedroom.png'),('Bathrooms','renders/August - White bathroom.png')]:
 s+=f'<article class="soon-room"><img loading="lazy" src="{href(src)}" alt=""><h2>{title}<span>Coming soon</span></h2></article>'
s+='</div><section class="row"><a href="Unfurnished.html">Original apartment &amp; floor plan ↗</a><a href="Reference%20board.html">Listing photos ↗</a></section>'
for homepage in ('Start here.html','index.html'):
 (root/homepage).write_text(page('August’s apartment',s,''))
def render(name):return 'Layout studies/Selections/'+name
priorities=[
 ('paint','Patch the holes and paint','I’d go with builder’s white. It’s clean and modern, which suits the condo.',[(render('Kitchen/Kitchen.png'),'White walls and kitchen fronts')]),
 ('glass','Clean the windows','',[(render(living('From the kitchen')),'The view from the kitchen')]),
 ('waves','Get the curtains right','I’m very particular about this one. White sheers on a ceiling track, with enough weight to hold that S-curve even when they’re open. That’s what makes them look so clean and modern.',[(render(living('Curtains')),'White sheers on a ceiling track')]),
 ('track','Change the kitchen track light','The current one really dates the kitchen. I’d swap it out early for a slim white track with small, simple heads.',[('refs/his unit/02-kitchen__IMG-C7322280_8.jpg','Original kitchen track'),(render(living('Track')),'Slim white track')]),
 ('white','If it’s not a feature, I’d keep it white','It’s a small space. If a piece is mostly there to do a job, or it’s going somewhere that already feels crowded, I want it to blend into the wall. That’s why I’d go white for the desk and the whole kitchen. Same idea with the powder room sink. Just white and chrome.',[('refs/furniture items/white standing desk.PNG','White standing desk'),('refs/IMG_5667.PNG','White basin and chrome plumbing')]),
 ('guards','Remove the sprinkler guards if permitted','I’d like those little cages gone. I’ve seen other units without them, and the ceiling looks so much cleaner. If management and the building’s fire protection contractor confirm they can come off, I’d have the contractor remove them.',[('refs/other units - same footprint/IMG-C11963983_13.webp','Sprinkler guard in another unit, above the powder room doorway')]),
 ('ceiling','Smooth out the popcorn ceilings','This isn’t urgent, but since we’ll already be renovating and painting, it might make sense to smooth out the popcorn ceilings while we’re at it.',[(render(wide),'Smooth ceiling in the dining nook study')]),
 ('warmth','Where I’d bring in warmth','I know you want the place to feel warmer and more organic. I’d bring that in with natural fibres, plants and wood. Also lots of variety in lighting, so lots of lamps and warm light. I’d get Wi-Fi light bulbs so you can adjust them all to your liking.',[('refs/furniture items/inspo/sheen rug - wool viscose organic solid.PNG','Wool and viscose rug'),('refs/furniture items/living room/IMG_5679 2.PNG','A small bonsai'),(render(living('Arm table')),'Oak C table')]),
 ('modern','Respect the building','The building is really modern. Definitely bring in vintage pieces and things from other eras and mix them in, but each one should still have something that matches the architecture. The burl cabinet is a good example. The grain gives it that vintage feel, and the clean, straight lines make it look right at home in a modern condo.',[('refs/furniture items/coffee bar/burl 5 chrome credenza.jpg','Burl cabinet with clean, straight lines')])]
notes='<div class="priorities"><h1>Rikki’s design notes</h1><ol>'
for i,(key,title,copy,images) in enumerate(priorities):
 number='Bonus' if key in ('ceiling','warmth','modern') else str(i+1).zfill(2)
 photos=''.join(photo(path,alt) for path,alt in images)
 paragraph=f'<p>{copy}</p>' if copy else ''
 notes+=f'<li id="{key}"><strong>{number}</strong><div><h2>{title}</h2>{paragraph}</div><div class="examples">{photos}</div></li>'
notes+='</ol></div>'
(root/'Notes.html').write_text(page('Rikki’s design notes',notes,''))

from web_images import optimize
optimize()
