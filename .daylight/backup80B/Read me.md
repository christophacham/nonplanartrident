# 80B Internal Daylight · Trident R2 250

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [80B Internal Daylight](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/b63e3b04c0aa5e1e7d7c3f94) · [80C routing feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ab6a96bec2fdf5d4830287a2)

Search Main for 80B Internal Daylight. The original 80 Daylight installed instance is suppressed. The 36 solids form one rigid instance fixed via the left board. In 80B edit DL80B 3 Channels for interior waypoint adjustments. For endpoint changes edit bends80 in 80C. The CSV files correspond by wire ID and point index. The original 65 harness is unchanged.

## Mechanical fit

Use 80 Wired assembly.step as the complete local reference. 80 Daylight installed.step contains the hardware only. Geometry is in installed millimetres. Files are prototype geometry, not sliced plates. Print one each of L1, L2, R1, R2, F1 and F2. Reorient for printing. Use three 184 mm baffles, each centred on the PCB back with a nominal 0.2 mm insulating adhesive layer. The recess leaves component and terminal access. The feed follows the existing motor loom inside the right rear upright at X −20 and Y 393.65 / 396.35. Retain it at the existing internal cable anchors. Pass both jumpers inboard of the front corner posts. Keep the left link above the cutter. Add strain relief and verify the cable stays in the modeled corridor. No exterior channel is used. Physical ties and strain relief are not modeled.

Use six M3 × 8 rail screws with suitable 2020 slot nuts and six M3 × 6 board screws with nominal 4 mm long brass inserts. Check purchased insert pilot requirements against the modeled 4.6 mm pilot. The models show screw and insert envelopes. Slot nuts, adhesive, end relief and the controller plug housing are not included. Check engagement and clearance with actual hardware. The brackets slide independently in the rail slots and give fixed angles. L and R aim 35° below horizontal and F aims 42° below horizontal. The left board is rotated end for end to maintain pair order. The left bar moves 24 mm inward and 53 mm down to Z −107. The L1 and L2 feet sit on top of the fixed left Y extrusion at Z −150. The front bar moves 10 mm inward to Y 0. The right board stays in place.

Board shape and hole pattern follow [VoronDesign Daylight](https://github.com/VoronDesign/Voron-Hardware/tree/master/Daylight/Daylight_on_a_stick). Board 270 × 11 × 1.6 mm, M3 holes Ø3.2 at 36.000 and 233.82353 mm from the datum end on the width centreline. The gap is 197.82353 mm. Each mounting pad has eight 0.5 mm vias. Each connector pair uses 1 mm holes at 2.54 mm pitch. There are 18 LED and six resistor envelopes. Component shapes are simplified. Confirm these against the [Blurolls 270 mm board](https://www.aliexpress.com/item/1005005381162247.html), especially fitted plugs, polarity and hole pitch. Do not force fasteners or assume the seller uses the same revision.

## One shared lighting output

Six routed conductors model three parallel loads linked via the board pass-through pads. P and N are logical supply and switched return labels only. The model assumes direct rear solder exits. If angled headers are fitted, fit the actual mating connector and revise the endpoints. The nominal outside diameter is 1.2 mm. This is a routing envelope, not a wire gauge recommendation.

| Route | Path | Positive / return centreline (mm) |
|---|---|---|
| DL1 | FAN3 to right rear, via the rear-right deck opening and inside upright | 943.1 / 941.3 |
| DL2 | Right forward to front right | 143.1 / 142.5 |
| DL3 | Front left to left forward | 168.3 / 167.2 |

Lengths are geometric only. Allow for termination, strain relief, service loops and actual bend limits. Tightest modeled bend at the pads is 2.15 mm. Check wire manufacturer limits. Local screening found 3.6 mm minimum clearance between the left mounting feet and the moving beam at sampled positions. The left jumper centreline cleared the cutter reference by at least 4.2 mm. Verify the actual cutter sweep, rear motor loom, wire retention and full motion before use. No full as-built, moving braid, thermal or electrical validation has been performed.

FAN3 is a provisional geometric destination on the Octopus. FAN0–2 appear in the prior harness. No firmware or hardware settings were changed. Keep power disconnected until the exact board revision, output assignment, voltage selection, polarity, combined current, protection, connector rating and PCB pass-through limits are confirmed. Use a suitably rated external driver if needed and revise the routing. Check clearances at travel limits with all actual leads and restraints installed.
