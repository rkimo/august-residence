# August’s apartment

[Open the apartment tour](https://rkimo.github.io/august-residence/) · [Living room](https://rkimo.github.io/august-residence/Layout%20studies/Selections/living.html)

August, start with the tour. Use Day and Night to compare the lighting. Tap the plus signs for details. You can switch the living room art and lamp independently, and try the painting or shelves above the coffee bar.

The apartment is modeled from the one-bedroom plan and listing photos. The floor plan guided the layout, and the photos helped with finishes, ceiling drops and details like the angled powder room wall. Some photos are from comparable units. Check critical clearances in person before ordering anything custom.

## Make your own version

If you have write access, clone this repo and create a branch. Otherwise, fork it on GitHub first and use your fork’s URL below.

```sh
git clone https://github.com/rkimo/august-residence.git
cd august-residence
git switch -c august/design
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://localhost:8000/). You can also open `index.html` directly. No Blender installation is needed to browse or edit the site. Your branch has its own files. The shared tour stays on `main`.

## Where the model lives

**Open [August furnished.blend](https://github.com/rkimo/august-residence/raw/refs/heads/main/August%20furnished.blend) first.** You can download it directly or find it in the root of your clone. It’s a standalone daylight snapshot with the bull print, floor lamp and dining painting. Press Numpad 0 for the view from the kitchen. Save a copy before experimenting.

This repo also contains the source scenes and scripts that assemble the tour. The website displays still images, so editing a Blender file won’t change the website until you render and rebuild.

| Start here | What you get |
| --- | --- |
| [Bistro.blend](Layout%20studies/Selections/Bistro.blend) | The furnished base, including the shell, kitchen, desk, dining nook, coffee bar and sofa. Open this in Blender for a first look. |
| [living_rug.py](living_rug.py) | The final scene setup for the website. It opens Bistro.blend, adjusts the shell and kitchen, adds the rug, charcoal upholstery, art, lamps and shelving, and chooses the camera. |
| [August Apartment.blend](August%20Apartment.blend) | An earlier unfurnished model. Useful for exploring the original layout. |

The base file was checked in Blender 5.3.1. The coffee bar painting has a machine-specific path. Before regenerating the scene on a new computer, open Bistro.blend. In Blender, use **File → External Data → Find Missing Files** and select `refs/furniture items/art/`. Look for `dog and beer painting.jpg`. Use **Pack Resources** and save Bistro.blend on your branch so the scripts load the repaired file. Packing the base alone won’t add the scripted furnishings.

<details>
<summary>Recreate the furnished snapshot from the repo</summary>


On your branch, open `living_rug.py`. Inside the `site` section, immediately **before** the line starting with `t=time.time();bpy.ops.render.render`, insert this block at the same indentation as that line. The script uses one space per level, so the first line below has two leading spaces.

```python
  if 'snapshot' in sys.argv:
   for obj in sc.objects:
    if obj.hide_render:
     obj.hide_set(True)
   bpy.ops.file.pack_all()
   bpy.ops.wm.save_as_mainfile(filepath=str(root/'August furnished - rebuilt.blend'))
   sys.exit(0)
```

Run this from the repo root with Blender on your PATH. On macOS you can replace `blender` with `/Applications/Blender.app/Contents/MacOS/Blender`.

```sh
blender -b -P living_rug.py -- site snapshot "only=From the kitchen - Tolomeo lamp.png"
```

This optional edit saves the first matching setup before rendering. Use a fresh filename if you want another version. The example selects daylight, the bull print, the floor lamp and the dining painting. Add `night` for the evening setup. The file is a snapshot. Future script runs still start from Bistro.blend.

</details>

## Edit the tour

- **Room text, links, homepage and design notes** live in [build_tour.py](build_tour.py). It generates the HTML pages and reads reference links from `Archive/Before room tour/`. Keep that folder.
- **Homepage slides** are listed in [featured.js](featured.js). The hidden `#edit-gallery` picker saves a browser-local draft. Edit `lineup` to change the shared selection.
- **Navigation and lighting switch** live in [nav.js](nav.js). **Photo controls and styling** live in [rooms.js](rooms.js) and [rooms.css](rooms.css).
- **Furniture and lighting** are split across `bistro.py`, `shelf_corner.py`, `arm_oak.py`, `dining_options.py`, `limes.py` and `night.py`. Model coordinates are in inches. The helper `P(x,y,z)` converts them to metres and reverses the Y axis.

After changing the site or replacing renders, rebuild from the repo root with Python 3.9+ and Pillow. This regenerates the pages and lightweight WebP copies.

```sh
python3 -m pip install Pillow
python3 build_tour.py
```

### Render one view

These commands **replace the matching site PNGs**. Run them on your branch. The `only=` filter matches part of a filename. Omitting it runs the entire batch. Adding `test` reduces resolution but still writes to the same paths.

```sh
blender -b -P living_rug.py -- site "only=Sofa - Bull - 265 Small.png"
blender -b -P living_rug.py -- site night "only=Sofa - Bull - 265 Small.png"
python3 build_tour.py
```

Check both lighting modes and the full-size view. Review `git status`, stage the files you intended to change, commit, and push your branch with `git push -u origin august/design`. Open a pull request when you want to share changes back.
