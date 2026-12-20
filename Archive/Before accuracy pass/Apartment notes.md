# August’s apartment

Open **Start here.html** to tour the apartment. Pick a numbered room or use the arrow keys, then select a view. Click the image for full resolution. Keep the HTML beside the renders directory. **Reference board.html** preserves the original photo board and early planning notes.

Open **August Apartment.blend** to edit the current model. The exterior reference images are packed into the file, so the Blender model works independently of this folder. The original handoff model is apartment.blend. Saved earlier studies are in Archive.

## Unfurnished base

The original one-bedroom listing plan governs wall placement. The higher-resolution builder plan supplied scale and shared dimensions. The apartment has no loose furniture, curtains, artwork, TV, dining chandelier, rugs, or countertop props. Permanent fixtures and appliances remain.

- The bedroom uses the modified wall position. The vertical grooves, empty shelves, rails and drawers follow the listing image. The exact wardrobe width, internal divisions, ceiling drops and window heights are estimates.
- The hall to the bathroom has its own pair of plain bypass doors. The main bath has warm white paint per your update, a pale wood vanity and a fixed shower rod.
- The front door is shown closed to display the lock and viewer. The service panel and coat closet have exterior detailing only. The angled return and window follow the plan.
- The powder room and stacked laundry are based on the plan and comparable units. The specific machine, corner clearances, sink and finishes are inferred.
- Two daylight photos from comparable apartments provide the balcony scenery. The skyline is approximate. The balcony glass and framing are modeled.

Use these views for planning. Exact product fit, curtain drops and installation dimensions are unverified.

## Camera guide

Select a camera in the Outliner and use View → Cameras → Set Active Object as Camera. F12 renders with materials. The saved file opens to the bedroom in a solid viewport. Select the aspect ratio that matches the image when changing cameras.

| Cameras | Views |
|---|---|
| 01–02 | Kitchen and counter section |
| 03–05 | Main bathroom doorway, vanity and overhead section |
| 06–08 | Living and dining, bedroom partition, dining windows |
| 09–12 | Bedroom, wardrobe, closet passage and reverse view |
| 13–15 | Entry from the kitchen, door and window, view toward living room |
| 16–17 | Powder room and stacked laundry |
| 18 | Overhead camera for the scripted cutaway |

The full-plan render temporarily hides ceilings, upper cabinetry, the dryer and selected overhead fittings. The saved model keeps these elements intact. Use the exported overhead PNG or the script for this view.

## Rebuild

Save hand edits in a separate file first. From this working copy, the following command replaces the combined Blender file, the nine new room renders and the overview.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P apartment.py -- finish
```

Use `-- over` for an overhead test or `-- Bedroom Wardrobe` for quick room previews. The complete build loads living.py, rooms.py, service.py and overview.py. The previous stand-alone kitchen, bathroom and living builders are available for their own camera views.
