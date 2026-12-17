# Trident R2 250 · 51E mesh front for the 5-inch Touch Display 2

[Front option in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/9a8e9d0ac76e2718e02f8040) · [Original skirt set](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405) · [51F mesh feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/8af2a7fce30900059a1a3dba)

![Mesh option with the existing display and front corners](Front%20mesh.png)

[00 Trident R2 250](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) uses the mesh front in **50 Electronics**. The **51 Skirts - 51E mesh front** group holds it with the other skirts. Only the original front instance inside 51 is suppressed. Onshape tab 51E derives the curved front alone from 51. The last feature adjusts the screen fit. Suppress just **R2 Touch Display 2 - 5 inch fit 1** to compare the old bezel. Edit **R2 front mesh - 6.25 mm 1** to open the left or right side individually. Both are enabled in the supplied print files.

![Closed front for comparison](Original.png)

## Display fit

The [glass in tab 52](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d4ec93d0a7e0996234254813) matches the [Raspberry Pi Touch Display 2 mechanical drawing, page 4](https://pip-assets.raspberrypi.com/categories/1083-raspberry-pi-touch-display-2/documents/RP-009106-MM-8-touch-display-2-product-brief.pdf#page=4). The 5-inch display is mounted in landscape at 35°. The 103.7 × 51 mm screw pattern is unchanged.

| Dimension | Nominal value |
| --- | --- |
| Glass | 143.40 × 91.46 × 0.70 mm, R5 corners |
| Opening | 144.60 × 92.66 mm, R5.60 corners |
| Edge clearance | 0.60 mm per side |
| Distance behind glass to recessed black ledge | 0.25 mm |

The former top rail came within roughly 0.15 mm of the lens. The revised black ledge blocks the view into the bay through the seam and leaves the glass unloaded at nominal dimensions. Center the screen on its four mounting points. If the glass catches the rim, stop before tightening the screws.

[Installed preview](Installed.png) · [View perpendicular to the glass](Display.png) · [Corner detail](Detail.png)

### Quick fit test

Print [the optional 3 mm thick ring](5%20inch%20display%20-%20fit%20ring.stl) flat as supplied with the larger opening facing up. Use the same material and scaling as the front and let the ring cool. Insert the bare display gently, with the electronics passing through the center. The glass should enter the recess freely. The ring checks the outline only. It does not reproduce the four mounting posts or the shrinkage of the full curved print.

The 51E **Clearance per edge** control adjusts the recess and corner radius together. The included files use 0.60 mm. Re-export the front if you change this value.

## What changes

Only the curved front needs printing. Reuse the display, Pi, ties, four frame screws, corners, feet and red pads. Keep the existing cable route and pre-thread the ties before seating the Pi. The outer end pockets remain solid at the screw columns. The front uses the same 6.25 mm pitch and nominal 0.75 mm webs as the rear, with 76 openings per wing. Two partial cells per side are trimmed at the internal ramp for printing.

The front has a curved shell around the display with sloped internal braces. Openings go through the local wall thickness, about 3.7–17.6 mm at the sampled centers. This makes the pattern look deeper when viewed at an angle than the flat 0.8 mm rear screen. The combined projected open area is about 27.9 cm². Actual airflow and the effect on bay temperatures are untested.

![Lower corner of the revised bezel](Detail.png)

## Print and fit

- Use **H2S - Front mesh and red accent.3mf** for a black body and red display accent. Check black ASA in slot 1 and red ASA in slot 3. The editable project contains no sliced G-code.
- **Front - one color.stl** is the same single print in the diagonal, rear-face-down orientation. The **STEP** is one solid in printer coordinates. The images show the display and corners for context.
- Keep the rear rim down, rotated 42.5° across the H2S plate, with an 88° bridge angle for the Pi tie tunnels. The unbrimmed envelope is 279.8 × 264.1 × 93.0 mm. The project uses a 0.4 mm nozzle, 0.2 mm layers, four walls, five top and bottom layers, 40% gyroid, a 6 mm outer brim and no supports.
- Bambu Studio 02.09.02.65 completed 464 layers with zero support toolpaths and no floating-region warning. The two-color estimate was 10 h 47 min and 191.8 g. The command-line processor flagged T65535 during the profile’s final AMS unload. Re-slice in your installed H2S profile and check the unload and filament assignments.
- Check the small openings, frame screw access, USB lead clearance and tie passages on the physical print. Check the two sides against the existing corners before tightening.

## Digital checks

I measured the 51E and 52 Onshape exports at 740 points around the lens at four depths. The sampled radial gap was 0.599 to 0.600 mm. The closest glass-to-ledge distance was 0.250 mm. The four M2.5 screw and driver paths cleared in CAD. The rear display bracket retains its original seating contact. The nearest front corner gap was 0.20 mm. The mesh and USB tie paths retain the previous geometry.

The STEP file reopened as one valid solid. The two-color project uses the local solid and the original red accent. The local mesh and Onshape export differed by less than 0.04 mm at 20,000 sampled points in each direction. This is a check of the tessellations. Printed fit, shrinkage, strength and airflow have not been physically tested.

Adapted from the project’s Voron Trident R2 models. See the included Voron license.
