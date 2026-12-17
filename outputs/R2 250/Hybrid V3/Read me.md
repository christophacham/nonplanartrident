# Trident R2 250 · Hybrid V3

15 December 2026 · Engineering prototype · Prices in NOK for Norway

[Compare joints](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/92dfb3e36df969b1cde1bbb5) · [Compare arms](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1c27d850b1196f52d69d9678) · [Pose the lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/36003749a15da992916cc39d) · [Exploded view](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e15452d95e7a4a374df07106) · [Source modules](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cae96d2e2621d0de3d189d10) · [Motion feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/3c3f120f6d89620197c8ceb7)

![Onshape. V2 at left and V3 at right](Views/V2%20and%20V3.jpg)

**Start with one front-left joint.** The SA4T/K rod end replaces the V2 ball and printed socket. Two 694ZZ bearings carry a second rotation on the orange bracket. This allows large bed tilts with a small angular demand across the eye. The rod end and two bearings are purchased as complete units. The mounting parts are custom. V3 does not have the zero-clearance specification of a preloaded industrial spherical rolling joint.

## AliExpress order guide

Each link opens the product page. Match the variant column because AliExpress can reset the selection. Prices are observed listing values before shipping, tax and basket adjustments. No parts were ordered. [Order list with fit notes](V3%20AliExpress%20BOM.csv)

| Part | Variant | Used for three | Order | NOK |
|---|---|---:|---:|---:|
| [Rod end](https://www.aliexpress.com/item/1005008450389532.html) | Right Thread / M4 • male SA4T/K | 3 | 3 × 1 | 27.78 |
| [Shielded bearing](https://www.aliexpress.com/item/32822391054.html) | 694ZZ • 4×11×4 mm | 6 | 1 × 10 | 37.15 |
| [Side pivots](https://www.aliexpress.com/item/1005004146573675.html) | d4-M3 / 4mm (10pcs) | 6 | 1 × 10 | 30.17 |
| [Cross pin](https://www.aliexpress.com/item/1005004146573675.html) | d4-M3 / 12mm (10pcs) | 3 | 1 × 10 | 37.61 |
| [Bearing shims](https://www.aliexpress.com/item/1005010759625221.html) | M4x6 kit • 10 each of five sizes | 10 × 0.5 + 8 × 0.2 + 2 × 0.3 | 1 × 50 | 28.25 |
| [Jam nut](https://www.aliexpress.com/item/4000224495098.html) | M4 25pcs • DIN 6923 flange | 3 | 1 × 25 | 25.57 |
| [Lower-slot nut](https://www.aliexpress.com/item/1005005553086770.html) | 20-M4 20pcs • EU 2020 | 3 | 1 × 20 | 13.79 |
| [Saddle screws](https://www.aliexpress.com/item/32810872544.html) | 12.9 Class steel / M3 50pcs / 6mm | 12 | 1 × 50 | 19.29 |
| [Radial guide](https://www.aliexpress.com/item/1005008502351275.html?sku_id=12000045451472260) | MGN12C / 100mm | 3 | 3 × 1 | 263.40 |
| [Rail screws](https://www.aliexpress.com/item/32810872544.html?sku_id=12000037536050577) | 12.9 Class steel / M3 50pcs / 8mm | 12 | 1 × 50 | 19.39 |

**New parts for V3 cost about 219.61 kr** if the matched guides and M3×8 rail screws are on hand. Including the last two rows at their V2 prices gives **502.40 kr**. The SA4 listing showed 22.10 kr delivery for one, the hammer nuts 14.65 kr. Several Choice listings showed free shipping over 104.77 kr. Combined freight and the nine custom pieces are unpriced. Machining could dominate the total.

One shim kit works at nominal dimensions. Use 0.5 + 0.2 mm inside each bearing. Use 0.5 mm under four pivot heads and 0.3 + 0.2 mm under the other two. CAD uses a single nominal 0.5 mm body for each outer pack. Match actual widths before assembly. A second kit only makes sense for extra selective fitting.

Reuse the original Z hardware, T8 nuts, vertical blocks, frame and wiring. The V2 ball, stud, sleeve, coupling, M5 slot nuts, M3×20 cap screws and heat inserts are outside this V3 build. The machined arm has tapped holes. Keep the V2 parts if comparing physically.

[SA4 selection](Views/SA4%20selection.jpg) · [Seller dimensions](Views/SA4%20dimensions.jpg) · [694ZZ selection](Views/694%20selection.jpg) · [Shoulder screw drawing](Views/Pin%20dimensions.jpg)

![Both arms at the same bed pose](Views/Complete%20arms.jpg)

## Using the study

The [illustrated buying and fit guide](29Y%20Hybrid%20V3%20-%20buying%20and%20fit%20guide.pdf) is also [in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e627f9aefc03c89cecb216af). All seven tabs are grouped under **20 Bed - Hybrid V2 → 29 Hybrid V3 - SA4 comparison** on Main. The installed printer still references tab 20. In 29W use the first Bed feature after Import 1 to change the pose. The saved pose is 20° at 5° heading and zero centre lift. Suppress the final Hybrid V3 feature in 29W to inspect V2 in the same pose. Leave the V2 feature immediately before it active. 29S and 29T are static comparisons of the same front-left station transformed into local rail coordinates. The close-up excludes the support arms and rails. 29X shows the assembly order, with each complete SA4 represented by its outer body and its inner ball.

The saved 29W lift contains 264 bodies. The feature replaces 63 V2 module bodies, 12 T8 inserts and 3 slot nuts with 84 bodies. The [level STEP](CAD/V3%20level%20+65%20-%20local%20assembly.step) is a local build with the V37 retained bodies at +65 mm. The Onshape export at 20° timed out. For that pose use the live 29W tab. The four STEP imports and the level study reopened with 34, 50, 84, 22 and 264 valid solid bodies respectively.

## Interface and machining notes

All dimensions in mm. The five files in Parts are nominal design solids. The following dimensions are starting points for reviewing the parts with a machinist. Inspect the delivered components before setting fits, tolerances, tool radii, finishes, lubrication, torque or retention details. The screw threads and taps in the models use major-diameter envelopes. Never machine the indicated tap envelopes as clearance bores.

- **Arms 01–03.** Proposed aluminium, one per hand. Keep the V2 mounting face, T8 flange footprint, guide stations and nominal slide stops. Replace the old T8 inserts with four tapped M3 × 0.5 holes. Use four M3 × 0.5 tapped rail holes at X −29, −4, 21, 46. The rail face is 28 below the pivot and the carriage top is 15 below it. The underside reaches 34.5 below the pivot, 3.5 lower than the previous beam. Check bottom Z travel. The three arm solids total about 0.86 kg at 2.70 g/cm³ before the guides and other hardware. Check Z drive margin before committing to solid aluminium.
- **04 saddle.** Use three identical parts. Bolt to the 15 × 20 M3 pattern, with 15 along the rail. Preserve the end-stop pads. Machine the two bearing seats coaxially. The nominal seats are Ø11 by 4.2 deep with a Ø9.4 relief. Compare the selected bearing's shield geometry and abutments to the [Minebea R-1140ZZ reference](https://product.minebeamitsumi.com/product/category/bearing/miniature_small/parts/R1140ZZ.html). The purchased unit is generic. Seat the outer rings and specify retention for the measured fit. Verify the inner rings turn freely after tightening.
- **05 swing bracket.** Three identical parts. The cross pin has a Ø4 shoulder, 12 long. Its M3 × 0.5 thread enters the far cheek. The two short side pins have 4 long shoulders threaded M3 × 0.5 into the bracket ends. The seller drawing allows Ø3.95–3.98 shoulders. Measure both clearance and runout. Reject loose or eccentric interfaces. Select the shim stack and the 7.02 nominal slot to suit the actual 7 wide eye. The inner ball must be clamped without squeezing the outer body. A shoulder bottoming before clamp-up leaves play. Do not force the cheeks together to correct a poor fit.
- **Connection to the bed.** SA4T/K right-hand M4 × 0.7. Eye centre to the bottom of the extrusion is 25. Check a nominal 5 of projection into the slot with the actual insert. The nut profile, shank transition and internal bearing surfaces are estimates. Only the seller's listed dimensions were available. Verify the flange bridges the slot, the T-nut seats, and the shank cannot turn in the frame.

## What was tested

- At level, the solid checks showed no positive overlap above 0.0001 mm³ between the new geometry and the retained parts, or between components within either handed reference module. The same checks cover a nominal Ø6 driver for the rail screws and the saddle before pivot assembly. Keep tooling access to the side pivots on the bench.
- [Sweep](CAD/Sweep.csv) contains 10,801 bed poses × three stations at zero centre lift. The eleven mesh pair checks per station had no hits, with a minimum nominal stop gap of 3.112 mm. The frame check uses the selected plate, extrusions, saddle and cable hardware, plus a separate duct reference. The checks exclude the intended contacts at the rotating interfaces. At 30° and heading 346° the independent raised-frame warning appeared in Onshape at zero centre lift. It cleared at −16 mm for that pose. This is a packaging warning and does not establish powered travel.
- [Sensitivity](CAD/Passive%20angle%20sensitivity.csv) checks a second grid every 5° of tilt and 2° of heading. The assumed bracket follows the projection of the bed normal into the rail plane. This motion is passive in hardware. Across the detailed sweep the largest eye misalignment was 4.29°. A simulated ±5° bracket lag on the second grid raised demand to 7.75°. The sample needs at least 8° free swivel each way, preferably with further margin. The listing gives no angle or load rating for SA4. The 0.38 mm minimum nominal eye-to-bracket gap is a mesh result on the estimated outer envelope.
- **Before ordering a set**, buy or measure one SA4 and test a single externally supported bench fixture. Check free articulation, torque to initiate motion, bracket tracking, load reversal, bearing play, screw retention and any change from operating heat and repeated cycles. Suggested starting budget for a 0.20 mm layer is 0.02 mm return error at the bed surface. Verify structural strength and the whole printer including the nozzle, gantry, moving cables, part envelope and Z limits before powered use. These checks are pending.

## Reproduction

The delivered STEP, CSV and PDF files open independently. The Python sources are project-relative. Use the sibling Hybrid V2/Source on PYTHONPATH with its reference CAD, and set WORK to the directory containing block.stp and rail.stp. Set OUT to this Hybrid V3 directory. From an empty scratch directory run cache.py once to extract the V37 STEP, then v3.py, check3.py structure access motion, margin3.py, export3.py, and level3.py. Python 3.12, CadQuery 2.8, NumPy, SciPy, trimesh and python-fcl were used. motion.py generates the feature body without the Onshape header. The complete FeatureScript in CAD uses a document-local import of 29U and depends on bedWirePose. Rebind the source if porting to a different document.
