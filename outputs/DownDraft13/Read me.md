# DownDraft 13 for the nonplanar Trident 250

[Full printer V33](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/87b53ac82bcb641ebf694566/e/808ec09c92474f1ed2ef4701) · [DownDraft V13](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/4d8223fe174abad50253344f/e/a7ff85bbf95e998897680908) · [Previous printer V32](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/7c1846aff8854862962089aa/e/808ec09c92474f1ed2ef4701)

[Editable printer branch](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/f4ae0d7400ca1f99f2516967/e/808ec09c92474f1ed2ef4701) · [Editable toolhead branch](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/w/96acd0989fba0a37b1967d07/e/a7ff85bbf95e998897680908)

## What to print

**Print one left and one right housing.** Each is a single piece. The guides differ between sides, so use both supplied parts. Keep the existing orange cone-trimmed cover, blowers, hardware, silicone sock and shuttle. This pair replaces the V11 left and V12 right housings in the previous nonplanar kit. The right side is on your right when facing the orange front.

Open the [H2S project](Print/DownDraft%2013%20-%20H2S.3mf) as a project in Bambu Studio. The [left STL](Print/DD13%20-%20Left%204010.stl) and [right STL](Print/DD13%20-%20Right%204010.stl) are alternatives in the same print orientation. The new housings retain the curved DownDraft silhouette and fan seats. Both have shorter lips and two curved internal guides dividing each outlet into three passages. In Onshape the outlets are imported meshes. Their source studios are next to the assembly. The previous V12 and the Trident's other workspaces remain available.

![Design and cone](Design.png)

## Clearance

The silicone sock reaches its modeled tangent at **20.15°** from horizontal around the nozzle rim. The housing geometry preserves that all-direction cone. The bare hotend reaches 26.63°, the orange cover 27.31°, and the new housings 28.02° left and 28.08° right. These are geometric contact angles for the modeled parts. A physical assembly needs clearance for real nozzle length, sock seating, print curl, tool motion and variation in fit.

| Dimension | Left | Right |
|---|---:|---:|
| Lowest duct point above nozzle tip | 13.04 mm | 12.81 mm |
| Height gained over the previous pair | 0.63 mm | 0.40 mm |
| Minimum vertical gap above the 20.15° cone | 4.70 mm | 4.41 mm |
| Minimum vertical gap above the 26.63° cone | 0.93 mm | 0.90 mm |

The [directional sweep](Clearance.csv) compares the cover, sock and two ducts at one-degree intervals. In eleven directions near the right side, the combined four-part contact angle decreases by up to 0.45° at local angles above 29°. The worst-case all-direction angle remains unchanged. The sweep uses a 0.75 mm rim radius. It does not certify printer travel. Both construction cones remain in the toolhead tree, hidden by default. Existing contact at the cover joint gives tiny mesh overlaps, approximately 0.042 and 0.057 mm³, essentially unchanged from the previous pair.

## Airflow comparison

![Old and new flow](Airflow.png)

The criterion was more useful airflow over fresh filament around the nozzle while preserving clearance. The two peaks of surface pressure are still off axis. The faster flow in the ring comes from the air spreading across the surface and around the sock. On the finer flat run the ring mean increased by 26%, the front sector by 32% and the weakest of eight sectors by 27%. Total modeled blower flow decreased about 2%. The rear-left is still stronger than the front. Absolute speed depends on mesh and fan operating point.

[Full numerical results](Comparison.csv) include the comparison at 30 Pa. Sector speeds use m/s. Each case samples 0.55 mm vertically above the surface, 2–4 mm from the nozzle axis, in eight equal 45° sectors. The modeled vertical gap is 0.20 mm at the center. The left and right tilted cases use 12° about the Y axis. The surface levels off at ±6 mm height toward the domain edges.

Local OpenFOAM v1912 simulations use steady incompressible k–ω SST, upwind transport and equal total pressure at the two blower mouths. The auxiliary fans and heatsink fan were excluded. The 152,000 and 383,000 cell flat meshes predict 4.15 and 5.04 m/s respectively for V13. Both show improvement. The ring mean changed by less than 1% over the last 30 iterations in all five V13 runs. The largest final boundary imbalance was below 0.02%. The detailed fan curves, moving head, extruded bead and heat transfer were not modeled. These results are estimates of local speed, not measured cooling rates.

## First print checks

- Both meshes are closed, single solids. The H2S 0.4 mm nozzle, 0.20 mm ASA trial used four walls, 30% gyroid and snug supports from the build plate. The test slice estimated 29.12 g and 1 h 59 min for both. Bambu Studio reported a successful slice without a plate warning. Its command-line log flagged the existing H2S profile's AMS end command T65535 and a headless graphics error. The original machine profile is preserved. The project contains no pre-sliced G-code.
- Reslice for the actual printer and material. Review the fan-pocket bridges, which include extrusion lines up to about 40 mm. Clear all supports and strings from the pockets and inspect all three passages per side. Check fan seating, screw seating, and the sock before moving the head.
- Check clearances with the actual fitted sock and a cold, stationary nozzle first. Test equivalent front and rear overhangs with the side fans off before comparing overhangs on tilted layers. The right-edge-up case still has the lowest front speed of the 60 Pa tests.
