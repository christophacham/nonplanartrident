# DownDraft 78 · One-piece M3 camera cover

[CPAP head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) · [Dual 4010 head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/524e5aa3394b12a08b73cfb0) · [32 Shared cover](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6ce45e180cefb74da51159c) · [31 Hardware](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fa7dcd04ebc0ba141e680df3) · [65 Wiring](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5baf74732c60b3c338fd693b)

**Print 78 Faceplate.stl or use H2S - Faceplate.3mf.** Only the red faceplate is printed for installation. The separate sample lets you test the lower seat, heat-sets and bridge first. Open Inspect 78.html locally in a WebGL browser to rotate the two installed heads, inspect the section and separate the hardware.

![Installed](Installed.jpg)

## Build list

| Quantity per cover | Item |
|---|---|
| 1 | Red ASA faceplate with integrated fan pocket, lower V-seat and lead passage |
| 4 | Standard Voron M3 brass heat-sets, 5 mm outside diameter × 4 mm long. Two upper mounts and two angled camera mounts |
| 4 | M3 × 6 button-head screws, two for the original upper attachment and two for the bridge |
| 1 | Flat 1.00 mm stainless steel bridge. Use the supplied DXF or bridge STEP |
| 1 | Small insulating compliant pad. Footprint approximately 3.18 × 2.18 mm. Determine free thickness from the actual gap and material response |
| 1 | [EZON 5 mm camera](https://www.aliexpress.com/item/1005010502363575.html) with six integral LEDs. Reuse the NC76 connection |
| Reuse | 25 mm fan, two upper M3 × 25 and two lower M3 × 40 front screws, existing ducts and cable restraints |

A previously built machine needs two additional heat-sets and two additional M3 × 6 screws for the bridge. Fit four fresh inserts when replacing the printed cover. The M2 hardware and loose camera clip from earlier studies are omitted.

![Bridge drawing](Bridge%20drawing.png)

The DXF is a single flat profile in millimetres on Z = 0. The two Ø3.36 mm clearance holes are on 13.60 mm centres. Outside dimensions are 20.10 × 6.84 mm with four R3.10 corners. Deburr the strip, including the holes. Use the current bridge files. The earlier proposal used different dimensions.

## Fit sequence

1. **Try the sample.** H2S - Sample.3mf is a cropped lower seat, not an extra part of the assembled head. A Bambu Studio test slice estimated 2.41 g ASA and 47 min 16 s. The full part estimated 13.74 g and 1 h 28 min 22 s including startup. Both projects use the H2S 0.4 mm profile, 0.12 mm layers and four walls. Check supports, orientation, bed type and filament before slicing.
2. With the machine cold and isolated, clear the insert recesses and cable slot. Set the two lower inserts square to the sloping bridge lands. Set the two upper inserts from above. Use the 4.6 mm pilot holes in the print master and match the heat-setting method to your actual inserts. Confirm all four are flush and the two upper front screw heads can still pass. The upper passages are close to the top inserts. Check for bulging.
3. **Fit the camera off the machine.** Check the real collar before using the bridge. The model assumes a 5.32 mm structural collar and a 4.44 mm neck, with stepped shoulders either side. Seat the collar in the V and lay the prewired lead in the open channel. Confirm the ring faces the tip, all six LEDs are unobstructed and the pad bears on the structural barrel only.
4. The model represents the pad compressed, with about 0.45 mm at the centre in the nominal position. Select a heat-rated insulating pad using its compression data. Install the strip with the two lower M3 × 6 button heads. Start both screws by hand and tighten evenly until the strip rests flat on both printed shoulders. Check for bottoming, bowing, distortion and looseness. Do not use higher screw force to compensate for a wrong pad thickness. Check image orientation and focus before final installation.
5. Fit the 2510 fan against the two registration pins. Check seating and impeller clearance. The pins locate the frame. Verify that the actual fan stays retained and does not walk back or buzz. If the fan is loose, secure the stationary frame with a removable electronics-safe retainer before operation. Keep any retaining material clear of the impeller and cooling passages.
6. Install the cover using the original front and top positions. The fan and impeller move together 0.65 mm toward the front of the printer relative to the previous design. This is included in the deeper pocket and in the named translation feature in studio 31. Do not shift them a second time. The lower front holes are plain screw passages and stay accessible. To service the bridge, remove the cover first.
7. Route the camera lead through the right-side relief. The NC76 USB route is unchanged. Secure the jacket independently so that travel does not pull on the board. The electrical model uses the centred position. Allow for real anchors and movement. The camera needs regulated 3.3 V. Verify the LED feed separately against the actual board.

![Exploded assembly](Assembly.jpg)

## Verification and limits

The single printed body was rebuilt from the fan envelope, fastener axes, optical geometry and clearance requirements. It does not use the shape of the old cover. The two upper screws and inserts retain their previous printer positions. Both linked head assemblies passed static Onshape interference checks. The old 2510 fan envelope intersected the original dual-4010 ducts by about 0.40 mm. The final fan shift leaves about 0.25 mm from the housing to each duct in the local meshes. The lower screw stops meet the ducts by design. Check these faces for print artifacts. The NC76 jacket has roughly 0.32 mm clearance at the modeled channel. The new cover adds about 0.98 mm of minimum vertical margin above the project's previous 20.15° static cone using the 0.75 mm nozzle rim convention. This does not establish a safe tilt or dynamic operating limit.

The centre ray clears both heads, aiming 35.5° down at a point 1 mm forward of the nozzle on a 0.2 mm layer gap. Check the actual camera at approximately 19 mm working distance. The nozzle obscures the exact contact patch. The camera and pad are reference models. Check retention and image drift after a cold travel check, a thermal soak and repeated reversals at increasing speed. Verify that the actual module stays within its temperature rating. This is CAD and slicer verification. No physical fit, thermal, cable fatigue or acceleration test has been performed.

## Files and editing

* **78 Print master - pre-installation.step** is the single printable solid with undersized heat-set pilots. The matching STL is oriented face down.
* **32 DownDraft Bambu - wave cover.step** is the installed 11-solid Onshape import with space for the fitted inserts. **78 Cover with EZON and hardware.step** also includes the camera and local lead. Use the print master for making the part. The existing derived camera and NC76 harness remain separate links in Onshape.
* **Source/build.py** regenerates the cover, sample and bridge using the four supplied upper hardware references and dependencies in requirements.txt. The 2510 transform is applied separately in studio 31. In printer coordinates it is [0, −0.65, 0] mm on the 2510 frame and impeller. The Bambu projects and interactive preview are snapshots.
