# 80D Daylight camera clearance · Trident R2 250

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [80D Daylight camera clearance](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a7605c7ea38672e9d99d0dd4) · [80E routing feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/dfe0d5ccf9ef9dea8ce8550f)

Main uses 80D as one rigid lighting unit. The earlier 80 and 80B instances are suppressed. The native electrical data is in 80E. Use DL80D 3 Channels in 80D to adjust interior points. Wires DL1, DL2 and DL3 each have a positive and a return. The CSV files contain the same coordinates by ID. The STEP with wires has 34 valid solids after round-trip import. The hardware-only STEP contains 28 solids.

## Fit

Keep three 270 mm boards. Print one each of the left hood, the F1, F2, R1 and R2 shoes, the 158 mm front recess and the 184 mm right recess. The shorter lengths refer only to baffles. Reorient the prototype meshes before slicing. The one-piece left hood is 288 mm long. Its rear and front mounting centres are at Y 261 and 63.1765 mm respectively on X −390. It bolts to the top of the left 2020 extrusion. Allow at least 26.3 mm of headroom above the bare frame before adding a lid, plus any assembly tolerance. The hood moves the LED out of the rear camera view and covers the final section of the internal lead. Feed the lead inside the front opening before fitting the board. Account for cable and solder clearance. Mount the shorter baffles with nominal 0.2 mm insulating tape.

Board reference centres in mm and aim below horizontal

| Location | X | Y | Z | Aim |
|---|---:|---:|---:|---|
| Left | −369 | 162 | −5 | 48° inward |
| Front | −179 | 0 | −53 | 42° inward |
| Right | 0 | 165 | −65 | 35° inward |

## Optical checks

Compare Before - 80B.jpg and Camera check.jpg. The coral overlay marks visible kit geometry at the central head pose using the local CAD scene. Camera C fell from 24.38% to 0.011% of frame pixels. A small portion of the feed wire remains in the background. Direct camera-to-target segments were tested against all 34 new solids with 63,001 XY samples at Z −205.7 plus 47,628 bed targets over three level planes at Z −205.65, −285 and −400. No new light, fastener or wire intersected those segments for C, E, F or G. This tests added obstruction only. It does not imply that the frame, print or head leaves every target visible. Local camera and chassis meshes were used, not live video or the full tilted Y120 assembly.

Nominal lenses C 3.85, E 3.75, F 3.50 and G 4.35 mm with a 5.6 mm wide 16:9 pinhole model. No emitter centres in direct view at nominal zoom. The 2.8 mm wide setting exposes some emitters to E and G. Check reflections and actual image framing. Closest sampled CPAP surface distance to the hood was about 7 mm. This was a vertex sample, not a guaranteed clearance.

The feed follows the existing motor loom inside the right rear upright at X −20 and Y 393.65 / 396.35. Retain it at the existing internal cable anchors. Pass both jumpers inboard of the front corner posts. Keep the left link above the cutter. Add strain relief and verify the cable stays in the modeled corridor. No exterior channel is used. Physical ties and strain relief are not modeled.

Use six M3 × 8 rail screws with suitable 2020 slot nuts and six M3 × 6 board screws with nominal 4 mm long brass inserts. Check purchased insert pilot requirements against the modeled 4.6 mm pilot. The models show screw and insert envelopes. Slot nuts, adhesive, end relief and the controller plug housing are not included. Check engagement and clearance with actual hardware. Board shape and hole pattern follow [VoronDesign Daylight](https://github.com/VoronDesign/Voron-Hardware/tree/master/Daylight/Daylight_on_a_stick). Board 270 × 11 × 1.6 mm, M3 holes Ø3.2 at 36.000 and 233.82353 mm from the datum end on the width centreline. The gap is 197.82353 mm. Each mounting pad has eight 0.5 mm vias. Each connector pair uses 1 mm holes at 2.54 mm pitch. There are 18 LED and six resistor envelopes. Component shapes are simplified. Confirm these against the [Blurolls 270 mm board](https://www.aliexpress.com/item/1005005381162247.html), especially fitted plugs, polarity and hole pitch. Do not force fasteners or assume the seller uses the same revision.

## One shared lighting output

Six routed conductors model three parallel loads linked via the board pass-through pads. P and N are logical supply and switched return labels only. The model assumes direct rear solder exits. If angled headers are fitted, fit the actual mating connector and revise the endpoints. The nominal outside diameter is 1.2 mm. This is a routing envelope, not a wire gauge recommendation.

| Route | Path | Positive / return centreline (mm) |
|---|---|---|
| DL1 | FAN3 to right rear, via the rear-right deck opening and inside upright | 943.1 / 941.3 |
| DL2 | Right forward to front right | 131.5 / 130.6 |
| DL3 | Front left to left forward | 184.6 / 184.5 |

Lengths are geometric only. Allow for termination, strain relief, service loops and actual bend limits. Tightest modeled bend at the pads is 2.15 mm. Check wire manufacturer limits. Verify the actual cutter sweep, rear motor loom, wire retention and full motion before use. No full as-built, moving braid, thermal or electrical validation has been performed.

FAN3 is a provisional geometric destination on the Octopus. FAN0–2 appear in the prior harness. No firmware or hardware settings were changed. Keep power disconnected until the exact board revision, output assignment, voltage selection, polarity, combined current, protection, connector rating and PCB pass-through limits are confirmed. Use a suitably rated external driver if needed and revise the routing. Check clearances at travel limits with all actual leads and restraints installed.
