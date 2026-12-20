# August’s kitchen

Open **August Kitchen.blend** and press F12 for the daylight view. All textures are procedural. For clear counters, turn off the eye and camera icons for **K | Listing accessories** in the Outliner. The camera icon controls rendering. If hidden, enable it from the Outliner filter menu. The **02 | Plan section** camera sits just above counter height and cuts through tall appliances.

## How it was matched

- The original listing plan `00-floorplan__IMG-C7322280_18.webp` defines the single bedroom, shared walls and L. The traced builder scale from `footprint.py` supplies approximate dimensions. The burner symbol sits within the larger rectangle labelled stove in the trace. The end section has drawers.
- The kitchen and dining photos ending in 8 and 12 show the finish colours and appliance fronts. The accessories represent the old listing. Precise brands and paint colours are unknown.
- The model assumes a 96-inch run to the fridge partition, a 64-inch return, 36-inch counter height, 24-inch range, 18-inch dishwasher and 24-inch fridge. The ceiling and soffit heights are the handoff estimates of 102 and 90 inches. Verify these on site before using the model to check fit. The other rooms are still the starting shell.

## Rebuild

Save manual edits under a different name first. From the working copy, the command below recreates the kitchen file and both PNGs. The original apartment build command only makes the old block model.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P kitchen.py -- final
```

Use `-- plan` in place of `-- final` for a quick overhead and eye-level check. The kitchen generator reads the shell definitions from `build_apartment.py`, then uses `kitchen_styling.py` and `kitchen_render.py`. All kitchen coordinates use inches from the wall corner behind the counter.
