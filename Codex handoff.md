# Codex handoff

A furnished design pitch for August's apartment. It's built from Blender renders, made by headless Python scripts, plus local HTML pages. Open `Start here.html` to browse.

Open tasks are in [Codex to do.md](Codex%20to%20do.md).

## Latest session (Claude Code, Dec 2026)

Picked up from Codex. Everything below this section is older and may be out of date where it disagrees with this one.

### What changed
- **Living room**
  - C table: realistic oiled white oak with waterfall grain, a bit darker (`arm_oak.py`).
  - Wall lamp hotspot moved off the lamp head onto the arm (`rooms.js`).
  - The silver floor lamp ref now uses `refs/furniture items/living room/chrome floor lamp crop.jpg`.
- **Dining nook**
  - Ceiling: only the pendant hookup is left. The recessed trims and spots are hidden, and the hookup sits over the Akari cord.
  - Curtains: like the living room sheers, but almost fully open and fairly transparent (`dining_options.py`, `sheers()`).
  - Top silver bar shelf: a large, bushy money tree in a muted stone bowl. Refs are in `refs/furniture items/dining nook/plant/`.
  - Limes: new `limes.py`. A rigid-body drop settles 13 limes in the bowl, with slightly yellow-brown variation and a pitted peel.
  - Coffee bar lamp copy: "Pick a fun, architectural lamp for here. This one's just an example."
  - The Akari note now says it's expensive and Rikki can find a cheaper similar one.
  - New "Keep the table small" copy (24″ to 30″ across, 12″ to 15″ radius), plus a to-scale plan diagram section ("How big is too big", `nook_plan()` in `build_tour.py`).
- **Notes.html**
  - The warmth note is split into two bonus points. "Where I'd bring in warmth" covers natural fibres, plants, wood, lots of lamps and Wi-Fi bulbs. "Respect the building" covers mixing in vintage pieces that still suit the modern architecture, using the burl cabinet as the example.
- **Building shell** (`living_rug.py`, runtime edits to `Bistro.blend`)
  - The bulkhead is one height (94″) everywhere, from the maintenance closet over the hallway and kitchen to the nook, matching the listing photo.
  - Kitchen upper cabinets run up to meet it.
  - The nook bulkhead ends on the vent wall and leaves a gap of full-height ceiling before the hallway corner, as in the listing close-up.
  - A flush ceiling light was added in the entry hallway by the front door. It's off by day and dimmed on at night.
- **Day/Night**
  - New `night.py`:
    - Daylight is off, with a dark sky and a low-key lit city outside.
    - The lamps and shelf LEDs are warmer and brighter.
    - Sheer glow is off.
    - The coffee bar lamp gets a downward pool of light on the burl top.
    - Two track heads aim into the living room, and the two kitchen heads are soft.
  - The header switch in `nav.js` now swaps every render under `Selections/` for its copy under `Selections/Night/`. It only swaps pictures; the site never goes dark mode.

### How to render
- `blender -b -P living_rug.py -- site` renders all 31 site pictures from one scene (about 75 s each). Add `night` to write them to `Selections/Night/`, `test` for quick low-res, or `only=<part of filename>` to filter.
- `-- night-preview shot=<view>` renders a night preview to `Layout studies/Previews/Refinements/`.
- After changing copy, run `python3 build_tour.py` to rebuild the pages.
- `living_rug.py` has a leftover `match` flag that runs a scratch file outside the repo. It's safe to delete.

### More user preferences from this session
- Show previews and get approval before any full or variant render batch.
- Write page copy in Rikki's own voice, and don't add claims she never made.
- Bedroom and bathrooms are low priority for now.

## How the user wants things done

- **Page copy:** keep it very short. No explanatory paragraphs, disclaimers or "estimated" caveats.
- **References:** keep every reference photo the user gives on its room page, plus a comparable product link August can buy. Don't attach a photo the user says not to (the lime bowl photo was left off on purpose).
- **Renders:** while a design is being refined, render only the default setup. Render the variants only after the user confirms.
- **Blocked files:** if a file can't be read (macOS blocks `~/Downloads`), run `open refs/raw` and ask the user to drop it there.
- **Recommendations:** give one direct recommendation. Avoid em dashes.

## Site structure

- `nav.js` is the shared top bar. Every page outside `Archive/` loads it.
  - It draws in a shadow root and is fixed to the top, so page CSS can't change it.
  - Edit the `rooms` and `studies` lists at its top to add pages.
  - Rooms appear in walk order: Entry, Kitchen, Dining nook, Living room, then Bedroom and Bathroom, which show dimmed because they have no pages yet.
  - Older work sits under "Earlier studies ▾". "Site notes" links to `Reference board.html`.
- `Start here.html` is the tour of the unfurnished apartment. Its room descriptions were blanked on purpose.
- The room pages are in `Layout studies/Selections/`:

| Page | File | Script that renders it |
|---|---|---|
| Entry (desk) | `desk.html` | `bistro.py` |
| Kitchen | `kitchen.html` | uses older renders (`Layout studies/Jonathan/…`) |
| Dining nook + coffee bar | `index.html` (`coffee.html` redirects to `index.html#coffee`) | `bistro.py` |
| Living room | `living.html` | `living_rug.py` |

- `Design pitch notes.md` holds the pitch text.
- The disclaimers and "check before ordering" lines were removed across the site.

## Rendering

All coordinates are plan inches. `P(x,y,z)` converts them to Blender metres and flips y.

- **`bistro.py`** opens `Layout studies/Jonathan/Height study/Layout L - 9ft.blend` and builds the entry desk, dining table, coffee bar, pendant and limes.
  - `blender -b -P bistro.py` renders quick tests to /tmp at 500×400.
  - `blender -b -P bistro.py -- finish` renders at 1100×880 into `Layout studies/Selections/` and saves `Bistro.blend`.
  - Add `coffee` (Coffee bar and Espresso only) or `dining` (Bistro, Detail, Nook, Coffee bar) to render fewer views.
- **`living_rug.py`** opens `Bistro.blend`, so re-run `bistro.py finish` first if the dining or coffee bar changed. It adds the rug, sofa colour, art, lamp, arm table and shelf wall.
  - `blender -b -P living_rug.py` renders quick tests to /tmp.
  - `blender -b -P living_rug.py -- finish` renders the default setup into `Layout studies/Selections/Living/`: Sofa, From the kitchen and Shelves, named `{view} - Tolomeo lamp.png`.
  - `-- finish all` renders every sofa colour × art option, named `{view} - {colour} - {art} - {lamp} lamp.png`. The page doesn't use those names yet.
  - `eket105` switches back to the 3 × 2 floating EKET.

## By room

### Entry: desk by the front door (`desk.html`)
- **Desk:** a 48″ × 15¾″ white desktop on a JOY worker frame, pushed against the closet wall. The desk faces the window, and the plan SVG on the page matches.
  - Reference: `refs/furniture items/white standing desk.PNG`.
  - Comparable: [JOY worker Mini](https://www.amazon.ca/dp/B0F9L3GC9W), which is only 31½″ wide. Dimensions are on [dipp.ca](https://dipp.ca/products/B0F9L3GC9W).
- **Monitor and chair:** a 27″ monitor on a white arm, and a black mesh chair.
- **Wall light:** an oak and concrete Japandi sconce, centred on the closet wall. It's flipped to shine toward the desk.
  - Reference: `Layout studies/Selections/light.avif`.
  - Product: [Amazon B0F31TJ5JX](https://www.amazon.ca/Japanese-Concrete-Fixture-Japandi-Bedroom/dp/B0F31TJ5JX).

### Kitchen (`kitchen.html`)
- An all-white kitchen with handleless fronts, a 12″ induction hob, a 24″ oven and microwave, and a white track light.
- Uses the older renders only. Nothing new has been modelled.
- References: the four photos in `refs/misc/` (`1fd403…`, `5c04ac…`, `67b362…`, `8e33de…`).

### Dining nook: "Breakfast by the window" (`index.html`)
- **Table:** a 30″ Carrara tulip table pushed up to the window, at `x,y=310.5,88`.
  - Reference: `Layout studies/Selections/IMG_5671.PNG`.
  - Product: [France & Son](https://franceandson.ca/products/carrara-marble-tulip-pedestal-dining-table-round).
- **Chairs:** two West Elm café chairs, shown darker than the linked Acorn finish ([West Elm](https://www.westelm.ca/products/classic-cafe-dining-chair-walnut-h2099/)).
  - The earlier Acorn version is at `Selections/Acorn/index.html`.
- **Pendant:** an Akari 16A rice-paper pendant, 20½″ × 11″, at the existing hookup `301,88` ([Finnish Design Shop](https://finnishdesignshop.com/en-ca/product/akari-16a-pendant)).
- **Limes:** a low, wide, greenish-white stoneware bowl with muted, uniform limes. The user's lime photo was deliberately not saved or shown.
- **Coffee bar:** a dark burl cabinet, 32″ × 17″ × 33″, with two doors, chrome trim and a black plinth. It's described as a modern mid-century shape to find on [Facebook Marketplace](https://www.facebook.com/marketplace/toronto/search?query=burl%20cabinet).
  - References: `refs/furniture items/coffee bar/` holds `burl 1 showroom.jpg`, `burl 2 brass base.jpg`, `burl 3 rounded.jpg`, `burl 4 four door.jpg`, and `burl 5 chrome credenza (favourite).jpg` (the main one).
- **Espresso:** a polished La Pavoni Cellini Evolution and a grinder placed close beside it ([coffeeaddicts.ca](https://coffeeaddicts.ca/products/la-pavoni-cellini-evolution)).
  - Reference: `coffee bar/espresso inspo.webp`.
- **Lamp:** a ribbed smoked-glass dome on a short black post with a black arm, angled and set in from the edge on the cabinet. Comparable: [Simons Moon lamp](https://www.simons.ca/en/decor/lighting/desk-lamps/moon-lamp--20829-25201301).
  - Reference: `coffee bar/lamp glass dome.webp`.
- **Art:** the dog and beer painting, 12″ × 15¾″, in a white frame with a slim mat and glass, centred on the visible wall at `fx=305.5`.
  - Image: `refs/furniture items/art/dog and beer painting.jpg`. This is the user's newer photo, which came via `raw/2b73410d….png`. The old photo is kept as `… (old photo).jpg`.

### Living room (`living.html`)
The page shows one settled setup with three view tabs: Sofa, From the kitchen and Shelf wall.

- **Rug:** an olive viscose-look rug in a silky, hand-loomed style, about 82″ × 77″. It's centred under the sofa corner (x 175–257, y 17.5–94.5), the same spot the Manhattan and style studies used.
  - Product: [CB2 Kole](https://www.cb2.ca/kole-olive-green-solid-performance-nylon-area-rug-8x10/s244978).
  - Look reference: `refs/furniture items/living room/brown velvet sofa green rug (favourite).jpg`.
- **Sofa:** SKEJBY corner sofa recoloured charcoal gray, nearly black.
  - Design notes: dense, low and modular. Low keeps the ceiling feeling higher and the window in view, and dense cushions look tidier in a small room.
  - The script also has Brown and Oatmeal, which aren't rendered.
  - Product: [JYSK SKEJBY](https://www.jysk.ca/skejby-modular-corner-sofa-beige.html).
- **Sofa inspiration strip:** all in `refs/furniture items/living room/` unless a path is given.
  - `brown velvet sofa green rug (favourite).jpg`
  - `brown leather sofa green rug.jpg`
  - `cream boucle modular.jpg`
  - `black leather sectional.jpg`
  - `castlery jonathan.jpg` ([Castlery](https://www.castlery.com/ca/products/jonathan-corner-sofa))
  - `gus modern nest.jpg` ([Gus Modern](https://gusmodern.com/en-us/collections/nest-modular-collection))
  - `refs/furniture items/sofa.PNG`
  - `refs/skejby-sofa/3680081_2_6be3db98.jpg`
- **Art:** about 54″ wide, centred over the sofa on the bedroom wall (x=166).
  - The default is the bull (`refs/furniture items/art/drool bull.jpg`) in a white frame with glass and a white mat.
  - The alternative, not rendered, is the blue greyhounds (`drool blue greyhounds.jpg`) in a black frame with a white mat.
  - Both are from [Drool Art](https://drool-art.com/). The frame glass is hidden in the steep kitchen view, where it turns into a mirror.
- **Lamp:** a slim chrome articulated floor lamp in the Tolomeo style, at the sofa end by the kitchen. It has no counterweight arm.
  - Reference: `living room/chrome floor lamp.PNG`.
  - Products: [Artemide Tolomeo Mini](https://grshop.com/artemide-tolomeo-mini-floor-lamp.html), with [IKEA ISJAKT](https://www.ikea.com/ca/en/p/isjakt-led-floor-uplighter-reading-lamp-dimmable-nickel-plated-70459716/) as the cheaper option.
  - The 265 wall lamp was dropped (see the to-do list).
- **Arm table:** a solid wood C on its side. The foot sits on the floor and slides under the arm, an upright runs up the outside, and the top lies over the arm. It sits near the arm's front edge, by the lamp.
  - Product: [Wayfair Curnin](https://www.wayfair.ca/fr/mobilier/pdp/millwood-pines-table-de-bout-en-c-en-bois-massif-curnin-c110656085.html).
  - Design note: an arm table instead of a coffee table, to save space, though a coffee table could fit.
- **Shelf wall:** the corner wall by the slider, 44.6″ (113 cm), column face x=313.1, y 0–44.6.
  - Cabinet: a white [EKET with legs](https://www.ikea.com/ca/en/p/eket-storage-combination-with-legs-white-wood-s79388003/), 70 × 35 × 80 cm, with two doors and birch legs.
  - Shelves: one 80 cm white BOAXEL bay with four shelves holding books, magazine files, vases and a basket. A small white-framed print and a bowl sit on the cabinet.
  - No TV.
  - References: in `living room/`, `boaxel shelves over cabinets (favourite).jpg`, `boaxel media wall 1.jpg` and `boaxel media wall 2.jpg`.
- `refs/furniture items/living room/boucle bed.jpg` is saved for the Bedroom page, which doesn't exist yet.

## Loose ends

- The 265 wall lamp needs an accurate model (in `Codex to do.md`).
- Bedroom and Bathroom pages haven't been made (low priority).
- Sofa colour and art pickers were removed from `living.html` until the user confirms which variants to render.
- `refs/raw/` is the user's drop folder. Its files have been copied into the `refs/furniture items/…` folders above.
