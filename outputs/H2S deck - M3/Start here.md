# Trident 250 • H2S deck with M3 joints

[Open the new Part Studio](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/cdcbced7b73338693d714385) · [First deck](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/fa0f89889278872e4988a5d9) · [Original printer assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/808ec09c92474f1ed2ef4701)

Use **Deck M3 - H2S.3mf** in Bambu Studio. The wide-brim project is an alternative for the same parts. Each project contains two production plates and one optional test plate. The original printer assembly is unchanged. The four imported solids together replace the 369 × 369 mm chamber deck and electronics carrier. They retain the original 3 mm floor behind the recessed honeycomb and the equipment mounting heights.

**Keep 02 Power and 04 Rear corner together as a matched pair.** Their shared joint moved 12 mm toward the front and the overlap reversed. The old and new versions of these two parts cannot be mixed. The 01 and 03 meshes are unchanged.

## Try both connections on plate 1

Print the left pair for the insert joint and the right pair for the nut joint. Use the same ASA and hardware you plan to use on the whole panel. Clear support from the ledges and holes before checking the fit. Heat-set one insert into the small round pad on Insert B, flush with the pad. Let it cool and try an M3 × 8 mm countersunk screw from the flat side of Insert A. Repeat on the other pair with an M3 nut. Check that both joints lie flat, the heads sit flush or slightly below the surface and no melted plastic fouls the overlap. Verify engagement with your actual screws and that any projecting tip clears wiring. The insert used for testing remains in the sample.

![Assembly and joint sections](M3%20assembly.png)

| Production hardware for the seams | Qty | Location |
|---|---:|---|
| Voron M3 brass heat-set insert, Ø5 × 4 mm | 6 | Round centre pads on 02 Power |
| Standard M3 hex nut, nominal 5.5 mm across flats | 6 | Three on 03 and three on 02 at the rear |
| M3 × 8 mm 90° countersunk screw | 12 | From the chamber side |

The [CNC Kitchen Voron insert dimensions](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf) give a Ø4.4 mm pilot for the 5 × 4 mm insert. Each raised pad adds 1 mm to the 4 mm upper lap, giving a 5 mm deep pilot through the lip. The nominal 8 mm screw reaches about 3 mm into the insert. The end joints have pockets 5.8 mm across flats and 2.6 mm deep. Pilot holes and hex pockets each take one type of hardware. No joint needs both an insert and a nut. Component and frame hardware are separate.

Assemble the loose panel on the bench before fitting electronics. Seat the six inserts in the power section first. Lay 01 with the flat face down, add 03 over its front lip, set 04 next to the rear of 01 and lower 02 over all three. Start all screws loosely with the heads on the chamber side. Check dimensions, alignment and flatness before final tightening.

## H2S results

![First-layer comparison](H2S%20fit.png)

The 0.4 mm nozzle projects use the existing Bambu ASA profile on textured PEI, 0.20 mm layers, four walls, five top and bottom layers, 22% gyroid and build-plate supports for the ledges. All times include the slicer's estimated startup and shutdown time. Production totals exclude the joint samples.

| Plate or layout | ASA | Estimate | Tightest nominal first-layer margin |
|---|---:|---:|---:|
| 1 • both joint samples, 4 mm brim | 16.3 g | 58 min | — |
| 2 • controller and front corner | 234.4 g | 7 h 55 min | 12.8 mm |
| 3 • power and rear corner | 288.9 g | 10 h 12 min | 9.2 mm |
| **Revised production total, 4 mm brim** | **523.3 g** | **18 h 07 min** | **9.2 mm** |
| Revised production total, 8 mm brim | 525.2 g | 18 h 13 min | 7.3 mm |
| First design, 4 mm brim | 523.8 g | 18 h 07 min | 2.3 mm |

Margins use the sliced first layer including supports and brims, measured from the outside of the specified extrusion width to the nominal 340 × 320 mm bed. They exclude printer-specific startup motions. Slicer profiles, shrink compensation and brim settings can change these figures. Both projects contain unsliced geometry. Slice the chosen project locally and check the supports and edge distances before printing.

## Why four pieces

- The original deck face is about 128,829 mm². A [Bambu Lab H2S](https://blog.bambulab.com/h2s-the-ultimate-single-nozzle-3d-printer-now-bigger-than-ever/) has 108,800 mm² of nominal bed area. Two builds are the minimum for flat, single-layer placement of the deck sections.
- Two flat pieces cannot cover the original contour on this bed. A geometric check assigned 13 perimeter points to two groups in all 4,095 nonempty, unordered ways. For each group it tested the limiting rotations where the horizontal or vertical span reaches the bed dimension, as well as zero rotation. None allowed both groups to fit, even with no brim.
- A three-piece layout with a full-width stepped rear strip would put that strip diagonally on a third plate. No two footprints in that candidate fit together. This test concerns that specific split. Equal quarters would put seams between the mounting points of both the main power supply and the controller.
- The revised stagger keeps the controller mounts together and both supplies on one continuous power section. The 315.875 × 195.835 mm power section is 12 mm shorter. The 4 mm brim project gives the largest clearance of the two final projects. The 8 mm brim costs about 2 g and 6 minutes extra if more edge adhesion is useful.

## Limits

The STEP reopened as four valid solids with no volume overlap between pairs. All 23 original raised mounting features were preserved. The 12 screw paths, six nut envelopes and six pilots were checked. The eight STL meshes have closed edges. Bambu Studio 2.9.2.65 returned success with no plate warnings for both projects. The command-line log also flagged floating-shell fill calculations on plate 3, the H2S end routine's T65535 filament return command and graphics preview initialization. Inspect the power section ledges, supported surfaces and profile in Studio. No G-code is supplied.

Physical fit, heat-set retention, warping and loaded deflection at chamber temperature are untested. Dry-fit the empty deck and check support clips, cover clearance, screws, wiring and motion. Verify retention and deflection under representative dummy loads before mounting electronics. Check the physical relay against its reference model.
