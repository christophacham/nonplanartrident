# Trident R2 250 · V14 twin-guide screw dock

[Live printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V14](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/a314d09df17b2bc7dea12401/e/e1fc7d536dc0dd2fdafa8b66) · [Previous V13](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/ae5dcb6806ae69d41c41464d/e/e1fc7d536dc0dd2fdafa8b66) · [Motion study](Twin%20guide%20cycle.mp4)

![M3 hardware and mounting positions](V14%20screw%20dock.png)

**Bench-fit prototype.** The six new screws use a 2 mm hex key. Undo the two post screws to lift the whole dock off the extrusion for service. The small horn screw and follower axle retain their original hardware. The two guide screws need more withdrawal room than the top rail allows, so assemble the slide before fitting the dock to the upright.

## Hardware

| Quantity | Where | Reference |
|---:|---|---|
| 2 | Front-left extrusion | M3 × 10 button-head socket screws with two M3 drop-in T-nuts for the modeled 6 mm slot. Verify the actual nuts seat against the lips. |
| 2 | Servo ear clamps | M3 × 6 button-head socket screws, each with a 3.2 × 9 × 0.8 mm large washer. The washers bridge the ear and the printed pad. |
| 2 | Guide and spring axes | [M3 shoulder screws](https://www.accu.co.uk/metric-socket-shoulder-screws/637082-SSH-M3-35-4-A4) with smooth Ø4 × 35 mm shoulders, 4 mm threaded tips and Ø6 × 3 mm heads. The shoulders are the running surfaces. |
| 4 | Reusable threads | [M3 × 5 × 4 Voron heat-set inserts](https://cnckitchen.store/products/made-for-voron-gewindeeinsatz-threaded-insert-m3x5x4-100-stk-pcs). Two for the ear clamps and two in the lower spring seats. |
| 2 | Crosshead | 4 mm shaft, 6 mm OD, 8 mm long bushings. The old 3 mm bushings will not fit the new screws. Check the running fit and bushing retention before assembly. |
| 2 | Return | Verify the spring ID clears Ø4 mm through the full stroke. Modeled ID is 4.82 mm, with 18.8 mm seat spacing parked and 5.8 mm down. |
| 6 | Servo lead | [Print one first](Clips/2020%20push-in%20wire%20clip.stl). All six are identical. They need no screws. |

## Assembly

1. Use the [pilot-hole upright STL](Upright%20-%20insert%20pilot%20version.stl) or [editable STEP](Upright%20-%20insert%20pilot%20version.step) for the bracket. The 4.4 mm pilot is a starting assumption. Check a coupon with the actual insert and print material. The installed assembly shows finished seats and should not be used as the print master.
2. Fit the two lower inserts from underneath, flush at both ends of the 4 mm shelf. Fit the two servo inserts from the front. Verify the guide axes stay parallel and free of displaced plastic. Check that the screw shoulders can seat on the brass and the thread tips have clearance.
3. Keep the horn off until the servo and slide are fitted. Locate the MG90S ears on the two small bosses. Secure both ears with the wide washers and short screws. Check ear spacing, case, spline and washer overlap against the purchased servo. No enlargement of its holes is intended.
4. Install the two bushings in the [crosshead](Crosshead.step). Seat and retain the Ø3 × 25 mm contact pin in its 7 mm blind seat. The STL labeled gauge is for dimensional checks. The pin wall, retention and loaded slide are untested.
5. Place the two springs on the lower seats. Hold the slide above them. Insert each shoulder screw from the top through the bushing and spring into its lower insert. Start both before seating either. Check for free return across the full travel. Fit the roller and horn with the slide parked. The spline is a smooth reference in the model.
6. Use the M3 T-nuts and two M3 × 10 screws at 61.5 mm centers to attach the dock. Verify the post nuts match the actual profile. The screw lengths assume a 5 mm mounting land.
7. Follow [the internal route](Clips/Inside%202020%20routing.png). Lay the cable inside the underside slot of the top-left rail first. Press in four clips and add two in the inward-facing slot of the rear-left post. Retain the lower run at the three existing anchor points. The Ø3.2 mm cable envelope runs about 880 mm to the rear tail, excluding terminal and controller allowance. The rear panel stays intact.

## CAD checks and limits

Open [36 Crossbow](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797) and double-click **Crossbow pin travel 1**. Preview 13 mm for deployment. Cancel the preview or restore 0 mm for parking. [37 Internal servo lead and 2020 clips](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/74fdb1af38370db3e1b0630e) remains fixed to the printer. The [27-body dock STEP](36%20Crossbow%20-%20MG90S%20retractable%20dock.step) and [seven-body route STEP](Clips/37%20Internal%20servo%20lead%20and%202020%20clips.step) use the same printer coordinates.

Onshape reported no top-level interference between the parked dock, cable set and chassis. The dock solids were checked separately at 0, 6.5 and 13 mm drop. The [motion samples](Cutter%20motion%20samples.csv) show 0.88 mm nominal pin-to-lever clearance on entry and about 0.91 mm slide-to-bridge clearance. The printed clip fit, cable retention, spring force and actual cutter stroke need physical checks. The nominal entry point sits only 0.5 mm from the left and 0.15 mm from the front of the modeled bed square. Confirm reach and mechanical stops by hand before powered travel. The 19° lever motion is illustrative. The original cutter screw has a small internal overlap in the imported linkage model. No firmware changes or machine commands are included.
