> Superseded for the original toolhead. This historical prototype used a replacement plate. Use [V23](../Stock%20head%20Crossbow/Read%20me.md) to keep the existing head.

# Passive Crossbow · V22 bench prototype

[Open tab 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888) · [Saved bench](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/6151c243ab3837df857e53f6/e/1f16b22564d83a9543df7888) · [Movement control in 39A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c1819b0e8b0085ec87b5b802) · [Servo dock in 36](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797)

![Drive rib, roller, slide and spring](Corner.png)

The main printer still has the servo. The new mechanism sits on a separate length of 2020 in the same document. The full bench includes 31 solids, including the original lever, pivot, a small seating block and a section of the existing CPAP duct. The saved view hides that duct section to expose the pin. Gold identifies the replacement upper plate with its integral drive rib. The drive rib can print in graphite.

## Try it

Double-click **Passive cutter cycle 1** in 39. Clear **Hide duct section** to see the lip against the lever. The motion input accepts any value from 0 to 100. Tab 39A holds the code. [Scrub the motion offline](Explore%20the%20motion.html) or [watch the cut](Passive%20Crossbow.mp4).

| Cycle | Action |
|---|---|
| 0 | Head outside the dock, pin up |
| 25 | Head has moved left. The last 13 mm lower the pin by 13 mm |
| 50 | Hold X and move rearward. The lever has turned 19° in this trial |
| 75 | Head has come forward and unloaded the lever |
| 100 | Head has moved right, spring has raised the slide |

**Allow 19 × 31 mm at the front-left for the dock.** Enter from the right only. Rear entry can hit the slide, even when the pin is up. Keep normal travel, homing and recovery paths outside that corner. A slicer restriction alone cannot do this. The slide stays down as long as the head holds it there, including after power loss. Unload the lever before moving sideways. The movement study uses local offsets, not printer coordinates.

## Print a fit coupon first

The [fit strip](H2S%20-%2001%20Fit%20coupon.3mf) tests the 4.30 mm guide slot, M3 and M2 inserts and Ø3.08 mm pin bore in that order from the long slot. Verify a free running shoulder, flush inserts that resist rotation, and a pin that fits without splitting the plastic. The coupon is 5.5 mm thick, like the guide web.

The [graphite plate](H2S%20-%2002%20Guide%20and%20upper%20plate.3mf) has the stationary guide and replacement upper cutter plate. The [red plate](H2S%20-%2003%20Slider.3mf) has the slider. For one color, use the [combined project](H2S%20-%20All%20three%20parts.3mf) instead. The pin, screws, roller and spring are purchased hardware. Use [Parts](Parts) for individual pilot-hole STEP and STL exports. The bench STEP shows seated inserts, reference components and a schematic spring. Its orientation is chosen for viewing.

Bambu Studio 2.9.2.65 reopened and sliced all four H2S 0.4 mm projects. The combined print estimate is 25.70 g and 2 h 15 min. The coupon estimate is 3.39 g and 31 min. All use ASA in slot 1, 0.16 mm layers, five walls and 35% gyroid. The coupon uses no supports. Inspect supports carefully in the narrow guide and around the underside of the upper plate. All slices returned code 0 with empty plate warnings. The console flagged T65535 in the H2S end sequence. The projects omit startup and finish sounds. Check your local printer profile, filament and end sequence before printing. No executable G-code file is supplied.

## Hardware and assembly

| Count | Item | Location |
|---|---|---|
| 2 each | M3 × 10 button screws and M3 T-nuts for the 6 mm slot | Frame |
| 5 | M3 heat-set inserts, Ø5 × 4 mm | One in bracket and four in slider |
| 1 | M2 heat-set insert, Ø3.6 × 3 mm | Recessed pin clamp |
| 4 | M3 shoulder screws, Ø4 × 6 mm shoulder, 4 mm threaded end, Ø6 mm head | Two slot guides and two spring posts |
| 1 | 623 bearing, 3 × 10 × 4 mm | Contact roller |
| 2 | 3.1 × 4.5 × 0.5 mm shims | Either side of bearing, touching only the inner race |
| 1 | M3 × 8 button screw | Roller |
| 1 each | Ø3 × 18 mm smooth pin and M2 × 8 flat-point set screw | Slider nose |
| 1 | Extension spring with eyes that fit Ø4 mm shoulders and stay captive under the heads | Verify force and working lengths before purchase |

1. Clean the running faces, slot walls and hidden recesses. Press the five M3 inserts into the Ø4.4 × 4.53 mm pilots. The slider takes two on the slot side and two on the roller side. The bracket takes one at the top spring post. Fit the M2 insert into its Ø3.2 × 3.43 mm pilot before fitting the pin. A slim tool needs to reach 8.2 mm into a Ø4.7 mm recess. The modeled tool check cleared a Ø4.6 mm cylindrical shaft.
2. Seat the pin with its lower end about 12.45 mm below the flat nose. Lock with the flat-point screw and check retention. Install the bearing with a shim on each side and check free rotation. The outer race rolls on entry and slides axially along the rib during the rearward stroke.
3. Slip the slider under the side keeper and fit the two shoulder screws from the front of the guide. Their shoulders seat against the inserts. Verify full motion with no clamping or catching. The nominal side gap is 0.17 mm. The stop allows 0.25 mm of additional vertical travel below the nominal working position. Keep enough free play to avoid driving the head against the stop.
4. Hook the spring over the two remaining shoulder screws during installation. The nominal center distances are 18.38 mm parked and 36.77 mm extended. The coil and eyes in CAD illustrate the space and motion. They do not specify a rated spring. Verify preload, maximum extension, hook retention, force and a clean return at operating temperature. A binding slider or weak return can leave the pin deployed.
5. Dry-fit the mechanism on a spare extrusion first. The two M3 post screws share the existing bracket spacing. The drive rib belongs to the new upper cutter plate. Its fit, screw access and engagement must be confirmed with the physical toolhead. Treat the two dock designs as alternatives.

## Checks and limits

The [entry sweep](engage.csv) covers 85 positions. Minimum nominal pin clearance was 0.72 mm and minimum slide clearance was 0.76 mm. The [press sweep](press.csv) covers 79 positions. Contact begins around 1.20 mm and the trial stroke ends at 10.33 mm of total rearward travel. The near-zero pin gaps in that phase represent intentional contact. The 261-position slide check found the intended upper shoulder stop at full retraction. The parked rigid-head sweep outside the reserved corner gave a conservative clearance of about 0.63 mm to the bridge. The [corner samples](edge.csv) include the rejected paths. True in the last column marks an overlap with the new drive rib.

The motion model prescribes the spring position. It cannot establish spring force, print tolerances, heat distortion, roller drag, pin retention, lever return or actual cut quality. Test these by hand before powered use. The old pivot seat has a local screw relief in the display section only. The servo dock, original cutter files, CPAP duct and cable remain unchanged.

Run Source/rebuild.py with CadQuery, NumPy and trimesh to regenerate the bench and four part exports in Source/Rebuilt. The FeatureScript uses the original bench body centers. Update the motion groups if geometry or placement changes.
