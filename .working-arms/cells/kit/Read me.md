# Trident R2 250 · Cellular arms

[Explore the arms in 3D](Compare%20arms.html) · [Material sections](Material%20sections.png) · [Inside the arm](Section.png) · [Cross-rib](Cross%20rib.png) · [Installed](Installed.png) · [Underside](Underside.png)

**I would bench-test Reinforced first.** This is a local design study of the three 70 mm rod holders. The live Onshape printer remains unchanged. The ball seats are still open and can lift off the rods. Support the bed independently for cold fit checks. No safe payload, operating temperature, tilt or powered motion has been established.

## What to print

Open the complete **3MF project** in Bambu Studio. The location and thickness of the walls matter here. The STEP and STL files carry the CAD geometry only. Choose one arm profile. Both share the same geometry and accessories.

| H2S plate | ASA estimate | Total estimate | Purpose |
|---|---:|---:|---|
| [Two fit samples](H2S%20-%20two%20fit%20samples.3mf) | 13.88 g | 1 h 03 | Print first |
| [Three red caps](H2S%20-%20three%20red%20caps.3mf) | 2.98 g | 29 min | Reuse the short caps if already printed |
| [Reinforced arms](H2S%20-%20Reinforced%20arms.3mf) | 206.42 g | 7 h 24 | First choice for bench testing |
| [Light arms](H2S%20-%20Light%20arms.3mf) | 178.33 g | 6 h 24 | Lower-mass comparison with greater flex |

All four projects use the H2S 0.4 mm nozzle, 0.20 mm layers, 0.40 mm nominal line widths, 4 mm outer brims, **0% sparse infill** and supports off. Solid skins, closed walls, gap fill and bridges remain. This is an experimental departure from [Voron's four walls and 40% infill](https://docs.vorondesign.com/sourcing.html#print-settings). [Prusa's wall and layer guide](https://help.prusa3d.com/article/layers-and-perimeters_1748) explains the tradeoff with unsupported top skins.

| Arm region | Reinforced walls / top / bottom | Light walls / top / bottom |
|---|---:|---:|
| Span | 3 / 7 / 7 | 3 / 6 / 6 |
| T8 and carriage mount | 9 / 11 / 11 | 7 / 9 / 9 |
| Inner guide seat | 6 / 9 / 9 | Uses span settings |

The projects include slanted modifiers near the carriage to stagger wall transitions. Reinforced adds a second modifier around the inner guide seat. Local thickness may limit the number of lines that actually fit. Keep the modifiers attached. Slice the unsliced projects again with your filament mapping. Inspect bridge direction, the T8 roofs, magnet lips and the guide seats. Check that no automatic mesh repair has filled the two sealed triangular passages.

Bambu Studio 02.09.02.65 reopened and sliced all four projects. Each reported success, no plate warning and no support toolpath. The command-line logs still include floating-concentric diagnostics and a T65535 tool-command message. No machine-ready G-code is included. A local toolpath check found the largest unsupported patch near the upper rear shoulder. Inspect that roof on the first print. A support-free slice cannot establish real bridge quality.

## Hardware and fit

Use six Ø3 × 70 mm guides, three 80 × 10 × 3 mm magnets, existing Ø12 balls and posts, and three matching short caps. The original 110 mm guide rods and long cap tongues do not fit. The magnet sits 16 mm farther toward the rail than in the 110 mm build. Keep the MGN9H and T8 interfaces, M3 × 8 flange and cap screws, M3 × 10 rail block screws, and Ø5 × 4 mm Voron M3 inserts. The STEP assemblies use pilot envelopes for the inserts.

1. Test a real T8 nut in the small cylindrical sample before and after fitting an insert. The nominal 10 mm barrel has 0.30 mm radial clearance in the new **10.6 mm bore**. Check your nut size first. The Ø4.4 mm pilot leaves 0.63 mm of straight material instead of 0.18 mm. The entry leaves only 0.23 mm. A 5 mm insert leaves a nominal 0.33 mm radial web. Reject cracking, binding or displaced plastic in the bore.
2. Check both rods, the magnet and one cap in the nose sample. The cut end has an extra 2.4 mm bridge to support the lips. Allow the long hardware to project from this end. The test plate uses nine walls for close inspection of both interfaces. Compare the full print at its actual local wall count.
3. Check the ball riding on both guides. The nominal ball-to-magnet gap is just 0.25 mm. The caps retain the internal hardware, not the bed. Compare flatness, twist and displacement on a cold independent fixture against the existing arm under the same known test conditions. Resolve positive retention and validate load capacity, cycling and heat creep before use.

The front arms fit within 145.4 × 40.4 × 42.6 mm each in print orientation. The rear fits within 171.4 × 50.7 × 44.0 mm. The highest ribs rise 6.6 mm at the front and 8.0 mm at the rear above the previous holder envelope. The lower mounting plane stays fixed. Check upper-stroke travel in your actual machine.

## Why these cells

A hollow six-sided lower passage keeps the underside continuous. Two small longitudinal triangular cells guide the inner walls toward the rod seats. A 1.8 mm diaphragm with a central arch ties the sides together at the inward end of ball travel. Tapered upper ribs deepen the loaded section by the carriage. The longer rear arm has an extra hexagonal pocket. Each part is one connected solid. The two enclosed voids appear as negative internal shells in a mesh inspection.

This was a load-guided comparison of modeled rib layouts and wall distributions. It does not establish a globally optimal shape. The direct 0% conversion of the previous compact design weighed only 133.8 g, but predicted vertical deflection more than doubled. The trial external hexagon and triangle ribs also left large bending losses. The final candidates put the extra walls at the carriage and under the ball.

| H2S profile | Arms only | Inward vertical flex, front / rear | Opposed seat movement, front / rear |
|---|---:|---:|---:|
| Previous 40% box | 213.1 g | 100% / 100% | 100% / 100% |
| Reinforced | 206.4 g | 95% / 98% | 108% / 113% |
| Light | 178.3 g | 113% / 117% | 124% / 130% |

Lower is stiffer. At the same inward station the modeled lateral flex of Reinforced was 86% of the reference at the front and 73% at the rear. It retains similar vertical stiffness, with increased local twist response. The stress screen also showed some local increases. There is no evidence yet for a higher breaking load.

## Verification limits

The [comparison data](Relative%20response.csv) use a common G-code-based density estimate for all variants. A local calculation rasterized relative extrusion along straight paths at 0.20 mm resolution, removed brims and smoothed the result. Linear tetrahedra sampled these fields at 32 points each. Relative elastic modulus was approximated by density raised to 1.5, with a 0.001 floor and Poisson ratio 0.34. The nominal mesh target was 1.9 mm. The rejected rear triangle trial required a separate 1.89 mm mesh. Both final arm profiles were recalculated from the reopened 3MF slices. The right front mirrors the left.

The guide block pad was fixed and the nut flange restrained vertically. Two 8 mm patches under the rods shared a vertical load. Additional tests used a lateral load and equal opposite vertical loads on the seats. The latter is a measure of local twist response. The +28 mm test station slightly exceeds the rear's +27.46 mm sampled radial travel. This model omits joint compliance, discrete layer adhesion, local buckling, residual stress, magnetic preload, steel rod stiffness and heat. The stress indicator is the material-weighted 99.5th percentile of modeled equivalent stress. It cannot predict failure.

Changing the density exponent from 1.15 to 1.90 on the pre-export slices moved the reinforced vertical result from about 2% more to 13% less flex at the front, and about 7% more to 11% less at the rear. Small apparent gains are within the uncertainty. The models are for ranking bench candidates.

The local R2 collision screen checked 2,161 mid-stroke poses from level to 30° in 1° increments and 5° headings. No clashes appeared in the sampled holder-to-plate, holder-to-post or ball-to-non-rod pairs. The smallest sampled post gap was 0.90 mm, the plate-stack gap 14.38 mm and the intended magnet gap 0.25 mm. A separate vertical scan from Z −415 through −268 mm in 3 mm steps found at least 16.41 mm to the modeled cooling systems at the front and 6.50 mm at the rear. This excludes simultaneous full-stroke extremes, the moving tool, flexible cables, hose routes, tolerances and hardware variation.

## Files

The two STEP lift assemblies contain 109 solids each, level and tilted 15° toward 330°. Individual STEP and STL exports are in print coordinates. To edit the arms and cap, use **Source/build.py** with CadQuery 2.8. It rebuilds the solids in Source/Rebuilt. Check and reapply the local shell settings after geometry changes. The two original BREP inputs preserve this project's mounting details from the [Voron Trident R2 reference](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD). The bed uses the project's [three-point motion principle](https://github.com/VincentBELLEI/3Zkinematic-Ratcurve).
