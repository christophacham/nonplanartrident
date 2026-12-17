# DownDraft CPAP · Integrated sides in Main

[Edit 30A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) · [Open the printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Edit the sides and bridge](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/0360044f5df645313eaedc71) · [Hose and umbilical](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5c9652d234696e826236ec14) · [Saved V11](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/af44b64125255638b954835f/e/e1fc7d536dc0dd2fdafa8b66) · [Original V9](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/9e92f2e80f7ed6d5184a92af/e/e1fc7d536dc0dd2fdafa8b66)

![Before and after](Full%20side%20comparison.png)

## The design decision

The air travels inside the full height of each side. This removes the external riser, side port, gasket, screws, fan-pocket insert and lower secondary seal. The inlet remains in the original position and feeds a split bridge above the motor. The sides narrow beside the cutter, then broaden toward the lower turn and finish in a single 3.15 × 16.5 mm slot per side with chamfered corners. There are no internal vanes. The three shallow marks on the outside are blind recesses. The nominal width across the cooling parts decreased from about 89.8 to 79.0 mm.

The V9 geometry is installed in Main as 30A. It uses the V8 cuff, Mellow hose, SHT36 cable, rear anchor and centered pose. Edit 35 in Main for changes to propagate to the installed head and printer. [30B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/524e5aa3394b12a08b73cfb0) keeps the two 4010 blowers and both DD13 ducts. These head assemblies share the 31 hardware and 32 cover. The CAD starts from imported solids. Use the supplied CadQuery sources for parameter changes. The board and connector dimensions remain placement references.

## What to print

| H2S project | Orientation | Slice estimate |
|---|---|---|
| [01 Left and right sides](01%20H2S%20-%20Left%20and%20right%20sides.3mf) | Rear mounting faces on the bed | 40.85 g · 2 h 31 min |
| [02 Inlet halves](02%20H2S%20-%20Inlet%20halves.3mf) | Open channels face up | 26.13 g · 2 h 04 min |

The totals include brim and support. These are editable projects for a Bambu Lab H2S with a 0.4 mm nozzle, ASA in slot 1, 0.20 mm layers, four walls, 18% gyroid and snug supports from the build plate. Both exported projects were sliced again in Bambu Studio 2.9.2.65. Both returned success with empty plate warnings. The CLI logged the existing profile’s T65535 tool-change diagnostic. Review the selected filament, supports, printer end sequence and tool changes in Studio. No machine G-code is supplied.

The first support-free orientations produced floating features or long bridges. The final orientations put supports on the outside. Sampled support extrusion centerlines stayed outside the modeled air volume on both sides and both inlet halves. Longest individual slicer-classified bridge moves measured about 13.9 mm on the sides and 10.7 mm on the bridge halves. These lengths do not guarantee acceptable sag. All four STL meshes reopened as single watertight volumes with no self-intersecting faces detected.

## First fit and assembly

1. Start with one side. Compare its rear seating surfaces with the carriage, check the through bores, and verify the cover and cutter can be installed and removed. Use the existing upper M3×25 and lower M3×40 screw positions. Inspect the slot for strings and bridge sag. The screw head seats are close to neighboring parts.
2. Clean both inlet halves. Match their open channels face to face and dry-fit the two shaped tongues into the side sockets. The tongue is approximately 3.77 mm long with nominal 0.20 mm clearance per side. Check tongue fit, the top support tab and the wire path first. The inlet is modeled as two printed shells. The intended prototype uses a thin sealed bond at the mating faces, with no modeled bond-line thickness. Use a joining process compatible with the printed material. Keep squeeze-out away from the throat.
3. Dry-fit the assembly around the motor. Seat the bridge over the existing tab and check the restraint slot and cuff. Check retention, air leakage, full cutter movement, filament clearance and hose pull on a cold assembly. No test print, bond test or physical airflow measurement has been performed.
4. The nominal hose length is unchanged. Leave trim allowance. Hand-check corners, lid and cable movement with the bed independently supported. The static upper inlet did not move. The earlier flexible-loop estimates are not a new moving-assembly validation.
5. For the first airflow comparison, use the same nozzle gap and blower command, turn the auxiliary fans off, and compare identical front/rear overhangs in both orientations. Compare airflow at both slots, then check for leaks at the bridge seam before changing nozzle angle. Repeat on the tilted bed only after checking clearance.

## Measured CAD limits

The lower outlet is about 12.1 mm above the modeled Bambu tip. Its minimum static all-direction contact angle is about 24.85° by the project's 0.75 mm rim convention. The silicone sock still limits the assembled clearance cone to about 20.15°. These are geometric contact angles with no operating margin. The final side and the assembled bridge each formed one enclosed air volume after capping their intended openings.

Onshape found no interference between the new module and the original hardware, cover or V8 hose set. It still flagged existing cover contact with the 2510 frame and Bambu upper mount. The cover heat-set inserts also intersect their seats by design. Verify the real parts. The revised rigid parts cleared the checked printer references at 121 positions over 250 × 250 mm. The original screen excludes moving belts, dynamic hose deformation, part tolerances, heat, extrusion buildup and the full bed-tilt range. See [travel samples](Travel%20check.csv).

## Flow comparison

![Simulated speeds](Flow%20comparison.png)

| Measured quantity | V8 | V9 |
|---|---:|---:|
| Head inlet total pressure | 487 Pa | 421 Pa |
| Mean speed near nozzle | 7.06 m/s | 8.24 m/s |
| Front sector | 4.67 m/s | 5.76 m/s |
| Rear sector | 4.66 m/s | 5.56 m/s |
| Left / right flow | 53.87 / 56.13 L/min | 53.49 / 56.51 L/min |

At 110 L/min through the 15 mm inlet, the final shape gives a modeled 13.5% reduction in required head pressure. Mean speed increases by 16.7%, with 23.3% at the front and 19.4% at the rear. The sides still receive more air. The pressure comparison excludes the upstream hose and blower. It does not predict fan duty or a measured cooling-rate gain.

I screened 16 profile and outlet variants and then evaluated three finalists with their full lower walls. In [Design screen.csv](Design%20screen.csv), BR is the installed V9. BS required only 324 Pa but averaged 6.97 m/s. BW gave 8.10 m/s with a weaker front sector. BR was selected for higher mean and weakest-sector speeds while using less pressure than V8. Early quick screens approximate the outer boundary and should not be used as final estimates.

OpenFOAM v1912, steady incompressible k–ω SST, upwind transport, no-slip walls and a pressure outlet. The imposed flow and Bambu nozzle plane match V8. Samples are 0.55 mm above a level bed with a 0.20 mm nozzle gap, averaged on a 2–4 mm annulus split into eight 45° sectors. The final BR grid has 301,806 cells and uses the same base near-nozzle spacing as V8. BR was initialized from the corresponding screening solution. The net outlet flow at iteration 210 was 110.06 L/min. The ring average changed from 8.25 to 8.24 m/s in the last 30 iterations, while the rear sector moved from 5.14 to 5.56 m/s. Treat the directional results as estimates. Stepped boundaries, finite grid spacing, the entry transition, ideal seals, omitted auxiliary fans and absent heat transfer limit accuracy.

## Files

- **V9 - Four printed parts.step** contains the printable solids in assembly coordinates. **35 DownDraft - integrated CPAP.step** also includes the board, plug and associated reference hardware. **DownDraft V9.glb** is a review mesh with the head and hose.
- **Print STLs** contains oriented meshes. The H2S projects include the supporting print profiles. **CAD source** includes a Python rebuild and verification logs.
- **OpenFOAM** is distributed separately. BR includes the final fields, starting fields, mesh, settings and solver logs. BS and BW include results for comparison.
