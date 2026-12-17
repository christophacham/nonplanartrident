# IMX415 frame cameras · Trident R2 250

[Main assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Current Part Studio](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/06dc2ca19b6770282879df0c) · [AliExpress camera](https://www.aliexpress.com/item/1005008657226691.html)

Keep the black rear panel. Leave the front and sides open. The three IMX415 cameras bolt to stationary 2020 uprights with one printed bracket each. The raised camera on the left looks in through the open side. The separate nozzle camera is outside this frame kit.

![Placement](Placement.jpg)

The Onshape folder **70 Cameras** contains **72 IMX415 CEF** and [73 Rear camera - bed level](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/8fe73bac96e0fdcd0e2a8d41). Together they provide four frame-mounted views. Both are in the matching assembly folder. The frame mate locates 72 and the group holds 73 relative to it. Onshape reported no interference between the installed kit and the checked chassis, lift, cable cover, CPAP, dock, spool, cooling and wiring components at the assembled pose.

## Installation

Use the **4K 2.8–12 mm** version in the product drawing. Each bracket takes two M3 × 8 button screws and two matching slot nuts for the 2020 profile.

Measure screw centres down from the top of the frame. Left and right are from the front of the printer. Start at the shortest focal length, then zoom, focus and lock each camera independently.

| Camera | Upright and slot face | Screw centres | Aim | Initial zoom | Focus target |
|---|---|---|---|---|---|
| E · nozzle | Front left, facing forward | 189 and 239 mm | 34° inward, 12° down | 3.75 mm | 295 mm |
| F · overview | Front right, facing forward | 70 and 120 mm | 34° inward, 32° down | 3.5 mm | 317 mm |
| C · rear wall | Rear left, facing left | 65 and 115 mm | 34° towards the front from the inward normal, 32° down | 3.85 mm | 298 mm |

The drawing gives 86.5 mm overall, 49 mm of housing length and 40 mm height. Estimated features include 40 mm width, the ring diameters, locks, mounting shoe and lead exit. The model shows the start of the USB cable. Allow space for each cable to turn and secure it to the fixed frame clear of the belts, fans and moving parts.

**Check one real camera before printing the set.** The listing calls the mount a 6 mm thread. Verify the pitch, usable thread depth, boss dimensions and offset. M6 and 1/4-20 screws are different. The generic screw in CAD represents a 10 mm under-head length through a 6 mm platform and 1 mm washer. Size the real screw to the actual thread and engagement. The 6.9 × 11 mm slot provides a little fore/aft adjustment. The bracket sets the pitch. Rotate the camera on the seat to fine-tune aim, then lock it down. Check for slip, vibrations and cable pull before operation.

The three STL prototypes in Print are also laid out in the Bambu H2S 0.4 mm project with ASA, four perimeters and supports. A test slice estimated 94.7 g and 6 h 11 min including startup. Check support contact, orientation and material settings before printing. There has been no physical fit or heat test.

![Hardware](Mounts.jpg)

## What the cameras see

**E** is the primary nozzle view. **F** is the most useful single overview of the work and top surface. **C** fills in the rear face. The moving beam can obscure C while the head crosses the print. For a useful inspection frame, choose an existing moment when the gantry is forward of the object. The three views are complementary over time.

![Camera views](Camera%20views.jpg)

The lens model uses an ideal 3840 × 2160 active crop with 1.45 µm pixels from the [Sony IMX415 flyer](https://www.sony-semicon.com/files/62/flyer_security/IMX415-AAQR_Flyer.pdf). Setup.csv lists the predicted full horizontal field and scene width perpendicular to the optical axis at 250 mm. Check these values with a ruler in the final capture mode and retune zoom and focus. Sensor cropping, lens distortion, optical centre, near focus, exposure, lighting and vibration can change the actual result. [Field of view calculation](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/understanding-focal-length-and-field-of-view/).

![Gantry](Gantry.jpg)

## Coverage of C, E and F

See [the four-camera study](../Rear%20camera%2073/Read%20me.md) for the additional rear view and combined results.

The earlier optical study used the project's CPAP motion model, fixed frame, retained black rear panel, side fans, a conservative rear cable-cover envelope, and camera fixtures. Its measurements predate the removal of the top-rail hardware. It sampled 48 head positions over the 250 × 250 mm working area, excluding the cutter keep-out. The ray model uses a simplified lower bed and does not reproduce every current Onshape revision. The tests measure geometry and do not certify the full machine's swept clearance.

* Nozzle.csv checks an empty-bed line of sight to a point roughly 0.25 mm below the nozzle tip. E saw that point in 48 poses, F in 14 and C in 10. At least two cameras saw it in 23 poses. This cannot guarantee a sharp bead close-up during extrusion.
* Sightlines.csv uses 2,601 plate points on a 5 mm grid. Combined visibility at first-layer height averaged 99.99% and the lowest sampled result was 99.85%. For four separate 12° tilt examples with the plate centre lowered to Z −238 mm the lowest result was 98.23%. These are independent optical scenarios.
* Five opaque test blocks were checked across the same poses. For the centred 120 × 120 × 100 mm block, the combined views averaged 92.66% of samples on the top and four sides, with 80.77% in the worst sampled pose. All sampled faces became visible across the sequence. Individual poses can hide an entire face. Concave objects and self-occlusion can create additional blind spots.

The combined STEP has 108 solids, with 36 per camera station. Individual station assemblies are in printer coordinates. The standalone camera file uses its front rim as the origin. To edit the generated models, install the Python dependencies in Source/requirements.txt and run build.py from that folder. It generates the three cameras and fixtures in the printer coordinate system. When changing lens positions, also update the bracket geometry and repeat the clearance checks.
