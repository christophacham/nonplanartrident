# 74 · DownDraft nozzle camera

[Camera in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cf7932d2da331031be763e6b) · [Shared cover](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6ce45e180cefb74da51159c) · [CPAP](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) · [Dual 4010](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/524e5aa3394b12a08b73cfb0)

Open **Inspect mount.html** in a current browser with WebGL. Choose the toolhead and use **Cover fit** to see the red lip, **Wire exit** to see the lacing and **Exploded** to separate the hardware. The viewer shows the lower head region. Use the STEP files for measurements.

![Installed views](Mounted%20camera.jpg)

## Hardware for one head

| Count | Item | Selection |
|---|---|---|
| 1 | [AliExpress EZON EZ-EN50S-RT](https://www.aliexpress.com/item/1005010502363575.html) | OV9734, forward-facing 5 mm ultra-short USB module, FOV80, six LEDs |
| 1 each | 74-01 clamp and 74-02 cradle | Printed parts, graphite or black |
| 2 each | M2 × 8 socket head screws and M2 nuts | 3.8 mm head, 1.5 mm hex drive, 4 mm nut across flats, 1.6 mm thick |
| 1 | Flexible USB data lead with separate ring connection | Bare module requires soldering. Prefer a factory-soldered short flexible pigtail if the same board is available. Confirm the dimensions below. |
| 1 | [3.3 V regulator for a 5 V input](https://www.aliexpress.com/item/1005008613121561.html) | 4PINS-3.3V, if a regulated supply is needed |
| As needed | Heat-rated lacing cord, removable electronics-safe neutral-cure silicone | Cord diameter around 0.4 mm. Use a non-corrosive grade compatible with the plastics. |

### Verify the camera before committing to the print

The listing calls the front end 5 mm and gives a 10 × 5.5 × 5.5 mm module envelope. The optical detail, shoulder, bare tail, pads and lead arrangement are estimated from the supplied photo. Measure the sample. The printed design uses a 5.94 mm round bore, a shoulder 4 mm behind the optical face and a nominal 5.08 × 4.00 mm rounded tail slot. The PCB reference is 4.26 mm wide. The right exit accepts a short flexible breakout, with a modeled 1.72 mm jacket. A molded plug, long rigid probe or 7 mm version needs a different cradle.

Check that the fixed-focus lens resolves fine detail at **19.1 mm** from its front face. The seller did not confirm this working distance. The optical axis is 33.3° down, with the lens 16 mm in front of the nozzle and 10.5 mm above its tip. The shoulders and the LEDs must clear the bezel. Adjust the seat if the board rests against the sensor electronics.

The seller lists USB UVC, 720p30 MJPEG, 3.3 V and a 70°C operating ceiling. The module has a separate LED power pad. Confirm its drive requirements with the vendor. Keep raw USB 5 V off the 3.3 V pad. The local lead model shows the mechanical route only. Wire colours and pad locations are illustrative. Preserve the USB differential pair and connect the camera to a USB host. The toolhead CAN harness does not carry camera video.

## Assembly order

![Exploded parts](Exploded%20assembly.jpg)

1. With the head cold and isolated, remove the wave cover to work on its lower lip. Check that the front clamp's hollow bosses enter the two lower M3 access recesses and sit flat. Keep the original M3 hardware. No holes need drilling.
2. Clean supports from the sleeve, wire channel and nut pockets. Trial-fit the two printed pieces around the 2.30 mm cover lip. Both M2 screw shanks run below the original edge. The locator centres are 32.27 mm apart.
3. Fit and test the lead before closing the carrier. Feed the fine conductors through the lens opening first. Slide the board in tail first with the LED ring facing the nozzle and the PCB width parallel to the clamp. Route the wires up through the top relief and out to the right. Allow a little slack at the pads.
4. After checking focus and orientation, secure the barrel with two small dabs of removable electronics-safe silicone through the opposed side ports. Keep it clear of the glass, LED faces and optical path. Allow a full cure. Tie the jacket down through the transverse lacing slot. Avoid loading the pads. Check that the camera cannot slip toward the print.
5. Seat both nuts in the rear hex pockets. Fit the cradle behind the lip and hold the front clamp against the outer face. Start both M2 × 8 screws by hand. Tighten evenly until seated. Check that the cover stays flat.
6. Refit the cover. Use a straight 2.5 mm hex key through the two outer ports to reach the original lower M3 screws. Support the flexible USB lead separately at the toolhead. Check the right-side route for rubbing and the cable loop through the full travel of the machine. Only the local lead exit is modeled.

## Release checks

* Onshape returned no interference between the camera assembly and the selected CPAP or dual-4010 head components. The minimum local gap to a dual-4010 duct was approximately **0.38 mm** at the registration area. Confirm both sides after printing. The CPAP head's nearest non-contact hardware was the hotend fan, approximately 1.31 mm away.
* The lowest point of the mount is about 7.58 mm above the nozzle tip. The new parts retained approximately 1.10 mm of vertical margin above the project's 20.15° static contact cone using its 0.75 mm rim convention. This does not qualify a safe operating tilt.
* A 2.90 mm cylindrical tool envelope cleared the clamp's access holes by about 0.33 mm radially. The original cover and screws have been retained.
* The 0.12 mm ASA project for the Bambu H2S 0.4 mm nozzle test-sliced at 1.80 g and 37 min 41 s, including startup. Check actual orientation, support removal and the thin walls around the pockets. No physical build, thermal soak or vibration test has been performed. Verify the module temperature at the highest intended bed and nozzle temperatures.
* The nozzle hides the contact point directly beneath it. The CAD rays reached the bed immediately ahead and either side at a 0.2 mm gap. Use the other cameras for the far side of the bead.

## Editing

The Onshape camera lives in **70 Cameras and lighting**. Its 43 solids form a closed composite. Both toolhead assemblies include it through the same **74 - EZON nozzle camera and clamp** derived feature in Part Studio 32. The original wave cover solid is unchanged. The full camera STEP uses printer coordinates. The isolated EZON STEP and the printable parts use local coordinates.

To regenerate the STEP and STL files, install Source/requirements.txt and run Source/build74.py. It writes into Source/Generated. The CAD generator, the Bambu project and the browser viewer are separate outputs. Recheck the fit if any dimension changes.
