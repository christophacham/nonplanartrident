# Trident R2 250 · Flat side skirts

[51 Honeycomb skirts](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405) · [53 Bay equipment](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2af9d1fde7245b2a020db14b) · [Printer assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [STEP](Flat%20side%20skirts%20and%20spacers.step)

The fan pads are flush with the inside honeycomb face. The orange highlight shows the common plane on the right skirt. The old left pads stood 0.363 mm above the grille and the right pads stood 1.000 mm above it. The M3 screw seats retain 1.8 mm of material.

![Original right pad and revised common print surface](Flush%20mounts.png)

## Printing

Place the flat face with the fan pads on the plate. Keep the diagonal orientation supplied in the projects and STLs. Each skirt measures 343 × 67 × 20 mm and fits diagonally in about 277.4 × 261.9 mm before the brim.

| H2S project | Contents | Estimated time | ASA |
| --- | --- | ---: | ---: |
| [Left](H2S%20-%20Left%20skirt.3mf) | One left skirt | 4 h 12 min | 88 g |
| [Right](H2S%20-%20Right%20skirt.3mf) | One right skirt and both 1 mm frames | 4 h 23 min | 90 g |

Both projects use a 0.4 mm H2S nozzle, 0.20 mm layers, 0.40 mm line width, four walls, five top and bottom layers, 40% gyroid and a 4 mm outer brim. Supports are off. Both projects sliced to 100 layers with zero support toolpaths and no floating-section warning. The command-line slicer logged T65535 during the machine profile’s final AMS unload. Re-slice with your installed H2S profile and review the unload sequence. The files contain no machine G-code.

## Assembly

Left and right are as viewed from the front. Seat both left fans directly on the skirt. On the right fit a single 1 mm frame between each fan and the honeycomb. The right project already includes both frames. The [spacer STL](Right%20fan%20spacer%20-%20print%20two.stl) is available separately for replacements.

![Exploded view of the two spacers shown in orange between the right skirt and fans](Right%20fan%20stack.png)

The right fans face the grille with their blades nearest it. The frames retain 1 mm of axial clearance and 1.3 mm of radial clearance to the modeled blade sweep. The left fans face the other way. The frame color in the exploded view is a highlight. All printed parts use black ASA in these projects.

The reference M3 × 6 screws project about 4.2 mm past the left skirt and 3.2 mm past the right spacer. The fan model contains clearance holes. Confirm the actual fasteners engage your fan hardware and check free rotation with the printer off. No physical print or retention test has been performed.

## Verification and editing

The two Onshape skirt exports each have one connected flat face of about 6,209 mm² including all eight mounting pads. The assembly interference check included both skirts, all four housings and rotors, and both right frames. No overlap was detected. Separate local checks included the sixteen reference screws. The four-part STEP was rebuilt from the original solids with the same changes and reopened as four valid solids.

The features **R2 flush side fan mounts** in 51 and **R2 side fan hardware** in 53 work together. [51A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485) holds their editable geometry. The front and rear skirt designs are unchanged.

Adapted from the project's Voron Trident R2 models. See the included Voron license.
