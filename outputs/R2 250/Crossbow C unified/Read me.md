# Crossbow C · V21

[Main · tab 36](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797) · [V21 printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/360f1cef27037c72b7221203/e/e1fc7d536dc0dd2fdafa8b66) · [Motion preview](C%20-%20pivot%20cycle.mp4) · [V17 dock](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/0625bacc7f3c6e455b3d7444/e/f902ff0d6f43eb953ac14797)

![Previous and revised dock at the same pin drop](Before%20and%20after.png)

The pivot, lower support and stop now share a continuous outer curve. The end stays flat where the rocker lands. A rounded pocket in the rocker holds the replaceable pin. The horn adapter has a flat printing face. Three printed pieces let the two links turn independently. The original servo position, travel, mounting holes and internal lead remain unchanged.

## Print and fit

1. Print the [horn adapter and insert coupon](H2S%20-%2001%20Fit.3mf) first. Test the two sizes of insert in the coupon and dry-fit the single-arm horn on the right in the kit photo. Allow about 30 minutes and 2.49 g.
2. For the colors shown, print the [graphite bracket and adapter](H2S%20-%2002%20Graphite.3mf) and [red rocker](H2S%20-%2003%20Red.3mf) separately. The estimates are 76 minutes and 12.76 g for graphite and 28 minutes and 1.56 g for red. Skip the duplicate adapter if your first one fits. A [single-color plate](H2S%20-%20All%20parts.3mf) contains all three prints, about 83 minutes and 14.27 g.
3. The [individual STEP and STL files](Parts) have heat-set pilots. Use those for fabrication. The two assembly STEP files model installed inserts and show the occupied seats. Print the rocker with supports under the shallow offset around its pivot eye. Clear the underside, pin bore, running faces and slot before assembly.

The four Bambu Studio projects use an H2S, 0.4 mm nozzle, ASA in slot 1, 0.16 mm layers, five walls and 35% gyroid. The fit plate has no support. The production plates use build-plate supports. All four reopened and sliced in Studio 2.9.2.65 with return code 0 and empty plate warnings. The console flagged T65535 in the H2S filament retraction sequence. Review your printer preset, end sequence and supports in Studio before printing. Project start and finish sounds are omitted. No machine G-code file is included.

## Assembly

![Printed parts and insert locations](Three%20prints.png)

| Seat | Insert envelope | Printed pilot | Minimum sampled radial wall |
|---|---|---|---|
| Lower servo ear, load from rear | M3, Ø5 × 4 mm | Ø4.4 × 4.55 mm | 2.86 mm |
| Upper servo ear, load from rear | M3, Ø5 × 4 mm | Ø4.4 × 4.55 mm | 2.40 mm |
| Bracket pivot | M3, Ø5 × 4 mm | Ø4.4 × 4.58 mm | 2.28 mm |
| Red rocker, pin clamp | M2, Ø3.6 × 3 mm | Ø3.2 × 3.41 mm | 1.54 mm |
| Graphite adapter, follower | M2, Ø3.6 × 3 mm | Ø3.2 × 3.49 mm | 1.70 mm |

- Fit all five inserts before assembly. A Ø7 mm tool envelope cleared every loose seat in CAD. The rocker bore and slot run directly on smooth shoulders. Leave them unthreaded.
- Locate the MG90S ears on the pilots. Use two M3 × 8 screws with Ø9 × 0.8 mm washers. Fit the lower screw before installing the rocker.
- Keep the factory horn spline. The illustrated horn is a nominal fit with a Ø7 mm hub, 17 mm from center to tip and a 1.5 mm thick arm tapering from 5.7 to 4.1 mm wide. The model allows 0.2 mm per side. Verify that the real horn seats without force or rocking. Check that the factory retaining screw engages through the extra 1 mm face and clears the rocker.
- Slip the Ø3 × 18 mm pin into the Ø3.06 mm bore with about 12.05 mm exposed below the holder. Secure it with the M2 × 4 flat-point screw before mounting the rocker. Check retention by hand.
- Use the M3 pivot screw with a Ø4 × 4 mm shoulder and the M2 follower screw with a Ø3 × 5 mm shoulder. Both use 4 mm threaded ends. Confirm free sliding and pivot motion. Fasten the dock to the 2020 with two M3 × 10 screws and two M3 T-nuts. Retain the existing six cable clips in tab 37.

## Checks and limits

In tab 36, edit **Crossbow pin travel 1**. The [parked position](Parked.png) is 0 mm. A [13 mm drop](Deployed.png) seats the rocker over a nominal 15.07 mm² stop face. Onshape also regenerated at 6.5 mm. The chassis, parked dock and internal lead showed no top-level interferences in Onshape. Both STEP assemblies reopened with 24 valid solids.

**Check the 0.10 mm nominal side gap first.** The side guide sits close to the rocker to limit sideways motion. Print variation can consume the gap. Move the rocker by hand through the full arc before powering the servo. The CAD sweep excluded the intended pivot bearing and found no contact with the bracket at 260 positions after leaving the seat.

The local head model gave a conservative parked clearance of 0.59 mm across the 250 mm square and a minimum sampled pin clearance of 0.62 mm during deployment. A 105-position motion check supplemented the [53-position clearance table](Deployment.csv). The [77-position lever study](Contact.csv) predicts 1.20 mm to contact and a total 10.33 mm rearward move at the [trial 19° endpoint](Cutter%20contact.png). These are design studies. Physical fit, servo indexing, loaded return, heat creep and actual filament cutting remain untested. Do not use the trial moves as printer commands.

The GLB is a simplified placement reference from the local scene. Use the saved Onshape printer for the complete current assembly. Run Source/release.py with CadQuery, NumPy and trimesh to rebuild the STEP assemblies and print parts. Keep the parked body selections in 36A aligned with any future shape changes.
