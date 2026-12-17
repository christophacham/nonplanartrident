# Trident R2 250 · Direct fan mounts

[Onshape assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [51 Skirts](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405) · [53 Fans and hardware](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2af9d1fde7245b2a020db14b) · [Installed STEP](Integral%20skirts%20-%20installed.step)

![Right intake with the fine mesh printed into its grille](Direct%20mount.png)

**Each grille prints in one piece.** The left skirt, right skirt, rear skirt and two 1 mm right fan spacers make five printed pieces. The previous set used fifteen across these same positions. The six clamps and four loose screens have been removed. Reuse the matching corner bodies, red accents and curved display front. The existing rear connector positions and cable routes remain unchanged.

## Continuous rear honeycomb

The raised divider used to split the last cell on the rear grille. The two end pockets now follow the adjacent rounded honeycomb and leave 4 mm of backing. The small returns at the top and bottom meet the existing ribs. The corner bodies, foot accents, mounting axes, mesh and power openings keep their original positions. **Only the rear skirt changes.**

![Before and after](Rear%20edge%20comparison.png)

[Rear STL in print orientation](Rear%20skirt.stl) · [Rear STEP in assembly position](Rear%20skirt.step) · [Rear elevation](Rear%20elevation.png) · [51D Feature Studio](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/72726e8e410e046082c8e999)

In tab 51, suppress **R2 rear grille - continuous hexagons 1** to compare the original. Leave **Blend rib ends** selected for the printed design. The 12 bodies remain separate. The closest modeled gap to each rear corner is 0.20 mm. Check the fit of the real parts before assembly. The IEC body has surface contact with the panel. The knurled insert references retain their original interference in the plastic.

## Print on the H2S

| Project | Contents | Estimated time | ASA |
| --- | --- | ---: | ---: |
| [01 Left](01%20-%20Left.3mf) | Exhaust skirt | 4 h 27 min | 90 g |
| [02 Right](02%20-%20Right.3mf) | Intake skirt and two 1 mm clearance frames | 4 h 35 min | 92 g |
| [03 Rear](03%20-%20Rear.3mf) | Rear skirt with both mesh vents | 5 h 09 min | 105.5 g |

Keep the supplied diagonal orientations. The flat inner faces and the fine mesh touch the bed. Each grille is 20 mm high in print orientation. The 0.8 mm mesh spans the first four 0.2 mm layers and uses a 6.25 mm pitch with nominal 0.75 mm webs. The grilles use black ASA, a 0.4 mm nozzle, Arachne walls, four perimeters, five solid layers at each surface, 40% gyroid and a 4 mm brim. All three projects sliced with zero support toolpaths and no floating-section warnings. The separate spacer STL is available for replacement. Its two copies are already on plate 02.

The Bambu Studio 02.09.02.65 command-line processor logged T65535 in the H2S profile’s final AMS filament unload. The editable projects contain no sliced toolpaths. The revised rear project omits printer start and end tones. Re-slice with your installed profile and review the first four mesh layers and unload sequence.

## Fan installation

Viewed from the front of the printer, both right fans blow into the bay across the controller and both left fans blow out past the power supplies. Follow the airflow arrows on your actual fans. Keep their original cable exits clear.

![Assembly comparison with parts separated for clarity](Right%20mount%20comparison.png)

Use **16 black M3 × 6 socket-head screws**, four per fan, with the inserts already fitted to your 6020 fans. The skirts have clearance holes and recessed head seats. All screws go in from the exterior. The fan hole pattern is 50 × 50 mm.

- **Left exhaust** — Seat each fan directly against the skirt. The 2.4 mm printed shoulder leaves 3.6 mm of nominal screw reach.
- **Right intake** — Place one 1 mm spacer between each fan and the skirt. The 1.8 mm shoulder plus the spacer leave 3.2 mm of nominal reach. The existing right spacers can be reused. Their lighter color in the exploded image is for visibility.

[Left assembly](Left%20assembly.png) · [Right assembly](Right%20assembly.png) · [Recess detail](Bolt%20detail.png)

Start each screw by hand and check usable thread depth before tightening. The CAD fan bores are clearance references. The brass inserts and their internal threads are represented by your actual hardware. With power off, check that the rotors turn freely after tightening. The modeled right rotor sweep has 1 mm axial clearance to the grille and about 1.3 mm radial clearance to the frame. Check airflow, noise and electronics temperatures on the physical build. Replacing a damaged mesh now requires reprinting its skirt.

## CAD and verification

The original live Onshape check covered the deck, skirt group, all four fan housings and rotors, the two right frames and sixteen fasteners. It found no interference in this selection. The left and right grille STLs came from the live export. The revised rear STL and STEP use the local CAD model. The removed volumes from Onshape and local CAD were 4.739 and 4.733 cm³, respectively. Each has one watertight body and a connected first layer. The STEP contains five valid locally rebuilt solids in assembly position. The Onshape features are **R2 direct fan mounts - outside M3**, **R2 integral mesh - sides and rear** and **R2 side fan hardware - M3 x 6** in [51A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485). The front and matched rear corners remain separate.

![Rear grille retaining the original switch and power connector](Rear%20and%20intake.png)

Adapted from the project’s Voron Trident R2 models. See the included Voron license.
