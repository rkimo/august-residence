# Main bathroom · original listing study

**Update** The current model is August Apartment.blend. It uses white paint based on the C11963983 bathroom 20 reference. The earlier combined file below retains the old olive paint. Rebuilding from the updated script uses white.

Open **August Kitchen and Bath.blend**. The file includes the completed kitchen and the main bathroom. The powder room and laundry are still preliminary blocks. The model uses procedural materials and needs no external texture files.

**03 | Main bath** opens at the closet hall. Render with F12. The curtain is in **B | Shower curtain**. The shelf, ornaments and bath mats are in **B | Listing decor**. Hide either collection with its eye and camera switches in the Outliner. The 3D viewport uses plain material colours until rendered shading is on.

**04 | Vanity and tub** shows the plumbing and vanity. The separate fixtures PNG uses that camera with a wider horizontal crop, both removable collections hidden and a more neutral vanity light. The saved scene retains the warm listing setup. **05 | Bathroom plan** is a cutaway camera at 51 inches and will cut through the door and curtain. Kitchen views are **01** and **02**.

## Evidence and estimates

The original one-bedroom listing plan shows the inward-opening door, vanity and toilet on one side, and the tub across the end, with a short boxed section. The handoff trace supplies approximate scale. The model uses a roughly 74 by 95 inch room, a 60 by 30 inch tub and a 36 inch vanity. These are visual estimates, suitable for design studies.

The bathroom and closet-hall images of this unit show the olive wall, pale ash cabinet, light veined stone, square sand-coloured tile, white curtain and triangular shelf. The bathroom photos from the other units show the sink, faucet, mirror, vanity light and tub surround. The shower fittings vary, so the model uses the simpler fixed shower head that appears just above the curtain in this unit. The rug, shelf and ornaments recreate the old listing and can be removed for new design work.

## Generate again

For a new build, preserve hand edits under another name first. This command replaces the combined Blender file and the two bathroom images in the working copy. It does not overwrite the standalone kitchen scene.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P bathroom.py -- finish
```

Use `-- plan` in place of `-- finish` for low-resolution checks. The builder reuses the kitchen and apartment functions, then adds bathroom.py and bath_details.py. The latter contains only the removable items.
