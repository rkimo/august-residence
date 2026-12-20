# August’s apartment

Open **Compare rooms.html** for the sliding before and after view. Open **August Apartment.blend** for the editable model. The original kitchen and earlier olive bathroom versions remain separate.

## Working with the model

- In the Outliner, uncheck **Listing furniture and curtains** for an empty living and dining room. Expand that collection to hide individual groups. The kitchen and bathroom have separate accessory collections.
- To move the sofa, select **Move sectional** in the Outliner and press G, then Shift Z to keep it on the floor. Other controls include **Move rug**, **Move ottoman**, **Move canvas**, **Move dining set**, **Move pendant** and **Move television**.
- Select a camera and use View → Cameras → Set Active Object as Camera. Camera 06 is the combined view. Cameras 07 and 08 are the square closeups. Camera 04 is the white bath. The saved file opens in solid mode. F12 renders the daylight and materials.
- Angled photo backgrounds use two packed balcony photos from a comparable unit. They are intended for these interior views. The canvas uses the elephant artwork seen in the supplied living room photo.

## What is estimated

The traced one-bedroom plan sets the walls. Heights, window divisions, furniture sizes and colours are approximate. The old listing has multiple furniture setups. This study combines the navy sofa from photo 5, the TV placement from photo 7 and the table from dining photo 6. The warm white bathroom paint follows the newer assumption. Bedroom, powder room and entry are still preliminary.

The modeled sectional spans about 78 inches along the wall and projects 67 inches on the chaise side. The balcony opens on the opposite side. The table is about 48 by 42 inches. With the chairs tucked, the back nearest the ottoman is about 24 inches away. The opposite chairs have only about 2 inches behind them at the glazing. This arrangement illustrates the photos and would need chairs moved for use. For design trials, start with a smaller table or seating on the long sides.

## Rebuild

The generated files are self-contained. Save manual changes under a new filename before running the builder again. In the working copy, run the following command to rebuild the model and the four living and dining renders.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P living.py -- finish
```

Use `-- all` for three quick previews. Run `-P bathroom.py -- white` for the separate white bathroom image. The scene reuses the kitchen and bathroom generators. Their original stand-alone outputs are not needed for the combined build.
