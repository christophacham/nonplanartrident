# Retractable Crossbow dock · Trident R2 250

[Live printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Part Studio 36](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f902ff0d6f43eb953ac14797) · [Motion feature 36A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/b4707cf78b7c7b22bde850ab) · [Saved V13](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/ae5dcb6806ae69d41c41464d/e/e1fc7d536dc0dd2fdafa8b66) · [V12 before installation](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/f9a7835c06d2e13505daf728/e/e1fc7d536dc0dd2fdafa8b66)

![Dock installed, parked and deployed](Servo%20cutter%20dock.png)

**This is a CAD fit prototype.** The dock locates the pin. The Y drive supplies the cutting movement. There is no actuator on the moving head and no change to the 30A duct, 30B assembly or original cutter. The V13 printer is saved with the head in its usual position and the pin up.

## Try it in Onshape

1. Open **36 Crossbow - MG90S retractable dock** and double-click **Crossbow pin travel 1** in the feature tree.
2. Enter **13 mm** to lower the pin. The horn rotates about 45.7° across the full stroke. The two springs shorten with the slide. Intermediate values work too.
3. Cancel the preview to keep the parked position. To see a deployed dock in **00 Trident R2 250**, accept the change and open that assembly. Restore **0 mm** in 36 when finished. Edits in Main propagate to the printer.
4. [Watch the complete approach and release](Servo%20dock%20cycle.mp4). The Onshape feature moves only the actuator. The video also moves the toolhead and shows the original lever behind the guide. Yellow highlights the steel pin in the detail view.

## Fitting the prototype

| Component | Reference fit and check |
|---|---|
| [Bracket](Upright%20mount.step) | Inside face of the front-left 2020 upright, above the idler. Two M5 × 10 button-head screw references on 61.5 mm vertical centers. Verify T-nut engagement and access. The cable tie openings are near the servo end. |
| MG90S | The case follows the [TowerPro MG90S reference](https://towerpro.com.tw/product/mg90s-3/). Check the purchased servo against the modeled 22.8 × 12.2 mm body section, 27.8 mm ear spacing, boss height, output axis, lead exit and actual travel. The spline is a smooth reference. |
| [Follower](Follower%20arm.step) | 16.75 mm from spline axis to roller axis. A 4 mm roller bears on the slide. Use a horn that matches the actual spline and verify retention and screw clearances. |
| [Crosshead](Crosshead.step) | Two Ø3 × 40 mm guide rods with 3 × 5 × 8 mm bushings. The Ø3 × 25 mm contact pin seats 7 mm into the underside. The thin rear wall and pin retention need a physical check. Treat the metal slide geometry as a fit model. |
| Spring pair | The seat spacing ranges from 18.8 mm parked to 5.8 mm down. Select and verify free length, preload, solid height and force. The model uses illustrative springs. The springs follow the horn up. A stalled gearbox can hold the pin down, so power loss does not guarantee retraction. |

Bench-assemble the guide before attaching it to the upright. Check that the slide moves freely on both rods with the horn disengaged. Confirm the pin stays square and the roller remains on the slide across the stroke. Check rod retention, the actual spring stack, the front panel and the lead path. Keep the bed independently supported for a cold hand check. Keep the pin up until the head is aligned and stationary.

## Approach and clearance

The study uses a nominal bed datum of (−320, 30.8) mm in the CAD frame. The deployed pin axis is (−346.85, 27.95) mm. The nozzle at entry lies **0.50 mm from the left edge and 0.15 mm from the front edge** of that nominal square. This is the first fit check. If the actual head cannot reach that point, relocate the dock. The drawing coordinates are not firmware limits.

Approach from the rear with the pin raised. Lower it vertically into the opening behind the lever. Moving the head rearward takes up about 1.27 mm before contact. The following 9.35 mm of Y motion illustrates a 19° forward rotation. Reverse the Y motion until the lever is free. Raise the pin fully before leaving. Actual cutoff, force and return must be measured. No printer commands, wiring or power changes are included.

| Check | Result in the model |
|---|---|
| Parked dock against chassis | Onshape reported no top-level interference between 10 and 36. |
| Parked CPAP head travel | Conservative triangle-box separation of about 1.01 mm or more over the nominal 250 × 250 mm XY square. The closest pair was the slide and CPAP bridge. |
| Lowering at the entry position | Minimum pin gap to lever 0.88 mm, to fixed head parts 0.98 mm. Slide to bridge 0.91 mm. |
| Motion study | [119 approach, deployment and contact samples](Cutter%20motion%20samples.csv), including 77 lever positions at 0.25° increments. Pin-to-lever contact during pressing is intentional. |

The calculations use nominal geometry. A 0.88 mm gap can be consumed by tolerances and positioning error. The fit checks exclude flexible cables, force, thermal growth, a printed object and combined bed motion. The bed is level in the illustration. The imported cutter has slight internal overlap at its blade-holder screw and its linkage is idealized. The animation cannot establish a successful cut. Confirm the actual spring return and clearance before any machine test. A retracted-position sensor would be useful before automating it.

## Files

[Parked assembly](36%20Crossbow%20-%20MG90S%20retractable%20dock.step) · [Deployed comparison](Deployed%20reference%20-%2013%20mm.step) · [Contact detail](Servo%20contact.png) · [FeatureScript](Source/36A%20Cutter%20travel.fs)

Both STEP assemblies use the original printer coordinates. Each has 19 bodies. Only the parked import is installed in Main. Use the original location and part sizes with the supplied FeatureScript, which identifies the moving sets by their bounding-box centers. If the geometry changes, update those selectors. The spring animation is a visual axial scale. The separately exported springs use helical sweeps. The engineering source is in [mechanism.py](Source/mechanism.py) and [make.py](Source/make.py). Running make.py with CadQuery, NumPy and trimesh rebuilds the STEP references in this folder.
