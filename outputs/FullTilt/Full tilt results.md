# Trident 250 • Solid print at full tilt

**Both payloads fail the 0–30° all-direction requirement.** The print intersects Z hardware, a front contact opens and the projected deflection of the current printed support is excessive. These are independent findings. Keep these cases virtual. The screws, toolhead and a 200 mm block cannot occupy the calculated positions together.

## Inspect it in Onshape

The original full printer remains [02 Nonplanar](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/24a1ef85684aeb0fec443e3a/e/808ec09c92474f1ed2ef4701). In 05 Simulation, V24 preserves the new structural cases with the previous solver. V25 includes the solid print and optional clearance checks.

* Double-click **Tilt** in [09 Solid block](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/24a1ef85684aeb0fec443e3a/e/d388d6cf867d12e1ff378936). The saved 36 kg case shows 254 mm square × 200 mm, tilt 30°, low side 340°, mid travel. The red warning is intentional. The block is a visual envelope. The feature calculates its mass from the final payload and height, independent of Onshape material properties.
* At 30°, enter **30.5** for the low-side heading to see the worst front-left lift. Use **90** for the largest rear reaction, **340** for the front-right screw collision. X points right and Y rearward. The nozzle option locates the top centre at the estimated nozzle height, ignoring the manual offset. It does not test the whole head. The slider loads and warnings use gravity and an editable constant 1.05 N pull per ball. The original 01 Bed motion keeps the solid disabled.
* The [18 kg test](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/24a1ef85684aeb0fec443e3a/e/6db602896dc8d7c6edb778f7) and [36 kg test](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/24a1ef85684aeb0fec443e3a/e/dc074f7a1f5948a61d18bf8d) use the peak rear reaction from 90°. In Simulation, enable Show results, select Displacement (mm), leave deformation off and hover at the centre of the small loading shoe. These are real linear static fixture solves. The load history, moving contact and stroke calculations were computed separately.

## Loads and growth

Each final mass applies at 200 mm. The centred uniform block grows from the plate, so mass scales with height and its centre of mass rises at half that rate. Bed mass is an estimated 2 kg, centre 41 mm above the ball plane. The print surface sits 45.7 mm above the same plane. Support centres in mm are (−120, −85), (+120, −85) and (0, +120). Gravity is 9.81 m/s². There is no safety factor hidden in the figures.

| Full-height case | Total moving mass | Peak rear compression | Worst front pull required before magnets | First 30° static lift with hot pull | Rear displacement at peak from local model |
|---|---:|---:|---:|---:|---:|
| 18 kg payload | 20 kg | 156.1 N | 16.5 N | 145 mm | 9.52 mm |
| 36 kg payload | 38 kg | 301.7 N | 36.6 N | 133 mm | 18.40 mm |
| 18 kg total | 18 kg | 139.9 N | 14.3 N | 147 mm | 8.53 mm |
| 36 kg total | 36 kg | 285.6 N | 34.3 N | 134 mm | 17.42 mm |
| 254 mm PETG | 18.39 kg | 143.0 N | 14.7 N | 147 mm | 8.72 mm |
| Doubled PETG and bed | 36.77 kg | 286.0 N | 29.5 N | 144 mm | 17.45 mm |
| 250 mm PETG | 17.88 kg | 138.9 N | 14.2 N | 148 mm | 8.47 mm |

The fully dense **254 mm** square payloads alone weigh 16.39 kg for [PETG at 1.27 g/cm³](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf#page=2), 13.81 kg for [ASA at 1.07](https://blog.prusa3d.com/asa-prusament-is-here-learn-everything-about-the-successor-to-abs_30636/) and 13.42 kg for [ABS at 1.04](https://shop.polymaker.com/products/polylite-abs/). These are example unfilled grades. The 18 and 36 kg payloads are imposed test masses. Gravity alone also demands 88.3 and 176.6 N of downhill resistance at the print-to-sheet and sheet-to-bed interfaces at 30°. This does not establish that either interface can carry it.

The ideal 80 × 10 × 3 mm magnet model gives about 1.07 N at the most demanding front pose with a 2.90 mm gap at 70 °C. It leaves 15.47 and 35.50 N unsupported. The first static failures at full height with this model occur at 24.75° and 23.75° on the 0.25° grid. The growth thresholds isolate ball lift. The hardware can collide earlier. No hot pull, material strength or fatigue life was measured.

## What fails during motion

At 30° a 24-second orbit needs about 19.25 mm/s peak lift speed. The worst two-rod contact margins for 18 and 36 kg are −15.63 and −35.82 N respectively. At 8 seconds per turn the figures are 57.75 mm/s and −16.96 / −38.42 N. At 4 seconds the larger load reaches 305.3 N compression and a 47.2 N retention shortfall. Rocking out and back over 8 seconds gives −16.10 / −36.74 N. These are required reactions for hypothetical motion continued through contact loss or interference. The model cannot predict subsequent impact. Slower motion cannot remove the static failure.

For each moving case, a rigid box and bed use eight equal masses each at two-point Gauss positions, matching the first and second mass moments. Six equilibrium equations include translation and rotation, resolving each support into vertical and cross-slide loads. The slide direction is frictionless. Each contact margin is vertical reaction plus magnetic pull minus the absolute cross-slide load multiplied by √31.25 / 5 for the two rods. A negative result requires a tensile contact. A three-point gravity projection checks the zero-inertia solution. Circular and cosine out-and-back paths use 720 time steps per cycle with the central ball-plane datum fixed. No actuator torque, power-loss backdrive, cable drag, shock, sticking or lift synchronization is modelled.

## Can the block fit?

A point on the **front-right screw axis** lies at (+117.47, −115.24, +100) mm in print coordinates at tilt 30° and heading 340°. Both the 250 and 254 mm footprints contain this point. Over the entire available common Z shift the point spans 41.68 to 124.58 mm in study Z, inside the screw segment from −127.39 to 205.62 mm. Even a zero-diameter shaft would intersect. The Onshape block also highlights touching components in the study. The 30° block at 200 mm hits a screw or a selected fixed part at 65 of 72 sampled headings at mid travel. The other seven do not establish feasibility.

The block alone sweeps an axis-aligned bounding box about **475 × 470 mm** in plan. This is a union over poses before any clearances. Using the exported head datum, to reach the centre of every layer from 0 to 200 mm at all headings, each front lift would need at least **320 mm** travel. To reach all four corners at all poses that grows to about **499 mm**. These are ideal geometry values for this pivot geometry with a fixed nozzle Z. The front assemblies currently have about **196 mm** between modelled contacts. At 30° the full-height centre demand goes up to 49 mm below the front limit. Even level the exported model suggests about 192 mm before first contact. Confirm the nozzle datum and lower motor positions on the actual build.

The limits come from translating the V21 carriage meshes until first contact with motors, stops and selected frame parts, excluding intentional rail contact. Study Z ranges are −80.52 to +115.15 mm for the fronts and −102.04 to +115.15 for the rear. The nozzle datum of +156.75 mm combines the separate head export with the local nozzle rim. Clearance.csv covers block vs Ø8 mm screw cylinders and selected fixed parts with 1° tilt and 5° heading steps. It omits belts, full gantry movement, the actual print path, wiring and flex. The parked and printing positions differ. A positive column for one constraint does not establish that a pose works.

## Rear fixture and design implications

| Payload | Shoe force down | Onshape displacement at shoe | Max at free tip | Onshape local stress peak |
|---|---:|---:|---:|---:|
| 18 kg | 156.075 N | 10.62 mm | 21.63 mm | ~95 MPa |
| 36 kg | 301.749 N | 20.54 mm | 41.82 mm | ~184 MPa |

The mounting block and shoe are bonded steel in the [linear study](https://cad.onshape.com/help/Content/Assembly/simulation.htm). The separate local solve uses a solid isotropic ASA proxy, E = 1.8 GPa and Poisson ratio 0.35. Both use the same reference geometry with slightly different support and load patches. The magnitudes exceed credible small-displacement behaviour. Local peak stresses are sensitive to mesh, fillets and fixture assumptions. There is no reliable yield margin. Neither the magnitudes nor the deformation image predict the final shape of a cracked, hot or printed arm. The real rods and tray may stiffen it, while layers, fasteners, heat and creep may weaken it. Even level, the local rear model gives 1.70 / 3.23 mm at full load.

**Redesign in this order.** Move the Z hardware outside the print sweep and establish adequate vertical stroke. Shorten the load path with a deep, gusseted metal support. Keep the radial degree of freedom with a captured, articulating slide capable of carrying load in both directions and independent fall protection. Magnets can supply preload. Recheck the print sheet retention, nozzle, actual Z motor and lead-screw ratings, holding brake, and complete hot assembly. Treat all loads above as baseline demands before margins. Do not try either load on the current machine. Validate a redesign on a guarded, independently supported fixture before any powered trial.

## Reproducing the results

Growth.csv uses 1 mm height increments and 0.5° heading steps at 30°. Support.csv samples each mount at the listed tilts. At30.csv contains individual headings and loads. Motion.csv gives each path at 4, 8 and 24 seconds. A negative vertical force means hold-down required. Displacements after lift are only mathematical extrapolations. FE0, FE1 and FE2 are the two fronts and rear. They store 30 N linear responses on 2 mm nominal tetrahedral meshes at 23 slide positions. Each of two 10 mm seat patches carries 15 N. Local interpolation uses the actual signed reaction and slide position at the same pose. The p999 field is a volume-weighted 99.9th percentile of von Mises stress.

Run in outputs/FullTilt under the original project with Python 3.12, the same CAD environment as the preceding study and the original CAD exports. Use the three seat.py commands first to regenerate the mesh tables, then load_cases.py and limits.py. For the interference checks run stops.py and envelope.py. The ZIP includes the numeric input tables and dependencies for the motion calculations. For a standalone rerun of load_cases.py and limits.py in the extracted folder use PYTHONPATH=. with CadQuery, NumPy and SciPy installed. The clearance and mesh scripts need the original workspace geometry. No file here is a machine command.
