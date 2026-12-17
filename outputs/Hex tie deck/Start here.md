# Trident 250 • Hex tie deck

[Open the new Onshape Part Studio](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/81e3d531f0e4b33cf4210b45) · [Original printer assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/808ec09c92474f1ed2ef4701)

The four sections replace the full 369 × 369 mm deck and its electronics carrier together. Use all four parts from this set. The STEP opens in the printer coordinate system. The Part Studio holds the four imported solids. The original assembly is unchanged.

![Deck and test piece](Hex%20tie%20deck.png)

## Try a tie first

Open **Hex tie deck - H2S - 8mm.3mf** in Bambu Studio and start with plate 1. To test just the honeycomb, print **Hex tie test.stl** flat side down, with the hexes facing up. The 54 × 62.4 × 8 mm sample has seven cells and twelve passages. Use your intended filament, bridge settings and 3.6 mm ties. Keep support out of the tunnels.

1. Find a wall marked on the routing map. Slide the tapered tail down a ramp toward the opening. Feed it under the wall until the opposite ramp lifts it into the neighbouring cell.
2. Lay the cable along that wall and loop the tie around it. Both ends stay on the electronics side. Try each of the three grid directions on the sample and check for sag, sharp strands or a cracked bridge before printing the large pieces.
3. Plan routes before fitting boards and supplies. Thread ties in advance where a component will restrict access. Keep ties clear of mounting surfaces, connectors and fan blades.

All 215 hexes have at least one passage. The grid uses 17.6 mm centre spacing. A typical wall is 4 mm thick, with a 4.8 mm wide passage, 2.6 mm throat height and 2.4 mm roof at its centre. The cable routes leave 3 mm of plastic on the chamber side. The frame lip, equipment mounts, lap joints and screw seats have solid areas. Cells beside an overlap have extra material on the joint side. No cable tie needs to cross a joint.

![Marked passages and cross section](Routing%20map.png)

## Print on the H2S

Use one project. The 8 mm outer brim gives more adhesion area for the large ASA sections. The 4 mm project gives more bed clearance. The same parts are in each. The two production plates are the minimum for a flat layout since the deck area exceeds one H2S bed. The staggered split keeps the controller mounting points together and both supplies on one section.

| Plate | Contents | 8 mm brim | 4 mm brim |
|---|---|---:|---:|
| 1 | Optional tie and joint tests | 28.7 g · 1 h 27 min | 28.2 g · 1 h 24 min |
| 2 | 01 Controller + 03 Front corner | 246.7 g · 10 h 03 min | 245.7 g · 9 h 59 min |
| 3 | 02 Power + 04 Rear corner | 304.7 g · 12 h 05 min | 303.9 g · 12 h 02 min |
| **Production** | **Plates 2 and 3** | **551.4 g · 22 h 09 min** | **549.6 g · 22 h 02 min** |

Estimates use Bambu ASA, textured PEI, a 0.4 mm nozzle, 0.20 mm layers, four walls, five top and bottom layers and 22% gyroid. Keep the smooth face down and supports from the build plate only for the overlapping ledges. Minimum first-layer edge margins on the nominal 340 × 320 mm bed are 7.3 mm and 9.2 mm with the 8 mm and 4 mm brims respectively, including supports and excluding startup motions.

![First layer with 8 mm brim](H2S%20layout.png)

## Fit the M3 joints

| Seam hardware | Quantity | Position |
|---|---:|---|
| Voron M3 insert, 5 mm OD × 4 mm long | 6 | Raised round pads on 02 |
| M3 nut, 5.5 mm across flats | 6 | Three seats on 03 and three at the rear of 02 |
| M3 × 8 mm, 90° countersunk screw | 12 | From the smooth chamber side |

Plate 1 has an insert test pair in the middle and a nut test pair at the right. Allow one extra insert for testing. Remove supports, heat-set the insert flush in Insert B and let it cool. Mate it with Insert A. Try the other pair with a nut. Confirm the laps lie flat, the heads sit flush or just below the surface and the screws engage without obstructing anything. The pilot is Ø4.4 × 5 mm and the hex seats are 5.8 mm across flats × 2.6 mm deep.

Heat-set the six inserts in 02 before assembling. On a flat bench, place 01 face down on its smooth side. Fit 03 over its front lip, put 04 beside 01 at the rear, then lower 02 over the other three. Fit the six nuts in the indicated seats. Start all twelve screws loosely. Check alignment and flatness before tightening evenly. Frame and equipment fasteners are separate.

![M3 joint assembly](M3%20assembly.png)

## Checks and limitations

- CAD checks found four valid STEP solids with no overlapping volume, all 23 original raised mounting features intact and clearance for the seam hardware. All nine STL meshes are closed.
- On the bare deck, a curved 3.6 mm wide × 1.4 mm thick strap with a 3.55 mm centreline bend radius cleared all 497 passages individually. Actual tie thickness and stiffness vary. The render illustrates the tie and cables. They are separate from the printed piece.
- Bambu Studio 2.9.2.65 completed all three plates in both layouts with empty plate warning fields. The generated extrusion paths left the central 3.6 × 1.5 mm space clear over 6 mm of travel and covered the roof of each passage, including the 12 test passages. The command-line log also reported floating-fill calculations, a T65535 end-routine command and a graphics preview error. Slice the project on your machine and inspect bridges, ledges, supports and bed margins before printing. The supplied projects contain no machine G-code.
- This design has not been printed or load-tested. Check actual tie threading, bridge strength, insert retention, warping and loaded deflection at operating temperature. Dry-fit the empty deck and check frame support, component and cover clearances, wiring and movement before installing electronics. Verify the relay against the physical part.
- The optional [CAD source](CAD%20source/README.md) rebuilds the STEP and STLs from the integrated blank and the stored honeycomb layout.
