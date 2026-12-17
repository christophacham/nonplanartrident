# R2 250 · Compact bed arms

[Open the interactive comparison](Compare%20arms.html) · [Section](Section.png) · [Tilted lift](Installed.png) · [Underside](Underside.png)

**Cold fit prototype.** The original magnetic ball seats are open. They can lift off their rods. Keep the bed independently supported. Load capacity, retention, thermal creep, print accuracy and powered travel have not been verified. Main in Onshape remains unchanged.

## What to try

Use the closed box with tapered upper and lower ribs. Each arm is 40 mm shorter along the rods. The lower tunnel puts a continuous wall around the section, including the bottom face. A 45° roof reduces the span to bridge. At the level ball station the nominal side walls are 3.9 mm thick before the flares, the floor is 3.4 mm and the web under the magnet is 3.35 mm. The rib lengths differ between the front pair and the rear return. There are no added joints.

The biggest benefit comes from shortening the nose. At the most inward sampled position the front ball center still has 19.0 mm of guide rod ahead of it. Shortening the nose does not shorten the lever from the mount to the ball. The mount and region beneath the ball still carry the bending load.

## Hardware changes

- Use six **Ø3 × 70 mm guide rods**, two per arm. Keep the original 110 mm rods available while evaluating the prototype.
- Keep the three 80 × 10 × 3 mm magnets. Each moves 16 mm toward its mounting block. The slot and matching short red cap locate it. Magnetic preload after moving the bar has not been measured.
- Print three **short caps**. The original long tongues will not fit. The screws keep the cap on the arm. They do not capture the ball.
- The Ø12 balls, posts, MGN9H and T8 interfaces stay in place. Retain the existing M3 fasteners and Voron inserts, Ø5 × 4 mm. The CAD represents inserts by their pilot envelopes. Measure the actual hardware before assembly.

## Start with the samples

1. Open **H2S - two fit samples.3mf**. Check that the T8 nut fits the Ø11.5 mm bore before and after installing an insert. The existing M3 pilot is Ø4.4 × 5.2 mm. The straight wall between pilot and bore is only about **0.18 mm** and the entry chamfer breaks into the bore. Check for displaced plastic, cracks or interference. Stop if the nut binds or a seat splits.
2. Check the short track sample with both rods and the magnet. It reproduces the nose and has an extra 2.4 mm span at the cut end to anchor the printed lips. Let the rods and bar project out that end. Test a new cap against the other end. Check that the screws seat, the lips stay intact and the ball rides on both rods without touching the magnet. The nominal magnet gap is only 0.25 mm.
3. If the interfaces fit, compare a front arm and the longer rear arm to the originals in an independently supported, cold bench setup. Use identical fixtures and a dial indicator at the same ball locations. Check vertical movement, twist, settling and residual displacement. Resolve positive bed retention and establish load and heat limits before powered use.

## H2S projects

| Plate | Estimated ASA | Total time |
|---|---:|---:|
| Two fit samples | 14.25 g | 1 h 13 min |
| Three black arms | 213.12 g | 11 h 30 min |
| Three red caps | 3.20 g | 30 min |

All projects use the H2S 0.4 mm nozzle, 0.20 mm layers, 0.40 mm extrusion widths, four walls, five top and bottom layers, 40% gyroid, 4 mm outer brim and supports off. These follow the [Voron print settings](https://docs.vorondesign.com/sourcing.html#print-settings). Print arms flat, track upward, and the caps on their broad outer faces. Verify your material profiles, filament mapping and first layers. Inspect the internal roof, magnet lips and horizontal pilots. Bambu Studio 02.09.02.65 returned success with no plate warning for each final project. The CLI logs include floating-concentric diagnostics and an invalid T65535 tool command during processing. These are unsliced, editable 3MF projects. Slice them again in your own Studio before printing.

## Comparison

The table compares the three black prints only. H2S estimates use the same settings and no supports for all variants. The first three variants triggered a floating cantilever warning. Their masses exclude any supports that a successful print might need.

| Geometry | ASA | Front vertical flex | Rear vertical flex |
|---|---:|---:|---:|
| Existing taper | 241.6 g | 100% | 100% |
| Full truss | 242.5 g | 109% | 119% |
| Split rails | 205.2 g | 143% | 167% |
| Windowed box | 208.3 g | 99% | 94% |
| **Compact box** | **213.1 g** | **97%** | **93%** |

Lower flex is better. This is a comparative linear elastic calculation at a common +28 mm inward load station. The rear travel peaks at +27.46 mm, so +28 mm is a slight extrapolation for comparison. The table uses the same coarse mesh settings for every design. Eight millimeters of both lower rod seats share a vertical unit load. The rail pad is fixed and the T8 flange is constrained vertically. Separate lateral and opposed vertical loads probe sideways bending and local twist. The front right mirrors the front left.

A 1.9 mm target tetrahedron size check of the recommended box gave 3.4% less vertical displacement at the front and 7.4% less at the rear at +28 mm. At the level position the changes were 0.8% and 6.0% less. The opposite-load case showed 4.2% more movement at the front and 1.5% more at the rear. With a stiffer assumed core, the front bending benefit at +28 mm disappeared and the opposite-load penalty reached about 13%. Treat small differences as uncertain. The CSV includes all ratios.

The model uses linear tetrahedra, nominal 1.6 mm perimeter and 1.0 mm top and bottom skin zones, isotropic elasticity and Poisson ratio 0.34. Core stiffness was assumed to be 22% or 38% of skin stiffness. These assumptions are independent of the 40% slicer infill. The screen omits actual toolpaths, layer failure, preload, fastener compliance, rod stiffness, heat and time dependence. It compares deflection only. It cannot establish failure loads or a global optimum. [Beam bending background](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Structural_Mechanics_%28Wierzbicki%29/03%3A_Development_of_Constitutive_Equations_of_Continuum%2C_Beams_and_Plates/3.04%3A_Hook%E2%80%99s_Law_in_Generalized_Quantities_for_Beams) and [printing guidance](https://help.prusa3d.com/article/infill_42) explain why the outer section and the core both matter.

## CAD checks

The local R2 motion model checked the holders against the plate stack, posts and balls, excluding intentional rod contact, in 2,161 mid-stroke poses from level to 30° in 1° steps and 5° headings. No collision was detected in those pairs. The smallest sampled post gap was 0.90 mm. The level, 15° and 28–30° distance checks gave at least 15.46 mm to the plate stack. A separate vertical sweep from Z −415 to −268 mm every 3 mm gave at least 16.52 mm to cooling equipment at the front and 6.50 mm at the rear. This excludes full-stroke tilt combinations, cables, tolerances, nozzle motion, changing hose layouts and a printed load.

| Arm | Rod travel relative to level | Print envelope in mm |
|---|---:|---:|
| Front left and right | −8.26 to +27.97 mm | 145.4 × 40.4 × 36 |
| Rear | −11.39 to +27.46 mm | 171.4 × 48.3 × 36 |

The two lift STEP assemblies are independent snapshots at level and at 15° toward 330°. Individual STEP and STL files use print coordinates. To change the model, edit **Source/build.py** and run it with CadQuery 2.8. It writes the three arms and cap into Source/Rebuilt. Recheck clearances and reslice after a change. The two input BREP files preserve this project's R2 mounting details. The lift uses [Voron Trident R2](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) references and the project's [three-point motion principle](https://github.com/VincentBELLEI/3Zkinematic-Ratcurve).
