# Trident R2 250 · Y-frame joint revision and load study

16 December 2026 · Engineering prototype · All CAD in mm

[Read the four-page review](Carrier%20and%20fork%20review.pdf) · [Cut and assembly guide](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf) · [Hardware counts](Frame%20and%20lift%20BOM.csv) · [Fork and carrier files](Parts/Joint)

[5A Frame](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/88f228a29b50e97f156ab6a0) · [5B Working lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d) · [5C Exploded](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6b0c94175e9e08b0afade9a) · [5D Pose source](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/bef31f38c049d4ca58d1b858) · [5E Guide](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/0d7e933951bf927b985cabbd) · [5F Bench parts](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5824e0899097aa88a4911c07) · [5G Static simulations](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/b1e7a6c90600fc8b4152b046)

![Previous carrier at left and replacement at right](Views/Carrier%20comparison.png)

## Use these files

The revised three identical machined carriers and three printed forks are in Parts/Joint. The STL files are flat-side down. Keep the six printed stops in Parts/02, the hub plate, square-cut profiles, cable stay and V4 pivots. The side projections are gone. The two tabs on each orange cap must stay. Each stop takes one M3 × 8 button screw and an offset M3 T-nut. The matching STEP detail is [here](CAD/Front%20right%20-%20rail%20stops.step). The 5B STEP is level for the supplied FeatureScript. Use the other lift STEP for the static 20° view.

Keep the 5F test fixture out of the build. Only the carrier belongs on the printer. The support and mandrel simulate the attachment faces and the 42.5 mm load offset. The full printer remains a separate study.

| What to check | What remains open |
| --- | --- |
| Carrier | Bore both bush seats coaxially to the selected bush maker's fit. The Ø10 bore is nominal. The R1.25 transitions blend into four Ø6.3 screw clearances. Check bore distortion after pressing. |
| Roll joint | The M6 shoulder, female shank, spacers, two bushes and shims transmit a moment. Check thread engagement, ball freedom and return play with the real pair. Verify the supplier permits transverse shank loads. |
| Fork | First fit one rear support. The attachment to the lead screw and the vertical guide must stay aligned. Use independent support, incremental known loads and a dial indicator to check cold and hot movement. Stop if it binds, takes a set, slips or develops play. |
| Rail stops | Check capture and screw clearance on the real MGN12C. Only about 0.66 mm of modelled rail remains beyond the block at contact. These are passive retainers. Avoid powered end impacts. |
| Complete lift | Verify harness flex, strength and creep, frame and tool clearance, plate thermal growth, Z torque and loss-of-power behaviour separately. Do not run a solid test block as a proof load. |

## Interpreting the simulations

Open 5G → Simulation, select the named study and enable Show results. Onshape recalculates the selected column if stale. All four results use the same fixed top support and bonded touching faces, with the 6061 library material on the three bodies and a uniform upward pressure on the 100 mm² square face. There are no hidden trial pieces in the working bed. Peak displacement is on the surrogate mandrel. The other components of the printer are excluded. The 134 N comparison applies an equivalent magnitude in the same direction. It cannot reproduce actual 3D joint contact at tilt.

[Native case values](Analysis/Onshape%20linear%20static.csv) · [Native 25% case](Views/Onshape%20Load.jpg) · [100 N movement](Views/Onshape%20Displacement.jpg) · [100 N stress](Views/Onshape%20Stress.jpg)

The independent component analysis is in [Component results](Analysis/Component%20results.csv). All fields are in mm, N and MPa. The NPZ archives store coordinates p, tetrahedra t, boundary triangles b, displacement vectors u, forces F, restraint flags fix and per-element von Mises stress vm. The STEP files in Analysis are inputs including rejected variants. Manufacture only from Parts after test and fit review.

* **Forks** use E = 1,600 MPa and Poisson ratio 0.36, a solid ASA approximation. Vertical displacement is restrained at the T8 flange seat. X and Y are restrained on the vertical rail attachment region. A 100 N downward load divides equally between the lower halves of the two pin bores. Compare front → frontW, back → rearFinal. The mirrored front uses the same local result. The intermediate backW contacted the rear stop in 40 sampled poses and was rejected. The solid case only evaluated closing the slot.
* **Carrier** uses E = 68,900 MPa and Poisson ratio 0.33. Four clamped regions at the carriage screws support the housing. Opposing loads on the two bearing bands are solved from the pin force and bending moment. The resultant is 100 N. The magnitude at each band exceeds 100 N due to the overhang. This test excludes the mandrel and uses different constraints from Onshape. Compare old → new.
* **Hub** uses the same elastic constants, a deliberately isolated 6.25 N·m rear couple using two 390.625 N forces 16 mm apart, and fixed front bolt patches. Actual rail faces, hot plate and preload redistribute load. The fine model moved about 0.323 mm. It warrants a physical slip and stiffness test. The model cannot predict actual bed movement.
* **Caps** use a separate 10 N handling load, with the recessed screw seat restrained. Compare base with one to see the effect of losing contact on one side. Neither result is an impact rating.

The local solver uses linear tetrahedra. Mesh size is a target maximum. The 99th and 99.9th percentiles are volume weighted. Local peaks at idealised clamps and sharp edges are mesh sensitive. Refining the rear fork from 2.1 to 1.55 mm changed maximum displacement by about 1.4%. This tests numerical sensitivity only. The model does not represent wall count, voids, layer bonding, creep, chamber conditions, fatigue or dynamic shocks. The assembly has no verified payload rating.

## Reproduce the estimates

The [mass ledger](Analysis/Mass%20estimate.csv) uses CAD volume and explicitly assumed bulk densities. The spring sheet is treated as steel and the printed bodies as solid. The magnet uses a [representative 3.8 g/cm³ ferrite sheet](https://en.magtech.com.tw/products_detail/61). Replace these estimates with measured component weights. [Volume examples](Analysis/Envelope%20loads.csv) include three materials and the stock cube for comparison. Use a slicer's filament mass for a real print.

[Static joint loads](Analysis/Joint%20loads.csv) use pin equilibrium at level and 360 headings each at 10°, 20° and 30°. Each contact transmits two components perpendicular to the sliding axis. No pin moment or slider friction is imposed. The carried mass uses a level CG rigidly attached to the frame, an approximation for the short sliding components. The print centroid is at half box height above the sheet. Negative vertical reactions require capture across a load reversal. The full-height cases at tilt deliberately test hypothetical loads. No claim is made that the print fits at tilt. The 25% comparison is an illustrative scenario. Actual usage remains unmeasured.

[Geometric scan](CAD/End%20stop%20travel.csv) · [Fork gaps](Analysis/Fork%20gap.csv) · [End contacts](CAD/Stop%20contact.csv)

For stand-alone finite element runs, install Python 3.12 with NumPy, SciPy, gmsh 4.15.2 and pyamg 5.4.1. From a scratch directory run `python "/path/to/Source/fea.py" rearFinal 1.55`. The model loads Analysis/rearFinal.step. The mesh archive is saved in the working directory. Regenerating CAD depends on the sibling Hybrid V2, Hybrid V4 and Y-frame sources on PYTHONPATH, the cached R2 geometry and the V4 CadQuery environment. Set WORK to the V2 work directory. Run build.py with fab, art, table and lift separately. Run scan_strength.py 1 for the sweep, gaps.py for distances, volumes.py for the mass inputs and load_cases.py for reactions. The STEP, DXF, STL, CSV and review files work independently.
