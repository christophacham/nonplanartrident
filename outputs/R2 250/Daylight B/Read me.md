# 80F • Flush Daylight with opal lenses

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [80F hardware and wires](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d1c9bd20f6355068bfa1fb69) · [80G wiring source](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1bcdf6305314d42d1f3a7290)

Use 80F for the Dual 4010 build. The CPAP hose crosses the left lamp in sampled motion. Suppress 80F before evaluating CPAP in CAD. Do not run CPAP with this installation without changing the hose path and verifying motion. The kit is fixed in the main assembly through one board. Onshape reports multiple fixed parts because other groups are also fixed. Earlier 80 and 80B lighting instances are suppressed.

## Fit a short sample first

1. Print 03 Seat test and 04 Lens test, one each, in the proposed final materials. Both samples are 32 mm long. Use the STLs as oriented, with the carrier rail face and the lens outer face down. Dimensions are in mm. Check snap engagement gradually along the edge. Test removal, retention at chamber temperature and electrical insulation before making three long copies. These are unprinted prototypes. The nominal lens capture is only 0.16 mm on each side. A hard, brittle material may crack.
2. Print three of 01 Carrier in opaque black heat-resistant material and three of 02 Opal lens in translucent material suitable for the measured LED and chamber temperature. Use the same orientation as the tests. The 292.6 mm carrier can be turned diagonally on a 250 mm square bed. Check toolhead exclusions, first-layer adhesion, bridges over end wire pockets and long-part warping in the slicer. The 270.3 mm lens has a 0.9 mm optical face. Diffusion and brightness require a physical test.
3. Verify the actual PCB against the [Voron layout](https://github.com/VoronDesign/Voron-Hardware/tree/master/Daylight/Daylight_on_a_stick). Each 270 × 11 mm PCB has two 3.2 mm holes 197.82353 mm apart. Check the vendor revision, rear solder exit, screw-head clearance and polarity. Assembled right-angle headers will not fit the narrow pockets. The model assumes direct rear solder leads.
4. Use two M3 × 5 low button-head PCB screws per board. The carrier STEP and STL have 2.55 mm pilot bores for tapping M3 in plastic. Use a bottoming tap and test on a spare part. Check engagement and avoid bottoming. The assembled CAD uses thread envelopes. Screw shapes are simplified. Deburr and clear the wire pockets. Feed each pair out the back before seating the board and fitting the lens.
5. Use two M3 × 8 button-head screws and matching low-profile M3 slot nuts per lamp. The rail holes are 282 mm apart. Check actual nut lengths and engagement around the frame joints. Slot nuts and cable restraints are not included in the geometry. The flat top of the extrusion remains available for a top hat. A specific top-hat model was not fitted.

## Locations

All three faces aim 45° down and inward. The flat mounting faces meet the bottom of the 2020s at Z −40. The PCB edge is about 1.61 mm below the rail. The overall drop is 13.50 mm. X increases to the right and Y toward the rear.

| Rail | Carrier centre | Slot screw centres |
|---|---|---|
| Left | X −390, Y 222 | Y 81 and 363 |
| Right | X 0, Y 222 | Y 81 and 363 |
| Front | X −169, Y 0 | X −310 and −28 |

## Internal harness

80F Wired assembly.step has 27 solids including six conductors. 80F Daylight flush.step has the 21 mechanical solids. Edit DL80F 3 Channels in Onshape 80F to adjust interior waypoints. 80G contains the embedded table and coordinate data. The local CSVs are equivalent by wire ID. The original 65 harness is separate and unchanged. The boards share one dimming circuit through parallel pass-through pads.

| Pair | Route | Positive / return length in mm |
|---|---|---|
| DL1 | Controller, right rear deck opening, inside right rear upright, right board | 905.0 / 902.5 |
| DL2 | Right to front around the inside front-right corner | 177.3 / 176.8 |
| DL3 | Front to left around the inside front-left corner | 226.9 / 226.9 |

Lengths are geometric centrelines. Add allowance for terminations, bends, restraints and service. The 1.2 mm modeled jacket diameter and 1.398 mm tightest bend at the pads are space estimates. Confirm actual wire bend limits, insulation at the solder joints and strain relief. Keep the pairs inside and secure them at the rear loom anchors and beneath the front corners. Verify the actual plugs and available space. FAN3 is provisional. Do not energize until the controller pinout, selected voltage, combined load, wiring, protection, temperature and pass-through ratings are verified. No firmware, jumper or power changes were made.

## Checks and limits

The wired STEP was reimported and all 27 solids passed CAD validity checks. All four print STLs were checked as closed volumes. Local reference meshes gave about 24 mm minimum camera separation and 34 mm to the parked Dual 4010 braid and guide assembly. The latter is not a dynamic clearance. Test the full travel of the actual braid, toolhead, cutter and tilting bed with power isolated before use.

The local model showed zero new hits on the direct rays to 63,001 nozzle and 47,628 level-bed points per camera. This isolates lighting geometry from other possible occluders. At nominal C/E/F/G focal lengths of 3.85/3.75/3.50/4.35 mm, only wire fragments entered the rendered views, with no visible lamp bodies. At 2.8 mm the E and G images include parts of the fixtures. Exposure, reflections, lens distortion and flicker were not measured.
