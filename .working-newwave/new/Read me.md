# Trident R2 250 · Inside bed cable cover

The removable lid now has the same four NonplanarSlicer waves as the side fans and toolhead. The 23.94 × 19.45 mm mark sits at the centre of the previous three slashes. Each groove is 0.6 mm deep with 2.0 mm of solid backing. The screw positions, pinstripes, slot and other four prints are unchanged. The renders darken the grooves for clarity. Use a single filament.

[Replacement lid STL](Print%20STLs/01%20Full%20length%20cover.stl) · [Lid STEP](CAD/01%20Full%20length%20cover.step) · [Tilted bed with lid](Installed%20cover.png)

![NonplanarSlicer wave on the removable lid](Wave%20detail.png)

**Revision note.** The [current V20 frame](../T-frame/Read%20me.md) keeps the cover, tray and saddle. It replaces the V18 plate-mounted harness below with a rail-mounted WAGO holder and stay. Use the new guide for the moving frame and upper clearance.

[Open the one-plate H2S project](H2S%20-%20Inside%20cover%20-%20one%20plate.3mf) · [Installed view](Installed%20cover.png) · [Cable route with cover removed](Cover%20off.png) · [Plate layout](H2S%20plate.png)

This is a **cold-fit prototype** for the custom [four-wall magnetic lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/ae5dcb6806ae69d41c41464d/e/e1fc7d536dc0dd2fdafa8b66). The front cover and tray are each one continuous 310 mm print. They sit left of the rear rail when viewed through the front door. The slot opens toward the carriage. The tray attaches to the two rear crossbars without holes in the enclosure panel.

**The harness is still to be selected.** The guard constrains the space available to the cable. A real cable and any flexible support must hold the return bend throughout travel. The render illustrates an Ø8.5 mm total moving envelope and a nominal 28.5 mm centreline radius at the upper return. Do not treat either as a cable specification. Check the cable maker's dynamic bend radius at operating temperature, clearance for the sleeve and support together, and the bend at the bed itself. A limp cable may fold or snag. Do not force a stiffer cable into this housing.

![Printed components and hardware](Parts.png)

## Installed in Onshape Main

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [20 Lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [22 Inside bed cable cover](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d21fcd56f5c95199fdcb2aba) · [23 Mounting feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2b62c62892d3964724585b19)

The five printed parts and 20 hardware references are installed under **20 R2 magnetic lift** in **00 Trident R2 250 - Nonplanar**. Filter the assembly tree by `Cover 0` to find all five. The lid is **Cover 01 - Removable lid** to the left of the rear screw when seen from the front. Clear the filter to see the full tree.

Tab 22 is the source at the level datum. The **Inside bed cable cover 1** feature in tab 20 references it after the bed pose and color features. The saddle and two metal collars follow the rear carriage. The feature also lengthens the two relevant screw models to 25 mm. The housing stays on the frame. Suppress the harness and cover features together to preview the original lift. The **R2 tilting T frame 1** feature carries the active harness. The older **Teal bed harness 1** feature remains suppressed. In Main, filter by **Bed wire** to find them. The flexible path is a CAD reference and still needs physical validation.

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [20 Magnetic lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [24 Wiring references](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2e1ffc80ba6d432499a97ac8) · [25 Loop motion](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e45279864a3a5b89c7e8180b) · [Harness study](../Bed%20wiring/Read%20me.md)

## Print in one job

1. Open the 3MF **as a project** in Bambu Studio. It contains five individually selectable parts, arranged for one 340 × 320 mm H2S plate. All use filament 1, black ASA. The project assumes a 0.4 mm nozzle and textured PEI. Check your filament assignment before slicing.
2. Keep the two long parts flat with their long sides along X. Part 01 is decorative face down. Part 02 prints back down. Both mounts print with their insert openings up. Part 05 stands on end. The small engraved lines are on the underside of 01 while printing. The STLs already use the same orientations.
3. The settings are 0.20 mm layers, four walls, six top and bottom layers, 26% gyroid, a 6 mm outer brim, by layer, supports off. Allow the long parts to cool flat. Remove brim and burrs, especially along the moving edge and tie openings. Check straightness and reject a bowed part that closes the cable space.

Bambu Studio 2.9.2.65 reopened and sliced the final project on one plate. The result reported 183 layers, 157.90 g, 5 h 18 min 14 s, zero support time and no plate warnings. The brim and object extrusion traces spanned approximately X 9.1–330.9 mm and Y 34.0–282.4 mm. The CLI parser logged T65535 during the stock end-of-print AMS unload sequence. The project omits the printer start and end tones. At three sample positions, all four recesses appeared as separate contours in layers 1–3 and closed on layer 4. The editable project contains no sliced toolpath. Review the preview after slicing. No print was run.

## Hardware for a bench fit

| Quantity | Item | Location |
|---:|---|---|
| 4 | M5 × 10 button heads and matching 2020 extrusion T-nuts | Two per frame mount. Check the actual nut and screw depth against the 5.2 mm flange. |
| 7 | M3 heat-set inserts, 5 mm OD × 4 mm long | Four in tray 02, one in mount 03 and two in mount 04. The 4.4 mm pilots have a lead-in. Check the actual insert before heating. |
| 7 | M3 × 8 button heads | Three securing tray to mounts, four securing lid to tray. |
| 2 | M3 × 25 button heads | Replace the two original M3 × 10 screws in the front column of the rear carriage block, only after checking the stack below. |
| 2 | Smooth metal tubular spacers, 10 mm long, 5.5 mm OD, 3.2 mm bore | Seat on the original counterbore floors. Measure both seats before use. |
| 4 | Smooth narrow ties rated for the chamber, about 2.5 mm wide | Two on the fixed pads, two on the moving saddle. Keep heads outside the moving passage. |

Provide the appropriate bed-end strain relief, continuous-flex wiring, heat and abrasion protection, bend support and protected deck entry separately. The ties locate a sleeved bundle. They cannot replace proper strain relief, insulation, protective earth or thermal protection. The colored wires, bed-end clamp and hardware shown in the render are references. Only parts 01–05 are supplied for printing.

## Align and assemble

Work unplugged and cold, with the plate and rear carriage independently supported. The magnetic seats on this lift are open and can lift free. Do not rely on them to retain the bed while fitting parts.

1. With the tray off, install the seven inserts flush. Locate the upper T-shaped mount under the rear crossbar, with its centre tongue pointing down. The lower fork sits on top of the lower rear extrusion with its two posts up. All three insert openings face the front door. Start the M5 fasteners loosely.
2. The rear screw centreline is the horizontal datum. Viewed from the front, the upper M5 axes are 78 and 53 mm to its left. The lower ones are 112 and 67 mm to its left. The upper crossbar slot is 4 mm farther forward than the lower slot. Temporarily fit the tray with three M3 × 8 screws. Its cable cutout at the bottom centres on the deck notch, 76 mm left of the rear screw. Check that the lower mounting slots allow the tray to sit flat without bending. Secure the frame mounts and remove the tray for tool access.
3. Part 05 travels on the left of the rear arm. Its tie pad faces forward and its longer extension is below the holes for the ties. Use the two screws nearest the front of the machine on the left face of the rear Z block. The remaining column stays in place. Verify a spacer seats in each Ø6.3 mm recess and bears on the same floor as the original screw. The 5 mm saddle flange plus 10 mm spacers account for the extra 15 mm of screw length. Confirm the original thread engagement is preserved, the screws do not bottom, and the arm is not being distorted. Leave the stock hardware installed if the measurements differ.
4. Thread the ties through the tray before reinstalling it. The fixed feed comes up on the left and turns over toward the moving right side. Secure a cold dummy loom on the two fixed pads and on the moving saddle. Allow a separate flexible section to reach the underside of the plate. No connector or splice should enter a bend. Never clamp bare heater wires against an edge.
5. Check the full intended sweep by hand with independent support and the cover off. Stop at any snag, rubbing, flattening or pull on the bed. Check again with the cover fitted. Use the four remaining M3 × 8 screws. The narrower face of 01 goes to the left and the open edge faces the moving saddle. Remove the cover for inspection after cycling.

## Limits and checks

- The saved CAD uses X right, Y rear and Z up in mm. The cover occupies X −316.6 to −239, Z −497 to −187. The tray and lid together are 25 mm deep. Mounts extend behind them. Leave the bottom cable opening aligned over the deck notch.
- The [level assembly](Inside%20cover%20-%20level.step) and [saved 15° assembly](Inside%20cover%20-%20saved%2015%20degrees.step) are at printer coordinates. The latter raises part 05 by 15.529 mm for a downhill direction of 330° and zero centre lift. Only 05 should follow the rear carriage. The other four parts stay fixed. Individual STEP files use level coordinates. The print meshes are reoriented separately.
- All five STEP bodies reopened as valid solids. All five STLs and all five meshes inside the 3MF checked as single, closed volumes. The [sweep](Saddle%20clearance.csv) checks the saddle with simplified fasteners against the fixed housing and fasteners at 801 rear offsets from −110 to +90 mm. The smallest sampled gap was 2.70 mm. The saddle plastic is 1.90 mm from the original arm, with the metal spacers carrying the attachment. Clearances exclude manufacturing tolerances, tie heads, deflection and thermal growth.
- Four illustrative Ø8.5 mm cable paths were checked at the low rear position, level, the saved tilt and the high rear position. The bed-end section had about 2.61 mm minimum clearance to the stationary parts near the low end of the cover. This is a geometry sample. Cable stiffness, fatigue, restraint and motion across all combinations of tilt and height have not been verified.
- **Deck entry is the tightest constraint.** The nominal 12 × 12 mm deck notch has metalwork underneath. In the sampled route the outer sleeve came within about **0.63 mm** of that hardware, before adding a grommet or tolerances. Confirm the complete protected pass-through physically. If it cannot fit without contact, change the pass-through or reroute the fixed lead before use. No deck modification is included.
- An AC heater requires reliable protective earth and a verified electrical installation. Keep the heater isolated until mechanical retention, bend radius, strain relief, electrical protection and thermal checks are complete. See [Voron electrical guidance](https://docs.vorondesign.com/build/electrical/index.html) and [cable bending guidance](https://www.igus.com/company/energy-chains-caring-for-cables-ca).

The [source](Source/cover.py) rebuilds the five print meshes and the level STEP models with CadQuery 2.8, NumPy and trimesh. The [Onshape input](Source/22%20Inside%20bed%20cable%20cover.step) also contains hardware references. The source script needs [the four outlines](Source/NonplanarSlicer%20wave.brep) in the same folder.
