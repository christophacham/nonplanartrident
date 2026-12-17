# Trident R2 250 · Hybrid V2

**Build one front-left station first.** The new one-piece arm replaces the red bridge, both smooth shafts and the need to align two bushes. A single short linear carriage carries the socket. The four vertical screws go through the top clamp and seat into the metal carriage. The removable top clamp lets the ball be installed and serviced. The separate rail has four top screws of its own.

[Interactive V1 and V2 comparison](Explore%20Hybrid%20V2.html) · [Exploded joint STEP](V2%20exploded%20-%20front%20left.step) · [H2S trial plate](H2S%20-%20V2%20front%20left%20fit.3mf) · [Parts list with links](Parts.csv)

In the viewer, select **V2 assembly** for five assembly stages. The exploded gaps show order. The block and rail stay together. Select **Back to comparison** to try the whole bed, cutaway and 30° diagonal pose.

![Left and right front mounts, with sections](V1%20and%20V2.png)

## What to buy

Quantities are pieces used. Check pack sizes before ordering. The first quantity builds one arm. The second covers the complete printer. The supplier links identify the part geometry used for this study. Shipping to Norway and current availability have not been confirmed.

| Part | One | Three | What matters |
|---|---:|---:|---|
| [HIWIN MGNR12R100HM rail, DamenCNC 7882](https://www.damencnc.com/en/hiwin-profile-rail-mgnr12r100hm-l-100mm-e1-e2-12-5mm/a7265) | 1 | 3 | 100 mm, four mounting holes, 25 mm pitch, first and last 12.5 mm from the ends |
| [HIWIN MGN-12-C-Z0-HM short carriage, 3455](https://www.damencnc.com/en/hiwin-carriage-mgn-narrow-type-mgn-12-c-z0-hm-short/a1947) | 1 | 3 | Four M3 holes, 15 mm along the rail and 20 mm across. The longer H version has a different hole pattern. |
| [RS PRO 144-3623 stainless M5 ball](https://no.rs-online.com/web/p/clamping-knobs/1443623) | 1 | 3 | Sold in bags of two. A single bag covers a trial and a spare. Two bags cover three arms. See the qualification below. |
| [M5 × 30 flat-point set screw](https://www.accu.co.uk/flat-point-set-screws/4543-SSF-M5-30-A2) | 1 | 3 | DIN 913, SSF-M5-30-A2 |
| [8 mm stainless sleeve](https://accu-components.com/us/cylindrical-spacers/1034461-HPS-7-5-4-8-303) | 1 | 3 | 7 mm outside, 5.4 mm inside. Check actual OD and fit on the flat. |
| [Würth 970100581 steel standoff](https://no.rs-online.com/web/p/standoffs/2053065) | 1 | 3 | 10 mm long, 8 mm across flats, continuous M5 internal thread per the [drawing](https://www.we-online.com/components/products/datasheet/970100581.pdf) |
| [M3 × 8 socket heads](https://no.rs-online.com/web/p/socket-screws/4679789) | 4 | 12 | Rail to arm |
| [M3 × 20 socket heads](https://no.rs-online.com/web/p/socket-screws/4679824) | 4 | 12 | Top clamp and lower seat to carriage |
| [Voron M3 × 5 × 4 inserts](https://cnckitchen.store/products/made-for-voron-gewindeeinsatz-threaded-insert-m3x5x4-100-stk-pcs) | 8 | 24 | Four for the rail, plus four for the existing T8 flange pattern on each replacement arm. For an isolated rail test only the first four are needed. |

DamenCNC listed €32 per rail and €31 per carriage, or **€63 per station and €189 for all three**, excluding VAT, freight, the ball assembly and fasteners. A cheaper matched rail and block would require checking the mounting heights, short-block pattern, end distances and friction against the same dimensions.

**Ball qualification.** The [RS drawing](https://docs.rs-online.com/03c8/0900766b815e1fc6.pdf) gives a 16 mm nominal sphere, 15 mm overall height, 8 mm mounting flat and 7 mm M5 thread length. It is a knob. Its roundness, wear, holding force and suitability as a spherical bearing are unknown. Measure diameter in several directions, thread depth, flat and surface finish. The cold-test socket is nominally Ø16.15 mm. Its 0.075 mm radial clearance may disappear after FDM shrinkage or leave detectable play. Trial the socket before ordering a full set. Reject binding or perceptible lift. A production version may need a precision ball stud and machined bearing surfaces.

## What to keep and make

Keep the R2 plate stack, 270 and 210 mm moving extrusions, M5 lower-slot nuts, MGN9H Z blocks, drive nuts, existing flange and block fasteners, both WAGO holders and cable route. Keep the two longer rear saddle screws in their original positions. The new horizontal MGN12C is additional to the vertical MGN9H. The bed magnet for the spring sheet stays.

Print one arm for each location and three matching pairs of seats and clamps. The [fit folder](Fit%20parts/) has separate STEP and STL files. For the trial, use [01 arm](Fit%20parts/01%20Arm%20FL.stl), [04 lower seat](Fit%20parts/04%20Seat%20x3.stl) and [05 clamp](Fit%20parts/05%20Top%20clamp%20x3.stl) once each. Each STL holds a single part.

The editable H2S plate uses ASA, a 0.4 mm nozzle, 0.16 mm layers, four walls and 30% gyroid. Estimated 68.5 g and 4 h 55 min with no generated support. Inspect bridges, counterbores and the two curved surfaces in the layer preview. Bambu Studio 2.9.2.65 returned success and an empty plate warning. Its log flagged T65535 in the inherited AMS unload routine. Verify the end routine with your printer and reslice. The package contains no ready-to-run G-code.

## Assemble the front-left sample

1. **Prepare the arm.** Work off the printer. Check for warping, cracks and rocking on the rail pad. The insert pilots are 4.4 mm in the CAD. Test the actual insert in scrap before fitting it. Set the four rail inserts flush. Any proud insert can bend the rail. The other four inserts face the T8 nut underneath.
2. **Lower the matched rail and block into the arm from above.** Keep the block on the rail. Fit the four M3 × 8 screws loosely. Slide the block toward the Z nut to expose the two tip screws, then toward the tip to expose the other pair. Keep the block away from the rail ends until the lower seat is installed. Snug the rail evenly and compare sliding effort before and after. Correct an uneven mounting surface before proceeding.
3. **Make the stud.** The order from the ball toward the bed is the ball flat, 8 mm round sleeve, 10 mm female hex spacer and the T-frame. The M5 × 30 stud runs through the stack. Target 6.5 mm of engagement into the ball, leaving 5.5 mm above the hex. Confirm the threads do not bottom and that the sleeve seats squarely on the ball flat. The ball center to frame face is 7 + 8 + 10 = **25 mm**. Verify all three assembled heights. The stud, ball and female spacer need a tested locking method so that turning the hex cannot unwind the stud.
4. **Drop in the lower seat.** The 28 mm dimension runs along the rail. Its 34.6 mm width reaches the paired stops. Center the ball in the upward-facing pocket, slide the clamp down over the hex spacer and face the curved recess toward the ball. The flat faces must meet without pinching the sphere.
5. **Clamp from above before attaching the T-frame.** Start all four M3 × 20 screws by hand and tighten diagonally in small increments. The modeled length between screw head and carriage is 17 mm. That leaves 3 mm of nominal engagement in 3.5 mm deep holes. Check actual length and thread depth. If the joint binds, correct the socket fit instead of backing off the fasteners.
6. **Test unpowered.** Check smooth slide travel, free tilt in all directions, play and lift-off with an independently supported dummy load. Verify that the shoe reaches both stops before any end seal or carriage overrun. The stops provide backup containment. Keep normal motion clear of them. Confirm the hex can be reached with an 8 mm spanner under the level, independently supported frame. Check fastener retention after cycles and temperature exposure before considering printer use.

## CAD and limits

[Both hybrids at the same tilt](Hybrid%20V1%20and%20V2%20-%2015%20deg.step) · [V2 level](Hybrid%20V2%20-%20level.step) · [V2 at 15° toward 330°](Hybrid%20V2%20-%2015%20deg.step) · [Front-left assembly](V2%20front%20left%20-%20level.step)

The two complete V2 files contain 236 solids each, the comparison 460, the front-left station 43 and the exploded joint 21. Each reopened as valid STEP. V2 in the paired STEP is translated 470 mm to the right. The two individual lifts are in printer coordinates. The original Onshape assembly and previous local versions remain unchanged.

The rail and block use DamenCNC's STEP214 reference solids. The four tapped holes in the block use a major-diameter clearance proxy. The printed arm, shoe and clamp are new geometry. The arm has a solid connection to the original drive end and retains internal truss cavities. The one-piece design removes the separate end bridge. The purchased rail, carriage, fasteners and stud components increase the modeled part count.

- [Travel sweep](Travel.csv) covers 10,801 poses at zero center lift, from level through 30° in 1° steps and 360 headings. No sampled contacts appeared for the listed arm, carriage, rigid bed group, stud and side duct pairs. [Selected gaps](Sample%20gaps.csv) covers 651 station samples.
- The lower seat has 46 mm of travel from −14.5 to +31.5 mm relative to level. The front seats needed −8.28 to +27.99 mm and the rear −11.39 to +27.46 mm. Minimum remaining nominal stop clearance was 3.11 mm. The motion equations and ball centers match V1.
- Level, the saved 15° pose and two 30° diagonal poses showed no new solid overlaps above 0.0001 mm³ in the bed assembly. The local checks included an ideal 6 mm driver path from above with the frame removed. Tolerances, lubrication, pullout, creep, bearing wear, thermal distortion, full XYZ motion, hotend clearance, cable fatigue, loading and printed-object clearance are unverified. Neither 30° nor any payload is approved for powered use.

[Source and regeneration](Source/Notes.md) · [Voron license](Voron%20LICENSE)
