# DownDraft 81 · Integral camera clip

[CPAP head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) · [Dual 4010 head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/524e5aa3394b12a08b73cfb0) · [32 Shared cover](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6ce45e180cefb74da51159c) · [31 Hardware](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fa7dcd04ebc0ba141e680df3) · [65 Wiring](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5baf74732c60b3c338fd693b)

**Start with H2S - Sample.3mf.** This is a short section of the faceplate with the actual clip and lead relief. It is a fit gauge only. The finished mount uses one red ASA print with two flexible arms. No separate camera screw, insert, pad, adhesive or metal bridge is required by the design.

![Clip, insertion and installed views](Integral%20clip.jpg)

Open **Open ring.html** locally to rotate the installed assemblies, inspect the rear cable path and move the camera in and out. The animation illustrates the motion. It does not predict forces or material strain.

## Fit the module before committing to the cover

1. Measure the narrow neck immediately behind the six LEDs on your [EZON camera](https://www.aliexpress.com/item/1005010502363575.html). The model assumes a 4.44 mm neck and a 1.67 mm gap between shoulders. The printed ring is designed with a 4.53 mm seat, 3.99 mm mouth and 1.22 mm axial width. Nominal opening travel is 0.23 mm per arm during insertion. The shoulders provide axial capture and the flat tail pocket limits rotation. An unstepped barrel will need a different seat.
2. Clear any strings and support residue. With the camera disconnected and the sample off the machine, lay the rigid tail over the channel and align the neck between the jaws. Press the structural barrel sideways through the opening while supporting the sample. Keep pressure off the glass, LEDs, PCB and wires. Stop if it needs force. Both tips must return around the neck with the LED face exposed. To release, ease the tips apart and lift the barrel.
3. Check for axial play, twisting, cracks, stress whitening and permanent opening. Reject a loose or damaged fit. Recheck the grip on the complete print. The crop and full cover can cool differently.

## Printing

| H2S project | Bambu Studio estimate including startup | ASA |
|---|---:|---:|
| H2S - Sample.3mf | 40 min 17 s | 1.64 g |
| H2S - Faceplate.3mf | 1 h 22 min 42 s | 12.57 g |

Both test slices used a 0.4 mm nozzle, 0.12 mm layers, four walls and automatic supports. Keep the front face on the build plate. Confirm your printer, build surface and filament before slicing. The checked toolpaths left the clip centre and rear relief open. Inspect both jaws for fusing before inserting the camera.

## Install and check

- Use the cold, powered-off toolhead. The two upper heat-set holes in the full print are Ø4.6 mm pilots for standard Voron M3 inserts, 5 mm OD × 4 mm long. Fit them before installing electronics. Retain the top M3 × 6 screws and the original four front fasteners. Remove all revision 78 camera retention hardware.
- Retain the existing 2510 fan position from revision 78, already shifted 0.65 mm forward in studio 31. Check the fan frame sits securely on the pins and the impeller turns freely. Dry-fit the lower lands against the ducts before tightening. The modeled side fan clearances approach zero near the mounting faces. Check for any preload or distortion.
- Seat the camera with its LED ring toward the nozzle. Feed the lead through the right-hand relief into the existing NC76 route. Secure the jacket independently of the PCB and clip. Leave enough slack for full travel without touching the fans. The modeled route has about 0.32 mm clearance at the exit.
- Verify the image and grip before moving. The 35.5° downward centreline clears both heads and targets 1 mm in front of the nozzle at a 0.2 mm layer gap. Check focus at about 19 mm. The tip hides the exact contact point.
- Check full travel cold and slowly, then recheck after a supervised thermal soak within the camera's temperature rating. Increase acceleration gradually only after the clip holds. Stop if the view shifts or the clip softens, cracks or releases. This prototype has no physical retention, fatigue, temperature or speed rating.

## CAD and source

Both head assemblies reported no static interferences in Onshape for the chosen cover, hardware and ducts, including the dual 4010 fans. Standard content was excluded. This is a nominal geometry check. The camera barrel and shoulders are estimates.

- **81 Printable cover.step** is the single printable body. **81 Faceplate.stl** and **81 Fit sample.stl** are the print-oriented meshes.
- **32 DownDraft Bambu - wave cover.step** is the Onshape replacement with the four upper hardware parts. The derived EZON camera stays linked separately. **81 Installed with camera.step** includes the reference module for inspection. Both installed models use finished insert bores.
- Run **python Source/build.py** with the dependencies in **Source/requirements.txt** to rebuild the print files and five-body Onshape import in **Source/Generated**. The clasp profile is in the clasp function. The viewer, camera assembly and slicer projects are snapshots. Keep the previous revision 78 STEP for rollback.
