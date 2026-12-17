# Trident R2 250 · IMX415 camera arms

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [C](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/06dc2ca19b6770282879df0c) · [E](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/251e457e86d134d6f9f79fff) · [F](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/33e803051bbe02258fe76d0f) · [G](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/86a3a8dda601fcb348a01cd7) · [Saved version V49](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/9e36cdfd7699b8c9e99e3623/e/e1fc7d536dc0dd2fdafa8b66)

**Print the seat test first.** The 5.9 g sample reproduces E’s camera end. It checks the shoe, washer and screw on a real camera. The four finished arms are each one ASA part. No printed joints, extra covers, inserts or glue are needed.

Open **Inspect mounts.html** in a WebGL browser. Choose C, E, F or G. Use **Exploded** to see the hardware, **Arm** to inspect the printed part and **Print side** to see exactly how it sits on the plate. The viewer includes a short section of the upright for context.

![Four camera arms and installed views](Four%20mounts.jpg)

## Show and hide cameras in Main

Expand **70 Cameras** in the main assembly. Hover over a station and click its eye to hide or show its camera, bracket and fasteners together. The folder eye toggles all four frame stations. For the nozzle sensor alone, expand the active DownDraft head, its 32 wave cover and **76 EZON camera**.

Use **Display states** on the assembly toolbar for saved combinations.

| State | Visible geometry |
|---|---|
| Cameras - All on | Printer, four frame stations and nozzle sensor |
| Cameras - All off | Printer with its cover and integral clip, all five cameras hidden |
| Cameras - Nozzle only | Printer and nozzle sensor, frame stations hidden |
| Cameras - Frame kit only | Four frame stations and their hardware in isolation |

The assembly constraints are in **70 Cameras - frame mates**. The five current camera models are in the document folder **70 Cameras**. Their source files are in **99 CAD imports - source files → 70 Cameras - STEP sources**. The retired 74 clamp is available in V48. V49 is the full document snapshot with the independent camera controls.

## Check the actual hardware

The reference is the [IMX415 with the 4K 2.8–12 mm lens](https://www.aliexpress.com/item/1005008657226691.html). The housing is modeled at 40 × 40 × 49 mm with an overall length of 86.5 mm. The shoe, cable exit and lens hardware are estimated.

- Measure the raised foot and its offset from the front of the housing. The nominal foot is 20 × 20 mm and projects 5 mm. The open-sided recess is 1.25 mm deep, with a 20.7 mm square footprint and a 0.5 mm lead-in around the bottom of the pocket. A matching foot should bear on the base and register against the remaining edges. Reject rocking or interference. The fixed seat trades the previous slot adjustment for repeatable aim.
- **Verify the camera thread and usable depth before inserting a screw.** The seller’s “6 mm” description does not establish pitch. M6 and ¼-20 UNC are incompatible. The CAD fastener is illustrative. With 8 mm of arm and a 1 mm washer, a 12 mm screw provides about 3 mm of thread entry. Choose length and engagement to suit the actual socket and avoid bottoming out. The through-hole has 6.9 mm nominal clearance.
- For the four frame attachments use eight M3 × 10 button-head screws and eight matching M3 T-nuts for the 2020 slot. The rail pad is 6 mm thick, leaving 4 mm past its bearing face. Confirm adequate engagement with your actual nuts. The projection on the pad is 5.3 mm wide at its base and 1.05 mm deep for a 6 mm slot. The 0.32 mm perimeter relief leaves the centre of the pad flat on the post.
- For the four cameras use four matching camera screws and four flat washers, nominally 12 mm OD × 1 mm with a bore that clears the screw. Keep the washer fully seated under the arm.

## Print

Use the supplied STLs at 100% scale, in millimetres. **The broad, unmarked face goes down. The recessed letter faces up.** Keep this orientation if transferring the meshes to another printer. The long curved edges and window walls follow the print plane. The screw bores have small roofs to limit horizontal bridging.

| H2S project in Print | Material estimate | Time including startup |
|---|---:|---:|
| H2S - Seat test.3mf | 5.9 g | 48 min |
| H2S - C E F G.3mf | 124.2 g | 6 h 46 min |

Bambu Studio 2.9.2.65, H2S 0.4 mm nozzle, ASA, 0.20 mm first layer, 0.16 mm layers, 5 walls, 6 top and bottom layers, 35% gyroid. Both plates sliced with support off, zero support paths and no slicer warning. A brim is optional if your ASA lifts. Check the filament preset, plate and adhesion on your printer. Inspect the small bridges, first-layer edges and slot key. The camera foot must sit flat before tightening.

## Install

Face the printer. Measure **both screw centres down from the top of the frame** on the listed face of the vertical extrusion. Camera positions and optical axes match the previous C, E, F and forward G layout. The black rear panel stays in place. Side and front clearances assume the open frame.

| Arm | Upright | Slot face | Screw centres | Starting zoom | View |
|---|---|---|---:|---:|---|
| C | Rear left | Left | 50 / 112 mm | 3.85 mm | High view across the rear wall |
| E | Front left | Front | 175 / 243 mm | 3.75 mm | Low view of nozzle and first layers |
| F | Front right | Front | 52 / 119 mm | 3.5 mm | High print overview |
| G | Rear right | Right | 189 / 240 mm | 4.35 mm | Low view over the side cooler |

1. Seat the key in the slot. Start both M3 screws and bring the flat land against the post evenly. On F use a short 2 mm hex key on the upper screw before adding the camera. An 84 mm shaft clears the bare arm. A straight 200 mm driver hits the wrist.
2. Lower the camera foot into the seat. Fit the washer and verified screw from below. Confirm that the camera cannot twist under light cable pull. Avoid crushing the printed seat.
3. Leave a relaxed USB loop at the grommet. Tie the jacket through the opening and to the fixed frame, clear of the belts, gantry, fans and spool. The model includes only the cable stub. Confirm the full cable bend on the printer.
4. Check the field of view, focus and lock rings. At the widest 2.8 mm setting F can see its own support on the right. Start near 3.5 mm and zoom in slightly if an edge appears.
5. Check full travel cold and slowly, including bed tilt and the rear corner, then repeat after a supervised warm-up. Inspect for movement, warping, loosening and vibration before relying on the image.

## What was checked

Each station reimported as a closed composite with 36 bodies. Centroids and volumes matched the 144 bodies in the previous installation. The rigid group holds the four stations together. Its fastened mate connects C to the R2 chassis. Onshape still indicates degrees of freedom on the four instances. The verified relationships are relative to the chassis.

Onshape reported no camera interference in separate checks against the chassis with standard content, the lift, installed lighting, wiring, cooler parts, CPAP head and hose, and Dual 4010 head and guides at the tested positions. The display presets were tested with CPAP and Dual 4010. The read-only version opened with CPAP selected. These were selected static checks. They do not certify all component pairs or all moving positions.

The local CPAP motion model sweeps the beam over 250 mm of Y travel and the head over 250 mm in X and Y. G’s lens hood is closest to the moving beam, with a conservative modeled lower bound of 3.99 mm. G has about 2.17 mm at the fixed rear panel clip. F has about 4 mm at the modeled light wiring. The parts have not been physically printed, heat-tested or vibration-tested.

A comparative linear elastic model used the same 1 N downward load over the camera seat, a fixed post bearing plane and solid isotropic material for the previous arms and these replacements. Predicted vertical deflection decreased about 43% for C, 31% for E, 19% for F and 61% for G. These figures compare shapes. Print anisotropy, infill, joint movement, cable forces and temperature were excluded. They provide no load rating.

## Files and revisions

The **CAD** folder includes one standalone STEP per arm and four complete camera station STEP files in printer coordinates. A station includes the arm, its hardware and the camera. The stations are already installed in Main. Use **Print** for the oriented meshes and slicer projects.

The Python source rebuilds the solids, STLs, test piece and assemblies. With Python 3.12, DejaVu Sans Bold and the packages in **Source/requirements.txt**, run `python Source/build.py`. Outputs go to **Source/Generated**. Station coordinates are in **positions.py**, arm profiles and seat cuts in **arm.py** and camera geometry in **reference.py**. If measurements differ, change the corresponding parameters, rebuild, reslice and repeat the fit checks. The 3MF projects and HTML viewer preserve the checked revision.
