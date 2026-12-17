# Trident 250 · V14 cartridge study

This local mockup leaves the [installed V13 dock](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/ae5dcb6806ae69d41c41464d/e/e1fc7d536dc0dd2fdafa8b66) unchanged.

[Cartridge and plug](V14%20cartridge%20and%20wiring.png) · [Cable path](V14%20cable%20path.png) · [Guide and placement](V14%20placement%20and%20slide.png) · [Motion study](V14%20motion%20study.mp4)

## What changes

A single rectangular stem resists rotation. A removable cover exposes the guide. One spring lifts the plunger as the roller rises. The cartridge uses the two original post mounting points. The motor, 13 mm drop, Ø3 mm pin axis, CPAP duct and cutter lever positions follow V13. The mechanism has 17 modeled solids, down from 19. The wiring and clips add another 13. At 13 mm deployment, moving the head rearward presses the lever forward. The animation uses an illustrative 19° lever rotation. The key risk is binding or wear under side load. Test the guide with the actual lever, servo, spring and filament before considering this a replacement.

## Wiring

The highlighted cable is a Ø3.2 mm routing envelope for a three-conductor lead. The cradle holds the lead off the mechanism. An inline disconnect sits under the upper-left rail. Two removable slot covers hide the long run. A corner clip leads to a proposed grommet in the rear plate, then four external clips guide the cable downward. The modeled cable reaches a free tail outside the electronics bay. The nominal centerlines are 62 mm from case to connector and 873 mm from connector to tail. Connector bodies, service slack and the final controller run are extra. These are layout dimensions, not cut lengths.

The Ø8 mm opening is a concept for a split grommet or cable fed before termination. The assembled plug is larger than the opening. Measure the supplied lead, connector, bend radius, panel and seals first. The guide retention, clip adhesion and wire strain relief have not been physically verified.

## Geometry checks

The [STEP](V14%20cartridge%20and%20cable.step) contains only the proposed parked module and wiring in printer coordinates. The [GLB](Trident%20with%20V14%20wiring.glb) shows that module on the printer with a simplified level bed, rear sheet and hose. The live printer and panel were not modified. The STEP reopened as 30 valid solids. Solid overlap checks on the cartridge at 0, 6.5 and 13 mm drop showed no positive overlap above 0.0001 mm³. Estimated minimum parked separation from the rigid head across the nominal XY square was about 1 mm. The [74 motion samples](V14%20motion%20samples.csv) show approximately 0.88 mm from the pin to the lever during entry, before intentional contact.

The rear bend was screened against sampled centerlines from 121 previous hose and umbilical poses, with nominal radii of 9.5 and 3 mm. The nearest sampled cable-to-hose and cable-to-umbilical gaps were about 4.0 and 3.5 mm. This excludes keeper motion, tolerance, vibration, cable slack and unmodeled parts. Real front-left reach, spring force, return, cut completion and wiring are outstanding. No firmware or machine commands are supplied.

The Source folder contains the CadQuery geometry. Run package.py there with CadQuery, NumPy and trimesh to rebuild the parked STEP. The model uses the V13 servo reference. The purchased servo and spline dimensions still need measuring.
