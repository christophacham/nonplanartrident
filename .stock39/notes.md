# V23 · Passive Crossbow for the existing DownDraft

[Open tab 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888) · [Saved V23](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/8fb255bdd3159a12fa9df161/e/1f16b22564d83a9543df7888) · [Interactive preview](Explore%20the%20motion.html) · [Movie](Passive%20Crossbow.mp4)

![Stock head and frame-mounted contact pad](Corner.png)

**Only the dock changes.** Keep the existing toolhead, upper cutter plate, lever, duct, wiring and fasteners. No shoe, adhesive, insert, shim or replacement part goes on the head. The gold in the illustration marks a section of the original duct. The two printed pieces are the charcoal guide and red slide with an integral contact pad. The servo remains the installed design in 36. This passive alternative is a separate CAD bench in 39.

## Operating principle

The outermost face at the left duct and crown joint touches the smooth face of the pad. Moving left another 11 mm drives the slide down 11 mm on its diagonal track. The head then moves rearward with X fixed, maintaining contact as the pin operates the original lever. Moving forward releases the lever. Only then can the head move right so the spring can lift the pin.

Double-click **Passive cutter cycle 1** in tab 39. Use 0 for approach, 25 for down, 50 for the trial press, 75 for release and 100 for parked. The duct sections are visible by default. Select **Hide duct section** for a clearer view of the pin. The portion of the pivot block under the original screw is relieved in the display reference only.

**Enter from the right only.** Allow a provisional 16 × 25 mm front-left keep-out for printing, idle travel, homing and recovery. A rear entry can hit the parked pad or the pin. The spring cannot retract the slide if the head is still holding it down. These dimensions describe the CAD model and are unsuitable as direct printer commands.

## First fit

Print the [fit strip](H2S%20-%2001%20Fit%20coupon.3mf) first. From the long slot it checks a 4.30 mm guide, M3 and M2 heat-set pilots, and a Ø3.08 mm pin bore. Then use [both dock parts](H2S%20-%20Both%20dock%20parts.3mf) or separate plates for the [guide](H2S%20-%2002%20Guide.3mf) and [slide](H2S%20-%2003%20Slider.3mf). The [individual STEP and STL files](Parts) include print pilots. The full bench STEP has occupied insert seats and head references. Use the V23 print files together. The guide has a shorter slot than the earlier prototype.

All four H2S projects reopened and sliced in Bambu Studio 2.9.2.65 with return code 0 and empty plate warnings. The console flagged T65535 in the H2S end sequence. Review the end sequence, support removal and filament selection in Studio. The projects use a 0.4 mm nozzle, 0.16 mm layers, five walls, 35% gyroid and ASA in slot 1. The combined plate is estimated at 19.27 g and 1 h 48 min. The coupon is separate. Printer sounds are omitted and no machine G-code file is included.

| Count | Hardware | Fit |
|---|---|---|
| 2 pairs | M3 × 10 screws and M3 T-nuts | 2020 frame |
| 4 | M3 heat sets, Ø5 × 4 mm | One in the fixed guide and three in the slide |
| 1 | M2 heat set, Ø3.6 × 3 mm | Pin clamp |
| 4 | M3 shoulder screws with Ø4 × 6 mm shoulder and 4 mm threaded end | Two diagonal guides and two spring anchors |
| 1 | Ø3 × 18 mm smooth pin | About 12.45 mm exposed below the nose |
| 1 | M2 × 8 flat-point set screw | Pin retention |
| 1 | Extension spring | Check actual eye retention, rated extension and force |

1. Remove support from all contact areas. Smooth the pad on the dock side. Leave the duct untouched. Install the M3 heat sets in Ø4.4 × 4.53 mm pilots. Two go on the slot side, one on the moving spring boss and one on the fixed spring boss. Fit the M2 insert in its Ø3.2 × 3.43 mm pilot. The iron must reach 8.2 mm into a Ø4.7 mm recess.
2. Secure the pin with the flat-point screw. Fit the slide under the keeper and install the two guide shoulders. Check free travel. The nominal side clearance is 0.17 mm. The lower stop allows 0.25 mm of extra vertical travel past the nominal working point.
3. Fit the return spring on the remaining shoulders. The eye centers move from about 21.21 mm apart at rest to 36.77 mm when deployed. The model illustrates motion only. Choose the lightest spring that reliably overcomes friction and weight, stays captive and returns the pin at operating temperature. Check the supplier's permitted working length.
4. Try the slide by hand on a spare upright first. Test entry with the real head gently and with power off. Stop if the duct flexes, moves at the joint, catches the pad or develops wear. Check that the slide does not bind when pushed at its outer end. Confirm lever release and complete retraction every time, including interrupted cycles, before considering powered operation. If the duct cannot drive the slide gently, keep the servo version.

## Validation

The [approach study](engage.csv) tested 85 poses. The smallest modeled pin clearance was 0.72 mm. Other slide surfaces had about 0.76 mm clearance excluding the intended pad contact. The [press study](press.csv) covered 79 poses. The nominal pin meets the lever after 1.20 mm and the trial 19° stroke ends at 10.33 mm total rearward travel. Contact is intentional at the pin and pad. The [corner study](edge.csv) includes rejected entry routes. Negative gaps or named overlaps indicate interference.

The 221-position guide check found contact at the upper stop as intended. A conservative sweep of the parked rigid head outside the reserved corner gave a lower bound of about 0.61 mm to the bridge. The model does not establish spring force, wear, flexibility, pin retention, manufacturing accuracy or cutting reliability.

Source/rebuild.py uses CadQuery, NumPy and trimesh to rebuild the print parts and bench into Source/Rebuilt. The STEP bench is oriented for viewing. Changes to the part envelopes may require updating the body-center selections in the 39A motion feature.
