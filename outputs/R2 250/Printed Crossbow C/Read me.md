# Printed Crossbow C · V17

[Live dock in tab 36](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797) · [Saved V17 printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/0625bacc7f3c6e455b3d7444/e/e1fc7d536dc0dd2fdafa8b66) · [Motion preview](C%20-%20pivot%20cycle.mp4) · [Previous V16](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/f9f3b476a444562a08bd5126/e/e1fc7d536dc0dd2fdafa8b66)

![Bracket, horn adapter and pin clamp](Printed%20parts.png)

**Print the fit plate first.** Use the short single-arm horn on the right of the supplied MG90S photo. The horn keeps the factory spline. The printed red adapter fits over its arm and puts the follower on a 17.5 mm radius. No drilling of the horn or custom metal link is planned.

## First fit

1. [H2S 01 · Adapter and insert coupon](H2S%20-%2001%20Horn%20and%20insert%20fit%20check.3mf) uses a 0.4 mm nozzle, ASA in slot 1, 0.16 mm layers and no supports. The Bambu Studio estimate is 2.56 g and 31 minutes including preparation.
2. Test both insert types in the coupon first. Use the larger hole for M3 and the smaller one for M2. Check that the inserts seat flush, stay square and resist rotation. The coupon is separate from the three installed prints.
3. Dry-fit the single arm before fitting the follower insert. The photograph gives the shape, not the dimensions. The reference assumes a Ø7 mm hub, a 17 mm center-to-tip length, a 1.5 mm thick arm tapering from 5.7 to 4.1 mm wide and 0.2 mm nominal side clearance. The pocket is open on the servo side. Reject a rocking or forced fit. The original center screw must reach the servo output through the additional 1 mm of plastic and clear the moving rocker. Confirm thread, head diameter and engagement on the actual MG90S. The retaining screw in CAD is a reference.
4. [H2S 02 · Bracket, rocker and adapter](H2S%20-%2002%20Bracket%20rocker%20and%20adapter.3mf) uses 0.20 mm layers, 5 walls, 35% gyroid and build-plate supports. Estimated total is 14.21 g and 1 h 14 min. The adapter repeats on this plate. Skip it if the first one fits. The individual [STL and STEP parts](Parts) include the smaller pilot holes for printing. The installed STEP instead shows occupied seats.
5. Both editable projects reopened and sliced in Bambu Studio 2.9.2.65 with return code 0 and empty plate warning fields. Its console flagged the T65535 tool command on both slices. Check your H2S profile, filament selection, supports and end sequence in Studio before printing. No machine G-code is supplied.

## Insert map

| Printed part | Brass insert | Pilot in print | Remaining radial material in sampled sections |
|---|---|---|---|
| Lower servo mount, feed from back | M3, Ø5 × 4 mm | Ø4.4 × 4.55 mm | 1.77 mm |
| Upper servo mount, feed from back | M3, Ø5 × 4 mm | Ø4.4 × 4.55 mm | 1.90 mm |
| Rocker pivot boss on bracket | M3, Ø5 × 4 mm | Ø4.4 × 4.58 mm | 2.15 mm |
| Blue rocker, pin clamp | M2, Ø3.6 × 3 mm | Ø3.2 × 3.41 mm | 1.52 mm |
| Red adapter, follower end | M2, Ø3.6 × 3 mm | Ø3.2 × 3.49 mm | 1.87 mm |

The pilots are design values for the modeled insert envelopes. Check the knurl and length of your inserts. A 7 mm diameter cylindrical tool envelope cleared each seat on the loose components. Install all five inserts before assembly. The rocker pivot hole and guide slot are smooth bearing surfaces and receive no inserts.

## Install in this order

- Locate the servo ears on the two pilots. Use the wide Ø9 × 0.8 mm washers and **M3 × 8** screws. The rear-loaded inserts require the longer ear screws. Fit the lower ear screw before the rocker blocks it.
- Seat the actual single-arm horn in the adapter and fit the horn retaining screw into the servo. Check that the adapter and horn turn together without rubbing. The M2 follower insert goes into the round boss from the slot side.
- Seat the Ø3 × 18 mm dowel with 12.05 mm exposed below the rocker. Its Ø3.06 mm bore is for a slip fit. Lock the pin with an **M2 × 4 flat-point set screw** into the side insert. Fit it before mounting the rocker, as tool access is limited in the parked position. Verify retention and check for cracking. The minimum nominal wall at the thin side of the pin bore is 1.14 mm.
- Use the existing M3 shoulder pivot with a Ø4 × 4 mm shoulder, and M2 follower with a Ø3 × 5 mm shoulder. Both have 4 mm threaded ends. The M2 follower must turn in the slot without clamping the arm. Check the pivot and stop by hand. Two M3 × 10 screws and M3 frame T-nuts secure the dock. The cable and clips retain their existing route.

## Motion and limits

Double-click **Crossbow pin travel 1** in tab 36. A drop of 0 mm parks the mechanism. A drop of 13 mm seats the rocker. Onshape also regenerated at 6.5 mm. The stationary dock, chassis and lead passed a top-level interference check. The supplied GLB is a simplified layout.

The servo moved 0.85 mm within its bracket. The pin center moved 0.41 mm sideways and 0.50 mm toward the front to thicken the holder. The [deployment screen](Deployment.csv) found about 0.62 mm minimum nominal pin clearance. The parked rigid-head screen found about 0.59 mm clearance to the bridge. These are tight clearances for printed parts. The [contact study](Contact.csv) models about 1.20 mm take-up and 10.33 mm total rearward travel at a trial 19° lever turn. Actual cut, servo indexing, free return, heat creep and deflection are untested. The servo actively retracts the rocker. Verify the entire motion with the real parts before powered operation. Do not reuse earlier travel values as machine commands.

The printed bracket, rocker and adapter in the Parts folder are the fabrication references. Source/release.py rebuilds the geometry with CadQuery, NumPy and trimesh. The printed adapter pocket, pin position and motion control must stay matched if the reference dimensions change.
