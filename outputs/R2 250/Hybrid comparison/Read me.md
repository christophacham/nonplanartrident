# Trident R2 250 · Magnetic lift and captive hybrid

[Compare both lifts in 3D](Compare%20lifts.html) · [Side-by-side STEP](Side%20by%20side%20-%2015%20deg.step) · [Existing Onshape lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c)

The left lift uses the current magnetic seats. The right lift puts a bolted spherical socket on a sliding block at each of the same three centers. The metal shafts pass through the block, and a removable bridge retains them at the tip. The hybrid keeps the plate height, 270 and 210 mm T-frame, stock plate mounting pattern, MGN9H and T8 interfaces, both terminal holders and the rear cable arrangement. The arm noses, studs and guides change.

![Comparison of the assembled front left arm and the same arm in section](Current%20and%20hybrid.png)

## Inspect the geometry

Open **Compare lifts.html** in a modern browser with WebGL 2. It is self-contained. The views share camera and tilt controls. **Cutaway** sections the selected arm along the guide axis and leaves the stud intact. **Whole bed** shows the underside. Turn the bed to **30° diagonal** and compare how far the blocks move in the three arm views. The viewer omits the long cover, bay tails and flexible loop to make the mechanism visible.

The comparison STEP has 430 solids in two groups, both at 15° toward 330° with zero center lift. A is in printer coordinates. B sits 470 mm to the right. Separate CAD files keep B in printer coordinates.

- [Hybrid at the saved pose](Hybrid%20lift%20-%2015%20deg.step) and [hybrid at level](Hybrid%20lift%20-%20level.step) each contain 224 solids.
- [Front left assembly at level](Hybrid%20front%20left%20-%20level.step) contains the 39 parts of the proposed test station, including the spherical stud and existing drive interfaces.
- A is reconstructed from the project’s [four-wall lift](../Four-wall%20truss%20arms/Read%20me.md), [tilting frame](../T-frame/Read%20me.md), [inside cover](../Inside%20bed%20cable%20cover/Read%20me.md) and [WAGO option](../WAGO%20413/Read%20me.md). The two extended rear block screws and cable route are modeled references. The original assembly and Onshape Main are unchanged.

## New joint per arm

| Component | CAD assumption |
|---|---|
| Arm | Existing rail and screw mounting end with a new integral support deck. The old magnetic arm requires replacement. |
| Radial guides | Two Ø6 × 80 mm shafts on 17.2 mm centers. Their axes sit 12.1 mm below the ball center. |
| Slide | One 24 mm long block around a pair of plain bushes. The 70 mm gap between stop faces gives 46 mm of movement. |
| Ball stud | Ø16 mm sphere, Ø5.6 mm neck, Ø10 mm shoulder with wrench flats and M5 end. Ball center is 25 mm below the 2020 underside. |
| Socket | Two halves with Ø16.12 mm spherical cavity, a flared opening above the equator and four M2.5 × 10 screw references. The upper opening is smaller than the ball at its throat. |
| Tip | Removable bridge, two M3 × 16 screws and two insert references. |

For the first bench sample I would concentrate on the front left arm. The upper socket half can pass over the narrow end of the stud before the stud is installed. Close the socket around the ball, check free swivel and backlash, and check both shaft fits before adding the stop bridge. Verify access to the wrench flats and the four recessed screws with the actual T-frame. The CAD uses ideal plain cylinders for threads and shows clearance between the bush and its pocket. A real design needs bush retention, specified fits and a tolerance or preload strategy. Two parallel shafts can bind if their centers or alignment differ. No strength rating or part procurement is implied by the nominal sizes.

## Checks

[Travel.csv](Travel.csv) covers level and 360 headings at each whole degree from 1° through 30°. Positive values move inward. Each row gives station heights, slide displacements, clearance to the nearer stop and intersection flags for the named pairs. [Sample gaps.csv](Sample%20gaps.csv) gives mesh separations for 651 station samples. All linear dimensions are mm.

| Station | Most outward | Most inward | Smallest stop gap |
|---|---:|---:|---:|
| Front left | 8.28 | 27.99 | 3.51 |
| Front right | 8.28 | 27.99 | 3.51 |
| Rear | 11.39 | 27.46 | 3.11 |

At zero center lift the sampled motion produced no mesh contacts between the new arm or slide and the rigid bed group or side ducts, or between the studs and guide assemblies. The radial equations are unchanged. The hybrid had no new solid overlaps above 0.0001 mm³ in the bed assembly at level, 15° toward 330°, or 30° toward 45° and 330°. The local study checked the moving block at its two stops and the stud against the socket at three tilt angles and 24 headings. All four STEP exports reopened as valid CAD.

**Prototype for cold fit checks only.** A positive geometric restraint does not establish pull-out strength, reliable motion, acceptable friction, printed-part creep or thermal durability. Keep an independent support under any test load. Check loaded deflection, bush alignment, stop retention, cable forces and all head, frame and part clearances before considering powered operation. The earlier upper-travel restrictions still apply. The 30° setting is a geometry test.

## Regenerate in this project

Use the Source folder with Python 3.12, CadQuery 2.8, NumPy, SciPy, trimesh and python-fcl. Keep the adjacent original project folders and MK1 comparison solver in place. Set WORK to a scratch folder for cached solids and mesh data. Run export.py, clearance.py and bench.py to regenerate and check CAD. Run mesh.py followed by render.py for the preview, which uses VTK and the local Noto Sans fonts. For the viewer, install the pinned Node dependencies from Source/package-lock.json in WORK and run viewer.py. The sources use the [Voron R2 design](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) and Three.js. See [Voron license](Voron%20LICENSE) and [Three.js license](Source/Three%20LICENSE).
