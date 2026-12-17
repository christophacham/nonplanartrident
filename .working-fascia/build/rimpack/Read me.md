# Trident R2 250 · Curved front

[Printer in Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [51 Honeycomb skirts](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405) · [Assembly STEP](R2%20curved%20front%20-%20five%20parts.step)

## Print the front with its rear face on the plate

Open the [H2S front project](H2S%20-%20curved%20front.3mf) and keep the supplied orientation. The flat rear rim goes down. The red line and honeycomb face up. The front prints as one piece. The matching half-hex corners, pads and hardware are unchanged.

The flat rim extends 2 mm into the opening along the top, sides and lower wings. The center of the lower rail grows 1.6 mm to preserve access to the screen screws. Its bed contact width increases from 2.6 to 4.2 mm. The USB rest and outer profile stay in place. The two Onshape exports show a combined contact area increase from 4,882 to 6,128 mm², or 25.5%, before the brim. Actual adhesion has yet to be tested.

![Red marks the extra bed contact area](Bed%20contact.png)

![New opening behind the display and orientation on the H2S](Print%20orientation.png)

Both triangular dividers beside the screen are open. The inclined inner faces carry the curved wings during printing. Three openings under the 35° display give access to the Pi and fasteners. The angled ends of these openings leave 3 mm bridges at their tips. The outer ends of the grille remain closed.

[Before and after](Divider.png) · [Rear face](Open%20back.png) · [Underside](Underside.png) · [Installed front](Installed.png)

## Front print settings

The front project follows [Voron’s print settings](https://docs.vorondesign.com/sourcing.html#print-settings). It uses black and red ASA at 100% scale. See [Voron’s material guide](https://docs.vorondesign.com/materials.html).

| Setting | Front project |
| --- | --- |
| Printer | Bambu Lab H2S with 0.4 mm nozzle |
| Layer height | 0.20 mm including the first layer |
| Extrusion width | 0.40 mm, classic walls |
| Walls and solid layers | 4 walls, 5 top, 5 bottom |
| Infill | 40% gyroid |
| Generated supports | Off |
| Adhesion | 6 mm outer brim |
| Placement | Rear face down, rotated 42.5° across the bed |
| Print size | 279.8 × 264.1 × 93.0 mm before the brim |
| Two-color estimate | 10 h 39 min, 203 g including the color changes |

The H2S profile used for the check has a 340 × 320 mm printable area. The first layer including the brim fits. The project assigns black to filament 1 and red to filament 3. Check the mapping before slicing. The [one-color STL](Front%20-%20one%20color.stl) and [left fit section](Fit%20sample%20-%20left%20corner%20and%20USB%20fit.stl) are also oriented rear face down.

Bambu Studio 02.09.02.65 completed the final 464-layer slice with no floating-section warning and zero support toolpaths. An independent 0.2 mm section check found one connected footprint and no disconnected layer starts above 0.02 mm². The longest unsupported portion of an individual move marked as a bridge or overhang wall measured about 4.6 mm against the preceding CAD section. The remaining places to inspect are the screw openings and underside of the screen lip. These checks are digital. Print quality and physical fit have yet to be tested.

The command-line log flagged T65535 during the H2S profile’s final AMS unload. No machine G-code is included. Re-slice the project with your installed H2S profile and review the unload sequence.

## Installation

1. If you already have the matching black corner bodies, keep them. For a first build, [the original corner plate](H2S%20-%20black%20corners.3mf) contains B left and A right as viewed from the front. Its separate settings still use 22% infill and supports. Reuse the red pads, feet and hardware. The spare pad STLs are included.
2. Check the fit with the brim removed. Position the frame nuts 86 and 147 mm either side of centre. The corner frame screws sit at ±168 mm. The screen keeps its 103.7 × 51 mm hole pattern. All four frame screw paths and the four display driver paths cleared in CAD.
3. Seat the screen and Pi, plug in the four leads and lay them in from the rear. Let the bundle rest on the lower rail and secure it to the existing deck tie points. Leave slack for servicing and check the real bend radii and underside clearance. The colored paths below stop inside the bay.

![Open sides and four USB leads](USB%20routing.png)

[Close-up of the USB leads](USB%20guide.png) · [Corner fit](Corner.png)

## CAD checks

Onshape found no interference between the revised front, the two corners and the two pads. The smallest modeled gap to each corner is 0.20 mm. The outer corner joints remain closed.

The four 5 mm cable models cleared the exported skirt at every 0.5 mm step over 48.5 mm of rearward travel. This checks access for the cable jackets. The nearest modeled plug has 2.78 mm clearance when seated. The real cables and printed fit still need a physical check.

Local solid checks found no overlap of the revised skirt with the modeled display, Pi, deck, nearby bay equipment or frame parts checked. Earlier checks elsewhere in the printer flagged contacts at the rear corner, supplies, hardware and electronics. Those are outside this change. The original M5 inserts and three M3 pad screws per foot still use undersized holes.

## Editing in Onshape

Use **51 Honeycomb skirts** for the finished part. Edit **R2 curved front and corners** for the display accent and length. [01 Colors](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fd1bffedce414be02abb6686) controls mainRGB, accentRGB and swapColors.

[51A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485) builds the final geometry. The function printRim controls the extra width on the print face. The functions rearFaceDown, rearSill and backReturn control the two openings and print surfaces. [51B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/65c2e02e07e8b306e1d3f2ce) retains the imported base. Tab 52 contains the display and the cable reference models.

The five-part STEP combines the four Onshape corner and pad solids with the locally built open front. It reopens as five valid solids. The single-color front STL comes from Onshape. The two-color project separates the main body and accent. All six STLs were checked for closed meshes. The left corner uses the previously repaired export.

The earlier slim design is preserved in **V3 - Slim front and original R2 feet**. Branch from V3 to recover that design and its corner groups.

Adapted from the project's Voron Trident R2 models. See the included Voron license.
