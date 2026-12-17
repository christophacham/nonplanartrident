# 80 Daylight · Trident R2 250

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [80 Daylight installed](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/b017fb00e169adc8a036a105) · [80A routing feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/9b8e30c296de63296177197c)

Search Main for 80 Daylight installed. The 38 solids form one rigid instance, fixed via the left board. The 74 and 75 tabs remain comparison studies. In 80, edit DL80 3 Channels for interior waypoint adjustments. For endpoint changes edit bends80 in 80A. The from-to data and channel points are embedded in 80A. The CSV files here describe the same wire IDs and points, independently of row order. The Daylight wire data table uses the same Cable/Wire Routing suite as 66. The original 65 harness and its tables are unchanged. In 80 the channel shift is applied during the Channels operation. The local STEP files already include this shift. Do not apply it twice.

## Mechanical fit

Use 80 Wired assembly.step as the complete local reference. 80 Daylight installed.step contains the hardware only. Geometry is in installed millimetres. Files are prototype geometry, not sliced plates. Print one each of L1, L2, R1, R2, F1 and F2. Reorient for printing. Use three 184 mm baffles, each centred on the PCB back with a nominal 0.2 mm insulating adhesive layer. The recess leaves component and terminal access. The 360 mm rear channel and cover represent a two-piece raceway. Allow 0.25 mm mounting tape against the rear panel. Source an equivalent profile or bond the cover, as there is no snap catch. Dry fit before applying tape. Provide mechanical strain relief on the short open links and the run inside the bay. Keep wiring clear of hot components, sharp edges, the spool and moving parts.

Use six M3 × 8 rail screws with suitable 2020 slot nuts and six M3 × 6 board screws with nominal 4 mm long brass inserts. Check purchased insert pilot requirements against the modeled 4.6 mm pilot. The models show screw and insert envelopes. Slot nuts, adhesive, end relief and the controller plug housing are not included. Check engagement and clearance with actual hardware. The brackets slide independently in the rail slots and give fixed angles. L and R aim 35° below horizontal and F aims 42° below horizontal. The left board is rotated end for end to maintain pair order. The left light is outboard of the frame and requires open sides or a panel offset.

Board shape and hole pattern follow [VoronDesign Daylight](https://github.com/VoronDesign/Voron-Hardware/tree/master/Daylight/Daylight_on_a_stick). Board 270 × 11 × 1.6 mm, M3 holes Ø3.2 at 36.000 and 233.82353 mm from the datum end on the width centreline. The gap is 197.82353 mm. Each mounting pad has eight 0.5 mm vias. Each connector pair uses 1 mm holes at 2.54 mm pitch. There are 18 LED and six resistor envelopes. Component shapes are simplified. Confirm these against the [Blurolls 270 mm board](https://www.aliexpress.com/item/1005005381162247.html), especially fitted plugs, polarity and hole pitch. Do not force fasteners or assume the seller uses the same revision.

## One shared lighting output

Six routed conductors model three parallel loads linked via the board pass-through pads. P and N are logical supply and switched return labels only. The model assumes direct rear solder exits. If angled headers are fitted, fit the actual mating connector and revise the endpoints. The nominal outside diameter is 1.2 mm. This is a routing envelope, not a wire gauge recommendation.

| Route | Path | Positive / return centreline (mm) |
|---|---|---|
| DL1 | FAN3 to right rear, via the rear-right deck opening and rear panel | 1096.4 / 1095.8 |
| DL2 | Right forward to front right | 181.0 / 181.3 |
| DL3 | Front left to left forward | 179.5 / 179.5 |

Lengths are geometric only. Allow for termination, strain relief, service loops and actual bend limits. Tightest modeled bend at the pads is 2.15 mm. Check wire manufacturer limits. Local screening included the rear-panel clips and both G bracket references. The cable channel has over 37 mm modeled clearance to each G option. No full as-built, moving braid, thermal or electrical validation has been performed.

FAN3 is a provisional geometric destination on the Octopus. FAN0–2 appear in the prior harness. No firmware or hardware settings were changed. Keep power disconnected until the exact board revision, output assignment, voltage selection, polarity, combined current, protection, connector rating and PCB pass-through limits are confirmed. Use a suitably rated external driver if needed and revise the routing. Check clearances at travel limits with all actual leads and restraints installed.
