# August’s apartment

See [Design pitch notes](Design%20pitch%20notes.md) for proposed changes and comparable listings.

Open **Start here.html** to tour the apartment. Pick a numbered room or use the arrow keys, then select a view. Click the image for full resolution. Use **Compare photos** to bring up the listing images alongside a render. **Show plan** restores the room map. Keep the HTML beside the renders and refs directories. **Reference board.html** preserves the original photo board and early planning notes.

Open **August Apartment.blend** to edit the current model. The exterior reference images are packed into the file, so the Blender model works independently of this folder. The original handoff model is apartment.blend. Saved earlier studies are in Archive.

## Unfurnished base

The original one-bedroom listing plan governs wall placement. The higher-resolution builder plan supplied scale and shared dimensions. The apartment has no loose furniture, curtains, artwork, TV, dining chandelier, rugs, or countertop props. Permanent fixtures and appliances remain.

- The bedroom uses the modified wall position. The vertical grooves, empty shelves, rails and drawers follow the listing image. The exact wardrobe width, internal divisions, ceiling drops and window heights are estimates.
- The hall to the bathroom has its own pair of plain bypass doors. The main bath has warm white paint per your update, a pale wood vanity and a fixed shower rod.
- The front door is shown closed to display the lock and viewer. The service panel and coat closet have exterior detailing only. The angled return and window follow the plan.
- The powder room has a diagonal sink wall based on C11963983 photo 27, overriding the rectangular corner on the plan. Its 45° angle is inferred. The specific machine, corner clearances, sink and finishes are inferred.
- Two daylight photos from comparable apartments provide the balcony scenery. The skyline is approximate. The balcony glass and framing are modeled.

## Laundry and clearances

Open Laundry in the tour. The four views show the whole stack, the hose connections at the divider, the lid raised and the view from the powder room door.

- [Comparable C11963983, photo 27](refs/other%20units%20-%20same%20footprint/06-powder__IMG-C11963983_27.webp) shows a top-load washer, angled panel beneath a front-loading dryer, a right-hand wall box with exposed connections, and a gap that continues above the machine.
- [Comparable C9417710, photo 8](refs/other%20units%20-%20same%20footprint/06-powder__IMG-C9417710_8.webp) shows the lid open, the ceiling plate, and the view past the door. Neither photo establishes the exact machine or the full path of the services in August’s unit.
- **Model assumptions only.** The opening is about 29½ inches across, with a nominal 24-inch stack tucked to the left. This leaves roughly 4¾ inches toward the divider and 15 inches above the dryer in the model. The visible connections are based on the photos. The hidden parts, duct route and ceiling fitting are inferred. Use these proportions for visual concepts. Verify actual dimensions before specifying a fitted cover.
- In Blender, search for **Washer lid hinge** and rotate X from 0° to 36° for the modeled range. Camera 22 faces the lid. The model opens with the lid shut. The **P | Exposed services** collection separates the hoses, cord and duct from the appliance. The recessed box is part of **P | Laundry bay**.

## Other reference decisions

- August’s kitchen photo determines the white backsplash, stainless appliances, pale cabinet faces and dark floor. The dark mosaic backsplash in the two other kitchen views is specific to those units.
- The hallway photo in August’s unit sets the low ceiling and casing at the bathroom threshold. Comparable C11963983 photo 17 shows the transition into the hall from the bedroom. Its old bedroom partition is absent from August’s plan.
- Comparable C9417710 photo 6 shows the dropped ceiling at the side wall and the solid header over the first window. August’s wardrobe photo shows the projecting return, grille and underside fitting. The rightmost window is only partly visible, so its lower rails follow the neighboring bay.
- The bathroom paint is assumed white. The counter and light wood vanity follow August’s unit. Shower fittings and the location of the second ceiling grille are approximate.

No site measurements were used. Exact product fit, curtain drops and installation dimensions remain unverified.

## Camera guide

Select a camera in the Outliner and use View → Cameras → Set Active Object as Camera. F12 renders with materials. The saved file opens to the bedroom in a solid viewport. For the current room renders, the camera object’s **Render size** custom property gives the matching output dimensions.

| Cameras | Views |
|---|---|
| 01–02 | Kitchen and counter section |
| 03–05 | Main bathroom doorway, vanity and overhead section |
| 06–08 | Living and dining, bedroom partition, dining windows |
| 09–12 | Bedroom, wardrobe, closet passage and reverse view |
| 13–15 | Entry from the kitchen, door and window, view toward living room |
| 16–17 | Powder room and stacked laundry |
| 18 | Overhead camera for the scripted cutaway |
| 19–20 | Hose connections and view from the powder room door |
| 21 | Bedroom window and ceiling detail |
| 22 | Washer loading access with lid raised |
| 23 | Kitchen bulkhead and hall, based on C11963983 photo 14 |

The full-plan render temporarily hides ceilings, upper cabinetry, the dryer and selected overhead fittings. The saved model keeps these elements intact. Use the exported overhead PNG or the script for this view.

## Rebuild

Save hand edits in a separate file first. From this working copy, the following command replaces the combined Blender file, the bedroom, passage, entry, powder room, laundry, bathroom and kitchen renders and the overview.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P apartment.py -- finish
```

Use `-- finish only Laundry 'Loading access'` to rebuild the Blender file and export just those two images. Use `-- over` for an overhead test or `-- Bedroom Wardrobe` for quick room previews. The complete build loads living.py, rooms.py, service.py and overview.py. The previous stand-alone kitchen, bathroom and living builders are available for their own camera views.

## Window corner and entry

Camera 24 shows the narrow white projection between the headboard wall and the bedroom glazing. The baseboard wraps around it in the empty-room references. The model uses about 5 inches of projection and 8 inches along the wall, both inferred. The paint in hisunit.jpg is olive green in that listing. Confirm the current finish separately.

Camera 25 looks across the short diagonal section between the front door switch wall and the recessed window. Its footprint follows the builder plan. The door tone follows entrance.jpg. See refs/morepics for both sets of references.

## Dining nook photo audit

The new dining image is “his unit.jpg” with a space. “hisunit.jpg” is the bedroom. The two photos labeled left and right show the window side of other apartments. They establish a higher strip at the glass, beyond the dropped band. The model keeps the earlier drop height and estimates a 22-inch-wide band with roughly 18 inches of higher ceiling beyond it. Camera 26 looks along the window toward the kitchen. These dimensions are visual estimates.

C4916600 photos 12 and 13 show the bedroom ceiling and closet approach. “entrace - exact.jpg” shows the refrigerator partition and the ceiling corner over the kitchen. Use August’s photo for the backsplash finish.

## Entry ceiling audit

Camera 27 looks across the front door, kitchen, powder room and bedroom. The tour render uses a closed powder door and partly open bedroom door to match “entrace - exact.jpg”. The default scene keeps both doors open. The render script rotates the Powder swing and Bedroom swing objects by -90° and -10° around Z for this view. August’s own kitchen finish is retained.

The ceiling rises near the end of the coat closet. The model assumes the drop ends at the closet edge and that the door area returns to the main ceiling height. Neither height nor the precise setback is measured.

## Main vanity

The modeled width is now 30 inches, estimated from the listing photos. The earlier 35.76-inch width came from the plan symbol. The toilet remains in place. Camera 28 shows the gap from the side and camera 03 shows the doorway angle.

## Ceiling height evidence

Use 9′ (108″) as the provisional main ceiling for the next height study. The [building overview](https://trevorfontaine.ca/building/epic-edge-on-triangle-park/) supports that figure. It remains unconfirmed for this apartment. The saved model still uses 102″. The kitchen and door alcove require a separate estimate. The 84″ study keeps the existing 80″ doors and leaves 1.38″ above the casing. A change to main ceiling height alone does not alter that gap.
