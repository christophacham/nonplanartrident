# Trident R2 250 · Four-wall truss lift

[Open the 3D and layer viewer](Inspect%20arms.html) · [Saved V12 printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/f9a7835c06d2e13505daf728/e/e1fc7d536dc0dd2fdafa8b66) · [Inspect the ribs](Print%20layers.png) · [See the lift at 15°](Installed.png) · [Optimization record](Topology.png)

**Bench-fit prototype.** The three holders have new tapered shells, internal diagonal braces, radial walls around the T8 sleeves and wider clearance over the moving bed posts. The rear has its own return and triangular upper cells. This lift is installed in [Onshape Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66). See the [movement check](Movement%20check.md) and [interactive printer](Bed%20travel.html) before fitting parts.

## Print in this order

| H2S project | ASA | Estimated total |
|---|---:|---:|
| [T8 and nose samples](H2S%20-%20two%20fit%20samples.3mf) | 11.82 g | 1 h 04 min |
| [Three short red caps](H2S%20-%20three%20red%20caps.3mf) | 2.98 g | 29 min |
| [Front pair and rear arm](H2S%20-%20four-wall%20truss%20arms.3mf) | 243.73 g | 10 h 16 min |
| [Rear cable clip](H2S%20-%20rear%20cable%20clip.3mf) | 1.36 g | 30 min |

All four projects use a 0.4 mm nozzle, 0.20 mm layers, nominal 0.40 mm line widths, **four wall loops everywhere**, five top and bottom layers, 0% sparse infill and supports off. Each includes a 4 mm outer brim. There are no regional wall modifiers. A rib may be too narrow for four adjacent lines, and opposing perimeter paths can meet. The slicer still prints skins, bridges and gap fill. The ribs come from the CAD.

Open as a project in Bambu Studio, retain the supplied orientation and check filament mapping. Slice again and inspect the bridges and M3 recesses. The command-line recheck of the exported projects reported success with no plate warnings or support paths. The processor log also recorded an invalid T65535 command. Only editable, unsliced projects are supplied. There is no ready-to-run machine code.

Use the **Print layers** tab in the offline viewer to see the actual path layout for each part. The reconstruction uses 0.20 mm sampling and hides brims. Leave the enclosed cavities intact when opening meshes. Each holder is one connected solid with internal voids. Automatic hole repair could remove the intended structure.

## Fit checks

Keep the bed independently supported. The seats are open and the magnets provide preload. The end caps hold the rods and magnets. They cannot prevent the balls from lifting out. No powered operating angle, payload, heat resistance or failure load has been established.

1. Confirm that your T8 barrel fits the Ø10.6 mm opening before and after fitting one Ø5 × 4 mm Voron M3 insert. The Ø4.4 mm pilots have 5.2 mm depth. There is only about 0.33 mm of nominal material between the full insert diameter and the barrel bore. Reject a cracked or distorted seat.
2. Check a cap, the two guides and the magnet in the cutaway nose sample. The sample has a small extra bridge at the cut end. Let the long hardware protrude there. Check that the ball rests on both rods and clears the magnet. The nominal ball-to-magnet gap is 0.25 mm.
3. Check the full holders against the carriage, nut, cooling parts and enclosure. The front arms now print within 145.4 × 43.0 × 43.0 mm each. The rear prints within 171.4 × 55.6 × 44.6 mm. Outer screw recesses open upward so the material builds from the inside edge. The flat 7 mm screw seating stack is retained.
4. With the bed cold and independently supported, compare deflection, twist and residual set under identical bench loads against the existing holders. Resolve positive retention and verify temperature, creep, repeated loading, cables and full travel before powered use.

Keep the compact prototype's six Ø3 × 70 mm rods, three 80 × 10 × 3 mm magnets, Ø12 balls and short caps. The older 110 mm guides and long cap tongues do not fit. The matching R2 positions use the MGN9H blocks and T8 nuts, 18 M3 inserts, 18 M3 × 8 cap and flange screws, and 12 M3 × 10 block screws. Screw and insert envelopes are simplified.

## How the design was chosen

I prioritized bending stiffness, lower local stress and resistance to twist ahead of minimum mass. I ran 24 density updates on the front and rear design envelopes independently. A 4 mm brick grid and 49% target material fraction guided the placement of continuous ribs. The solver used the solid isotropic material with penalization method with exponent 3, filtered sensitivities and four load cases. The objective weights were 20% vertical at level, 38% vertical at the inward station, 16% lateral and 26% opposed guide loading. The front right mirrors the left. [Density history](Optimization%20history.csv) includes each step. Its material fraction is a design variable, separate from the slicer's infill setting.

The printable arms were rebuilt in CAD from the density maps. [Design comparison](Design%20comparison.csv) records the initial control and 11 further concepts under identical four-wall, zero-infill settings. Screened-out shapes include early post clashes and a rear insert conflict. The final layouts clustered within about 1% in vertical displacement, below the precision of this model. I chose the one with a clean support-free re-slice. The search ranks the tested layouts only.

| Inward load comparison | Front vertical flex | Rear vertical flex | Front twist response | Rear twist response |
|---|---:|---:|---:|---:|
| Previous cellular CAD with uniform four walls and 0% sparse infill | 100% | 100% | 100% | 100% |
| New truss | 42% | 39% | 67% | 66% |

The previous CAD merely re-sliced with the new settings used 148.4 g, but lost stiffness at the mounts. Against the earlier **206.4 g Reinforced** profile with local 9- and 6-wall settings, the new arms use **37.3 g more**. The model predicts about 12% less front and 22% less rear vertical displacement, and 14% less front and 20% less rear opposed-seat movement. This is an estimate of stiffness. It cannot establish how much weight the arms can carry.

The comparison uses the exported project's modeled paths, rasterized at 0.20 mm and smoothed to approximate deposition. The elastic model used linear tetrahedra with a nominal 1.9 mm target size, 32 field samples per element, a density-to-stiffness exponent of 1.5 and Poisson ratio 0.34. It fixed the carriage pad in three directions and constrained the nut flange vertically. Loads were distributed over two 8 mm lower rod-seat patches. The +28 mm inward load station slightly exceeds the sampled rear inward travel of 27.46 mm. The −11 mm comparison station is also beyond the sampled front outward travel of 8.26 mm. These are common comparison locations only. The stress measurement is the material-weighted 99.5th percentile of equivalent stress. Discrete bond failure, print defects, steel rod bending, joints, magnet preload, ultimate strength and thermal effects are outside the model.

The [mesh and material sensitivity checks](Sensitivity.csv) use 1.0 for each comparison design. With a finer 1.55 mm mesh the inward vertical flex of the final arm was 41% of the same-setting control in front and 38% in back. Changing the density exponent to 1.2 and 1.9 gave 40–43% in front and 37–41% in back. All of these checks are estimates.

The [Main assembly movement check](Movement%20check.md) supersedes the earlier mid-stroke screen. Review the upper-corner limits and use the new offset clip with the CPAP cable. The included 42 STEP is installed in printer coordinates.

## Edit or inspect

- The two STEP lift assemblies contain 109 solids each, level and at 15° toward 330°. The individual STEP and STL files use print coordinates.
- Run **Source/build.py** with CadQuery 2.8 and NumPy to regenerate the arm and cap solids. It writes to Source/Rebuilt. Geometry changes require new fit and slicing checks.
- Run **Source/simp.py 0 4 24** and **Source/simp.py 1 4 24** with Python, NumPy, SciPy and Shapely to rerun the two coarse density studies. The final printable ribs reflect engineering interpretation of the density maps.
- The assembly preserves the [Voron Trident R2](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) hardware interfaces and the project's [three-point bed motion](https://github.com/VincentBELLEI/3Zkinematic-Ratcurve).

The matching cable cradle can be regenerated with **Source/rear_clip.py**. Use the supplied 42 STEP when updating the complete hose and umbilical.
