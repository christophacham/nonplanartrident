# R2 250 · Cable interfaces

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [62 Routed harness](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/377a17e08cb700dc8c6e80c0) · [63 Cable routes and clips](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/de70e9f1741bd65628665f29) · [64 Harness points](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fff44dc2d3a7f2165ae6c9b6) · [Interactive inspection](Interfaces.html)

**Orange parts are unverified hardware envelopes.** They give the cables a visible destination. They do not establish hardware availability, terminal selection, support, clearance in motion, protection or electrical suitability. Keep the printer unplugged for fitting. Have a qualified person verify the 230 V installation and protective bonds before use.

## Inspect the change

In Main, choose **01 - Wiring on** and inspect the gap between the large power supply and the Octopus. The sequence from the rear of the printer toward the display is J1, J2, J3. In the [viewer](Interfaces.html), select **Octopus**, then choose **J1** and **Isolate** to trace its nine cables. Choose **Show all** to restore the model. The viewer simplifies connector shapes. The live Onshape studio contains the modeled geometry.

| Marker | Meaning | What still needs confirming |
|---|---|---|
| J1 | 24 V distribution | Actual distribution parts, termination and physical retention |
| J2 | Two side blowers and Eco Turbo | Driver hardware, control interface and mounting space |
| J3 | Cutter servo | Actual power, signal and return interface |
| J4 | Manual bay fan control | Actual PCB outline and connectors. Its holes use the existing 41 × 34 mm pattern. J4a–c identify provisional terminal groups. |
| J5L, J5N, J5P | Three separate power distribution envelopes | Protected hardware, segregation and location |
| J6, J7 | Proposed frame and relay bonding locations | Metal contact and actual bond hardware |
| J8 | 5 V distribution by the RS25 | Real terminals, load capacity and space for the branches |

These eight groups include 13 amber blocks. Separate gray connector shells and sleeves indicate where jackets enter existing sockets. The amber locations reserve space only. No new tie points or mechanical carriers were added. The two rear returns and Pi USB transition remain the priorities for support checks. Leave the moving bed loop and toolhead sweep free to flex.

## Edit in Onshape

62 has seven circuit features. Double-click one, choose **Waypoint adjustments**, add a change and enter a wire ID and interior point index from 64. X, Y and Z offsets use printer axes. A zero radius override retains the scheduled value. **Centerlines only** switches that feature to guide curves. Restore the solid view after checking. The original terminal points are held fixed during interior edits. If equipment moves, update its terminal coordinates and recheck clearances. **R2 missing hardware** controls mockup highlighting.

63 calls [Onshape Routing Curve](https://cad.onshape.com/help/Content/PartStudio/routing_curve.htm) and the [Cable/Wire Routing utilities](https://cad.onshape.com/documents/3599036701247d65f0106997/v/9ec1ee8cde61123f8ffa66b4/e/90442c40b60ae694e2729d1f) from release 1.224.2. The Onshape [wiring workflow](https://www.onshape.com/en/resource-center/tech-tips/tech-tip-how-to-use-custom-features-for-wiring-in-onshape) describes full connector and pin assignment. These routes use explicit geometric handoffs. They are static at the parked pose and have no automatic pin assignments. The original 61 studio supplies the tie hardware only. Leave its source tab in place. The 60 and 61 assembly instances are suppressed.

The [endpoint register](Endpoint%20register.csv) describes all 80 runs. Short IDs on either end denote continuity across segments. The [mockup register](Mockup%20register.csv) lists envelope bounds and branch IDs. The [waypoint table](64%20Harness%20points.csv) is the uploaded source. The J6 frame envelope and the final two toolhead shell offsets are refined inside 63. Lengths are modeled paths before termination and motion allowances.
