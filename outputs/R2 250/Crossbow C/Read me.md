# Crossbow C · V16

[Live printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Edit C](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797) · [V16 checkpoint](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/f9f3b476a444562a08bd5126/e/e1fc7d536dc0dd2fdafa8b66) · [Motion study](C%20-%20pivot%20cycle.mp4) · [Four-way study](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a8c6b30160f12794047621e8)

![Parked, lowered and pressed positions](C%20installed.png)

**CAD fit prototype.** C replaces the twin guides and springs with a pin on a pivoting rocker. The MG90S drives a follower in the slot. At full deployment the arm meets a fixed ledge and the printer's Y motion actuates the stock cutter. The servo must actively retract the arm. No passive return or power-loss retraction is assumed.

## Preview in Onshape

In **36 Crossbow C**, double-click **Crossbow pin travel 1**. Try 6.5 mm midway or 13 mm at the stop. Cancel the preview or restore 0 mm for parking. The live feature moves the rocker and crank. The separate movie shows how the head approaches and releases. Changes to the installed dock leave the comparison stations unchanged.

## Fit the hardware

The installed dock contains 20 modeled bodies. The earlier C study had 15. The five additions are two large washers, two ear inserts and a pivot insert. The post screws and nuts remain M3.

1. Use the [bracket with insert pilots](C%20-%20bracket%20with%20insert%20pilots.stl) for a cold fit. The installed assembly STEP shows finished insert seats. Verify the trial Ø4.4 mm pilots against the actual M3 × 5 × 4 inserts before making the bracket. Install two inserts at the servo ears and one in the pivot boss.
2. Locate the MG90S on the two small pilots. Retain the ears with two M3 × 6 button screws and Ø9 × 0.8 mm large washers. Check the ear spacing, lead exit and horn spline against the actual motor.
3. The bracket takes an [M3 shoulder pivot](https://www.accu.co.uk/metric-socket-shoulder-screws/637087-SSH-M3-4-4-A4-R360) with a Ø4 × 4 mm shoulder and a 4 mm threaded end. The [M2 slot follower](https://www.accu.co.uk/metric-socket-shoulder-screws/637040-SSH-M2-5-3-A4) has a Ø3 × 5 mm shoulder and 4 mm threaded end. These links document dimensional references. Check available hardware and the actual threads.
4. The [rocker](C%20-%20slotted%20rocker%20-%20fit%20gauge.step) carries a Ø3 × 18 mm pin. Verify retention, pivot freedom, the stop face and follower travel by hand. The [link](C%20-%20drive%20link%20-%20fit%20gauge.step) needs the correct servo spline and a tapped follower boss. The link and rocker STLs are dimensional gauges. Their smooth bore references do not define a finished spline, thread or reliable pin fit.
5. Mount the dock inside the front-left upright using two M3 × 10 screws and M3 T-nuts. Route the cable in the six existing clips. The revised model has approximately 909 mm of lead to the rear tail. Allow for the actual connector, service slack and final run to the controller. The [cable route](37%20Internal%20servo%20lead%20and%202020%20clips.step) remains wholly inside.

## Measured in the model

- [53 heights](Deployment.csv) over 13 mm of pin drop yielded a smallest sampled pin-to-lever clearance of 0.66 mm before contact. The parked assembly's conservative clearance to the moving rigid head was about 0.81 mm across nominal XY travel.
- At full drop the stop and rocker share approximately 16.85 mm² of nominal face area. The side pad has 0.05 mm modeled clearance. Check the real joint for binding, wear, play and deflection. A nominal contact face does not prove how load is shared.
- The rocker sweeps 35.13° and the drive link sweeps 83.47°. The [77 contact samples](Contact.csv) assume the original cutter lever turns 19°. The nominal nozzle entry is just 0.50 mm from the left and 0.15 mm from the front of the modeled bed. The head travels 1.27 mm rearward to contact and 10.62 mm in total for this illustration.
- Onshape reported no top-level interference between the parked dock, internal lead and chassis. The fit check excludes actual servo calibration, material strength and thermal shifts. Check the reachable entry, stop seating, cut completion and retraction on a cold assembly before powered travel. The pin must clear the lever before the head leaves the station. No firmware, macro or electrical changes are included.

The [parked assembly](36%20Crossbow%20-%20MG90S%20retractable%20dock.step) retains its original source filename for Onshape updates. Its contents are the C mechanism. The [lowered STEP](C%20-%20lowered%20reference.step) is for inspection. [Trident with C](Trident%20with%20C.glb) is a simplified review model with a level bed. The Onshape version is authoritative for the full machine. Run **Source/build.py** with CadQuery, NumPy and trimesh to regenerate the STEP and STL geometry.
