# Twin 12032 • Trident 250 • V31

[Saved V31 in Onshape](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/e3fcb2b550a788ff537de075/e/808ec09c92474f1ed2ef4701?showReturnToWorkspaceLink=true) · [Editable assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/808ec09c92474f1ed2ef4701) · [Duct and fan solids](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/89e821184136cb7581ce3c2a) · [V30 before rebalancing](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/35b9d5a7355ade25050fc1be/e/808ec09c92474f1ed2ef4701)

![Duct and section](Twin%20ducts.png)

**Print the same body twice.** Rotate the second around the vertical axis by 180° for installation. Both feet, circular intake centers and outlet rows line up across the machine. The two fans have the same handedness, so their scrolls and bolt heads appear reversed along the rail. Both intakes face the bed. No separate printed front covers, split shells or glued duct seams.

The SIBOOR pair stays suppressed in assembly 02. Assembly 01 and V29 retain the original. The new source is one imported Part Studio in 04 CAD sources, grouped to the frame. The STEP has two original-design housings and two copies of the existing GDSTIME drawing model. The fan geometry is a reference. Use the printable files for the housings.

## What changed

The V31 top is 300 mm above the rail. This puts the slot center 0.2 mm below the estimated nozzle tip in the model. The inner bend starts farther back inside the duct, leaving 14.5 mm of straight passage before the air exits. Wider entrances feed the longer paths. The fan, foot and exterior depth are unchanged.

![Direct comparison](Flow/V30%20vs%20V31.png)

In the 60 Pa internal simulation the weakest slot improved from 0.785 to 0.825 L/s. Total flow fell by 6.7%. The main gains were leveling the exit and distributing air more evenly. Check the actual jet height at the print plane using one complete housing before making the second. The test pieces check fit and bridging only. The front of the plate still has no directly opposing outlet for 38.8 mm.

## Print and inspect

1. Check the actual fan against the drawing before printing two full bodies. It is 120 × 120 × 32.2 mm with three usable Ø4.4 mm through holes on a 104.752 × 104.8 mm pattern. Viewed from the intake side with the outlet up, the mounting holes are upper left, lower left and lower right. The 57 × 28 mm clear exhaust must line up with the duct. Some other 12032 blowers use different holes or thin tabs.
2. The optional **Test** project has a cut-down fan bay and three sample channels. The first checks the holes, screw stack and outlet alignment. The second checks roof bridging. Both together slice to about 109 g and 4 h 06 min. These are test pieces only.
3. Open **V31 Twin 12032 - H2S.3mf** and slice one copy per run. The preset comes from the existing Trident H2S project. [Bambu lists 340 × 320 × 340 mm for the H2S](https://blog.bambulab.com/h2s-the-ultimate-single-nozzle-3d-printer-now-bigger-than-ever/). Verify your machine and filament profile. The part lies on the large flat outside face, 300 × 232 × 43 mm, with its long side along print X. Leave the fan opening up. Select the actual ASA spool and plate. The estimate uses a 0.4 mm nozzle, 0.20 mm layers, 4 walls, 15% gyroid, 8 mm outer brim and no supports. The 90° bridge setting runs across the internal ribs. Keep supports out of the air passages.
4. The H2S slice estimates 385.5 g and 14 h 21 min per side, approximately 771 g and 28 h 43 min for the pair. Allow extra material for setup. Check the first print for curl or a bowed base. Inspect the channel roofs around print heights 20.8 and 37.2 mm and clear every outlet. Test the first module before making the second.

## Hardware for the pair

| Qty | Item | Fit |
|---:|---|---|
| 2 | One-piece print | Same file both sides |
| 2 | Existing GDSTIME GDB1232 | Drawing envelope only |
| 6 | M3 × 8 socket-head screws | Counterbored feet, 3 mm remaining seat thickness |
| 6 | M3 T-nuts for the existing 2020 slot | Three per rail, verify 5 mm available screw engagement |
| 6 | M3 heat-set inserts, 5.7 mm long | Ø4.10 mm pilot, 6.1 mm deep. Verify your insert calls for this bore |
| 6 | M3 × 40 button-head screws | For 32.2 mm through bosses |
| 6 | M3 spacer or washer stacks, 2.0 mm total per screw | About 7 mm OD. Adjust to the actual fan |
| 2 | Thin compliant seals for the blower mouths | Nominal 1 mm foam compressed to 0.8 mm. Use a temperature rating suited to the chamber |

## Installation

1. Fit the inserts from the fan side before adding the fan. Keep them flush. There is 0.5 mm of material behind each blind hole. Use a depth stop. Check the projecting length of each screw after passing through the spacer and fan. The nominal stack gives 5.8 mm. Aim for about 5 to 5.8 mm and keep it below 6.1 mm. Adjust the washer stack for your fan, especially if its ears are thinner.
2. Place the seal around the actual blower exhaust rim. In the model the cutout is 57.4 × 28.4 mm within a 60 × 32.2 mm envelope. Keep the channels fully open. Offer the fan from the intake side with its exhaust pointing up. Route the leads through the open side notch and secure them outside the moving bed path. Tighten evenly and confirm the impeller runs freely.
3. Seat each foot on the top slot of the existing lower side extrusion. From the **centerline of the front vertical post** measure rearward to screw centers **135, 181 and 227 mm** on both sides. From the front cut end of the side extrusion the corresponding dimensions are **125, 171 and 217 mm** in this CAD. Check that the cut end is 10 mm behind the post center. Use the short end of a 2.5 mm hex key through the three lower windows. The outer lip runs from 65 to 297 mm relative to the post center. Keep this location for arm clearance.
4. With the machine cold and the bed independently supported, check clearances at the high end of both front arms, cable slack, both X limits and the moving tool. Verify that the intakes remain unobstructed. Check the outlet flow along all 12 slots before relying on cooling. Check again after heat soak. The open fan faces have no added finger guard.

## What was checked

- CAD round-trip gave one valid solid for the print STEP and four for the Onshape STEP. The printable STL and both test STLs each have one connected, watertight volume. The fan drawing, screw envelopes and nominal gasket fit the body. The fan occupies a 121.6 mm high pocket with 0.8 mm vertical allowance at each end. The full assembly STEP omits screws and seals.
- The 232 mm top has a 226.8 mm exit span including 11 dividers. Clear widths total 211.4 mm with 7 mm slot height, about 1,480 mm² per side. The slot center is 294.1 mm above the rail. This is wider than the previous roughly 118 mm outlet. It does not establish air speed or even flow. At the modeled position the opening spans 67.6 to 294.4 mm on a plate extending from 28.8 to 282.8 mm. The front 38.8 mm has no directly opposing slot. Reaching further toward the front risks arm contact.
- Onshape reported no interference against the bed, frame, Z group, panels and gantry in the saved 15° pose. The final foot and lip coordinates were measured in the full printer. The model uses a rigid assembly group and imported solids. Edit the included CadQuery source to change the geometry.
- Local triangle checks separately sampled 2,161 orientations, level plus 1–30° in 1° increments at 5° headings, using the V29 study height. Minimum lateral separation of the plate stack from the duct envelope was 11.56 mm. An independent 1 mm Z sweep of the three V29 carriages gave no contact, with about 3.97 mm nearest sampled gap to each front arm. Modeled lower XY joints clear the top by 6.0 mm. The source frame contacts the underside of the feet as intended.
- This is an unprinted first article. No airflow, hot fit or deflection measurements have been made. These checks exclude print geometry, cable and hose movement, assembly tolerances and unmodeled accessories. The existing bed retention and load limits are unchanged.
- Bambu Studio 2.9.2.65 reported success and an empty plate warning for both projects. The command-line log also recorded fill diagnostics, the H2S end routine's T65535 AMS command and a graphics preview error during the full slice. The projects here are unsliced. Review bridges in Studio and generate the machine file locally.

## Editable source

In the Source directory use Python with CadQuery 2.8, NumPy and trimesh. Run **python twin.py**, **python runmesh.py**, **python installed.py**, then **python trial.py**. The included GDSTIME file is the existing drawing reference used by the project. The first script constructs the full housing without any SIBOOR geometry. The Check files record the local fit and slicer results.
