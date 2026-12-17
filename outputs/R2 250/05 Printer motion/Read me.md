# 05  /  Trident R2 250 • Y120 + Dual 4010

[Open the Onshape motion study](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d5591b95a572f2bcc075bebf) · [Open the synchronized viewer](05%20Printer%20motion.html)

## What to try first

In the 05 assembly, open **Mate features**. Right-click **DRIVE - orbit 0 to 360 deg** and choose **Animate…**. Use 0° to 360°, 120 steps and Single or Loop. The sloped guide holds the bed normal at 20° while the three supports solve together. The plate changes its downhill direction. It does not spin around the printer. The guide leaves common lift free, so the native solver can choose the height. Use the numerical study for a specified centre lift.

Use **X - Dual 4010** and **Y - moving bridge** separately to animate the head and gantry. For independent tilt adjustments suppress **20 deg - suppress for free Z** in 05, then manipulate Z1, Z2 and Z3. Re-enable the constraint to use the orbit. These actions affect the shared study. To try individual drive heights without changing any CAD, use **Independent Z drives** in the HTML file.

The standalone viewer opens locally in a modern WebGL 2 browser. **Play cycle** moves the head, bridge and bed together. The two gap buttons show a side view at the same X, Y and tilt. Open **Under bed** and turn off the plate to watch the slides. The viewer calculates position, stop limits and projected head clearance. Its warnings do not run the mesh intersection engine.

## Main findings

| Test | Result |
|---|---|
| Native Onshape orbit | Reached 360° in the finished 54-instance assembly with no visible mate errors. Native X and Y animations also reached +125 mm. |
| 20° orbit at zero centre lift | At 1° increments, both the centred head and a moving head on a 90 mm radius in the downhill direction cleared tested geometry. Minimum radial stop margin was 10.55 mm. Front Z demand reached ±50.43 mm, rear ±42.12 mm. |
| Level lift under the centred head | Modeled tip contact occurs at about +72.95 mm from the reference. The first 1 mm sample with an intersection was +73 mm. The +90 mm support limit cannot be treated as a head clearance limit. |
| Toolhead on the high side | With a 95 mm radius and 20° tilt, 94 of 180 headings hit the head at +35 mm centre lift. At +39 mm all 180 hit. Some tip projections fall off the square in this deliberate edge test. |
| X/Y grid | One of 676 points hit the 39F cutter stop at X −125, Y −110 mm from the CAD park. Keep the cutter approach separate from normal travel. This is a trial contact with a rigid lever. |
| Independent drive trials | Each Z offset swept −66 to +66 mm in 2 mm increments with the other two held at zero. No new external contacts in those 201 samples. |

### The nozzle sets a tighter limit than the slide stops

The nominal gap below is the **vertical distance from the centre of the nozzle’s lowest face to the tilted sheet plane**. It is distinct from the shortest distance normal to the sheet and from the slicer’s layer height.

| Bed tilt | Largest vertical gap needed just to avoid geometric overlap in the two checked solids |
|---|---|
| 10° | 0.124 mm, rounded up |
| 15° | 0.189 mm, rounded up |
| 20° | 0.259 mm, rounded up |

At 20°, the raw threshold is approximately 0.258 mm. In the 84 mm high-side path, all 348 in-stroke samples at 0.20 mm showed nozzle contact, including 24 with an additional hotend body contact. Twelve other headings exceeded the Z stroke and were excluded. At 0.40 and 1.00 mm, all 360 headings each were in stroke and showed no intersections. The two 4010 ducts cleared the 0.20 mm near-nozzle cases even though the tip did not.

A separate solid check used the original local B-reps with outward orientation corrected for the inverted nozzle solid. It intersected the two lowest hotend solids with an 80 × 80 × 5 mm tilted slab at 0°, 90°, 180°, 270° and 305° downhill. At 0.20 mm the tip overlapped the slab by about 0.0047 mm³. At 0.40 mm the shortest nozzle separation was only about 0.133 mm. The 0.40 mm case is a geometric comparison, not a print setting. Measure the actual tip flat and nearby hotend profile before choosing an operating margin. Prioritize nozzle geometry and a tilt-dependent clearance check before changing the Y frame.

## Scope and reproducibility

The Onshape study uses [05A moving groups](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/92a5e8caf195974087b1d0b6) and [05B joint definitions](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/dec3b62aa1786fc7caaed276). 05A is a separate copy of the 249-body 5M level import. Later revisions of the installed bed need to be reconciled with this copy. Ten rigid groups and four study datums drive the model. The small driver and axis datums are construction aids, not purchased hardware. Two parked belt shapes and a mixed group of stationary and travelling fasteners are suppressed only in 05.

Files 01–08 contain 3,769 sampled cases including repeated endpoints and deliberate collision cases. These were computed outside Onshape from project meshes and solids. The model follows the existing Y120 kinematic solution, including lateral drift, yaw, radial travel and roll. It tests the moving bed against the head, beam and static structure, the head against beam and static parts, and the beam against static parts. The 33 recurring guide and screw contacts listed in Reference contacts.txt are excluded by pair. Internal bed contacts and static-to-static pairs are outside this test. The local version moves the identified bridge screws and T-nuts with the beam. Its geometry includes the frame, Z drives, gantry, 39F, 20F, twin blowers, 40B ducts, deck, cameras and lights. It omits lower electronics and trim present in 05. Fixed mesh sources predate some small changes to Main. Fields headed “new” compare with the level centred baseline. Blank contact fields mean no new tested pairs in that sample.

The centre-lift datum is the original level model, with support offsets limited to −110 through +90 mm. The X/Y zero is the inserted CAD head position. The analysis uses the lowest point of the modeled nozzle at approximately (−195.004, 153.251, −205.449) mm. The sheet top at level is −278.400 mm. The model treats the sheet as flat. The independent offline tests prescribe Z heights numerically. Onshape animates one mate at a time. Neither model includes motor dynamics, compliance, flexible wiring, belt deformation, print buildup or thermal distortion. Intersections between samples and real tolerances remain unverified. No machine commands are provided.
