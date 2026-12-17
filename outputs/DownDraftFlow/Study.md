# DownDraft 4010 part cooling

**13 December 2026 · Trident 250 · diagnostic only**

The jets reach the print around the nozzle, with the weakest coverage toward the front. The two blowers deliver broadly similar flow, yet the jet footprints are off center. I would keep the housings and blowers and test a change to the internal guides first. The design goal would be to bring some air along the lower outside of the sock into the front arc of freshly deposited filament while preserving the existing tilt clearance. Aiming directly at the brass tip is unnecessary.

## What the maps show

![DownDraft CFD maps](DownDraft.png)

Each cross marks the peak static pressure on its half of the print surface, a proxy for where a jet presses on the surface. A pressure peak can coincide with slow local air as a jet turns. Colors show the magnitude of the three-dimensional velocity and arrows show the direction projected onto the slice. The rings are a consistent comparison region, not a pass threshold. Front is the orange cover side. Positive X runs to the right viewed from the front, positive Y toward the rear.

- At 60 Pa and zero tilt, the left and right pressure peaks are 8.0 and 7.3 mm from the nozzle axis on the finer mesh. The baseline mesh gives 9.7 and 7.9 mm. Air spreads back in toward the nozzle after impingement, and the hotend and sock deflect some of the jet.
- The left blower delivers about 8–10% more volume than the right under equal assumed pressure. At 16 mm on each side of the nozzle axis, the inward jets slope down roughly 33–36° in front view. This is the angle of the velocity vector weighted by squared inward speed over the jet section. It does not specify a vane angle.
- Mean speed 0.55 mm above the print in a ring of radius 2–4 mm is 3.0 m/s on the baseline mesh and 4.0 m/s on the finer mesh. The front sector averages 55–57% of the rear-left speed across those two meshes. The precise weakest sector shifts between front and front-right.
- At 30 Pa on the baseline mesh the ring mean falls to 2.1 m/s with a similar pattern. Raising the right edge 12° gives a front sector speed of 1.8 m/s versus 5.2 m/s at the rear-right. Raising the left edge 12° gives 3.1 m/s at the front and 4.6 m/s at the rear-left. Those two tilt cases are illustrative. They do not cover every orientation or verify nozzle clearance.
- A useful physical check would print the same small radial overhang test at two rotations with fixed blower settings and auxiliary cooling off. Check whether the front consistently curls or sags more. The model alone cannot predict heat removal or print quality.

## Setup and confidence

I checked the [Onshape assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/808ec09c92474f1ed2ef4701) for the nonplanar V12 DownDraft and 4010 fans. The local conversion print list identifies the V11 left, V12 internal-vane right and cone-trimmed cover. I used those project STLs with the project's nozzle coordinate transforms and nozzle and silicone sock contours from the DownDraft STEP. The solver ran locally. The component check was by assembly name and print list, without a fresh mesh export of the workspace. No CAD was changed.

OpenFOAM v1912 simpleFoam, steady incompressible k–ω SST, first-order upwind advection, 1.2 kg/m³ air density and 1.5 × 10⁻⁵ m²/s kinematic viscosity. Equal ideal total pressure was prescribed at each 4010 discharge. Open sides and the exposed top were at ambient total pressure. The solid walls and print surface use no slip. The model includes the three internal passages on each side and the external air down to a continuous print surface. The nozzle bore and the interior of the sock at the heater were treated as closed. Case names Exact and Base designate the finer and baseline meshes. Neither gives exact physical speeds.

The nozzle center has a 0.20 mm vertical gap. The lateral domain spans 80 by 63 mm. For tilt, the surface slopes about the Y axis near the nozzle and levels out beyond ±6 mm in height at the domain edges. Ring locations use distance along the surface with a vertical offset of 0.55 mm. Each sector spans 45° with equal-area sampling. The pressure marks use the first cell above the surface within a 22 mm radius. The narrow under-tip gap is underresolved. No conclusion relies on airflow through that gap.

The five meshes passed checkMesh. All were initialized from exploratory flow fields and advanced for 160 further iterations with the final geometry. Net boundary imbalance stayed below 0.002% of combined inlet volume flow at the last iteration. Ring mean speed changed by less than 0.5% over the final 40 iterations. The two flat meshes differ by about 32% in mean speed, so the results support directional comparisons only. Stair-stepped walls, ideal inlet profiles, turbulence modeling and the unknown fan operating points all affect this estimate. The model excludes impeller swirl, motion, the toolhead heatsink fan, the auxiliary fans, a deposited bead and thermal transport.

## Saved data

[Airflow.csv](Airflow.csv) contains all five cases. All sector speeds are in m/s. Pressure is relative to ambient. Simulation.zip includes OpenFOAM inputs, initialized fields, solver logs, the final fields, mesh files and postprocessing scripts. Open a case's .foam file in ParaView and choose iteration 160. The pressure field in OpenFOAM is kinematic, so multiply by 1.2 for Pa. From the unpacked folder, use Python with NumPy, SciPy and Matplotlib to run data.py and report.py against the included fields. The optional mesh generator also uses VTK, trimesh and the original project STL paths.
