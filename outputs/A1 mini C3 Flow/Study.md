# A1 mini purple C3 part cooling

**18 December 2026 · Bambu Lab A1 mini · diagnostic only**

> **Known error, to be re-run:** the 5015 in these runs sits 6.0 mm too low. It came from the *Clearance cones parts* studio, where its screw ears are at Z 306.0 and 344.2 mm. The C3 v3's M3 holes are at Z 312.0 and 350.2 mm. With the blower too low, its mouth reaches 6 mm too far into the C3 socket, which likely also causes the front-left "mouth overhang" described below. Fan flow and speeds will change. The jet direction is set by the slot lips and should not: the C3 v3 aims its jets at the nozzle tip area, not straight down in front of the nozzle.

Without the stock silicone sock, the C3's three jets converge just under the nozzle. At the A1 mini's normal 80% PLA fan setting, the air 0.55 mm above the print, 2–4 mm from the nozzle, moves at about 4 m/s on average. That is in the same range as the Trident DownDraft study (3.0–4.0 m/s at 60 Pa), though the two models differ. With the stock sock fitted where the CAD places it, the sock sits inside the C3's slot exits. Fan flow then drops from about 41 to 21–26 L/min, and the jets run down the outside of the sock and land about 8 mm out. The ring speed falls to 2.4–3.3 m/s. The reference sock overlaps the C3 in CAD, so it would not fit as drawn. Run the C3 without that sock, or give it a sock that clears the slot lips.

## What the maps show

![C3 airflow maps](C3%20airflow%20maps%2080pct%20fine.png)

Top row: speed of the iteration-averaged velocity 0.55 mm above the print. Arrows show direction and the dashed rings are at 2, 4 and 8 mm. The red cross marks the highest pressure on the print surface within 22 mm. Middle and bottom rows: speed in vertical sections through the nozzle. Front is −Y, the extruder cover side, where the 5015 sits. +X is to the right seen from the front.

- **Bare C3, 80% fan, fine mesh.** The 5015 delivers 40.5 L/min at 84 Pa. Both side lobes and the front duct throw jets that meet just under the tip. The two side jets reach the print about 3 mm either side of the nozzle. Mean speed in the 2–4 mm ring is 4.0 m/s, swinging between 2.8 and 4.9 m/s as the jets wander. The rear-left (5.5 m/s) and rear (5.0 m/s) sectors are strongest, and the other six sit at 3.4–3.7 m/s. The front jet moves most: averaged as a vector, the front sector shows only 1.6 m/s even though the air there moves at 3.4 m/s on average.
- **C3 with the stock sock, 80% fan, fine mesh.** Fan flow drops to 25.7 L/min, and the fan pressure rises to 109 Pa because the sock obstructs the slots. The jets follow the sock walls down and spread outward. The pressure peak moves from about 8 mm out to 8 mm out on the opposite side, and there is a calm pocket at the tip. Ring mean is 3.3 m/s (2.7–3.8), with the rear and rear-left sectors weakest at 2.3–2.5 m/s.
- **100% fan (overhangs and bridges in Bambu Studio), base mesh.** The bare C3 rises to 51.3 L/min and a 5.5 m/s ring mean, about 21% over the same mesh at 80%. With the sock, flow only reaches 26.8 L/min and the ring mean 3.1 m/s. The sock limits flow at both settings.
- **Front-left mouth overhang.** The 5015 discharge mouth overhangs the C3 inlet socket by about 1.5 mm at its front-left corner, leaving roughly 4 mm² of the 230 mm² mouth outside the duct. The flow across the planes around that corner is net inward, by 0.1–2 L/min, so the gap does not drain the duct measurably. It is a fit detail worth closing in the next revision.

![Ring speed history](C3%20ring%20speed%20history.png)

## Fan settings used

Bambu Studio's A1 mini profiles (`@BBL A1M`) set the part fan as follows:

- **PLA (Bambu PLA Basic, Generic PLA):** off on the first layer, then 60% for layers of 80 s or longer. It rises linearly to 80% at 6 s (8 s for Generic PLA), and goes to 100% on overhangs over 50% and on bridges. The fan never stops between layers.
- **PETG Basic:** off for the first 3 layers, 30–50%, and 50% on overhangs.

The fan is the Sunon MF50152VX-1L01C-Q99: a 24 V 5015 blower rated at 6000 rpm, 4.8 CFM (136 L/min) free air and 1.95 W. No static pressure figure is published for it. The model assumes 230 Pa, close to the 12 V MF50151VX at the same speed (241 Pa), and a straight-line fan curve between the two end points. Speed is taken as proportional to duty, so flow scales with duty and pressure with duty squared: 80% gives 109 L/min free air and 147 Pa shut-off. On the A1 mini port, 80% of 24 V averages 19.2 V and 60% averages 14.4 V. The blue PWM wire left open runs a Sunon at full speed, so the printer controls it by switching the supply.

## Mesh and convergence

| Case | Fan flow | Ring 2–4 mm mean (range) |
|---|---|---|
| Bare 80%, fine (4.42 M cells) | 40.5 L/min | 4.0 m/s (2.8–4.9) |
| Bare 80%, base (1.62 M cells) | 41.3 L/min | 4.6 m/s (4.0–5.1) |
| Sock 80%, fine (4.32 M cells) | 25.7 L/min | 3.3 m/s (2.7–3.8) |
| Sock 80%, base (1.58 M cells) | 21.3 L/min | 2.4 m/s (2.0–2.9) |
| Bare 100%, base | 51.3 L/min | 5.5 m/s (5.2–5.9) |
| Sock 100%, base | 26.8 L/min | 3.1 m/s (2.8–3.8) |

Fan flow changed less than 0.4% over the last 100 iterations in every case, and inlet and outlet flow balance to within 0.11%. The flow near the nozzle does not settle to one steady state, because the jets swing back and forth. The values above therefore average the speed every 2 iterations over iterations 200–500 (80%) or 100–300 (100%), and the maps show the averaged velocity. The fine sock case was still drifting upward at the end, so read its 3.3 m/s as uncertain.

The two meshes differ by 15% (bare) and 25% (sock) in ring speed. The sock result depends more on cell size, because how much of the slot the overlapping sock blocks changes with it. The comparisons that hold on both meshes are these: bare beats sock, the rear-left sector of the bare C3 is strongest, and more fan duty gives proportionally more flow. Absolute speeds are approximate.

## Setup

**Geometry.** From the Onshape document *Bambu Lab A1 mini – Printer with installed hotend*, part studio *A1 mini – Clearance cones parts*, exported as STL on 17 December 2026:
- the Purple C3 v3 and its 5015 housing
- the stock hotend group moved −120 mm in X: nozzle, heater, nozzle holder, hotend holder, heatsink, rubber piece, clip, toolhead block, hotend fan housing, extruder module and front cover
- the stock silicone sock, for the sock case

Everything is placed relative to the nozzle tip (Onshape X 30.624, Y 99.799, Z 263.2 mm). The C3 part-studio tab holds an older C3, so it was not used. No CAD was changed.

**Domain.** 94 × 96 mm across and 38.4 mm tall. The print surface is a flat no-slip wall 0.2 mm below the tip, and the sides and top are open at ambient total pressure. The tip region uses 0.2 mm cells, the shroud 0.4 mm and the far field up to 1.6 mm, with 0.1 mm cells near the print. Cells are fluid or solid by volume fraction on a 0.1 mm voxel grid. Where a coarse cell face would let air through a thin wall, the more solid cell was closed: about 17,000 faces, mostly on the C3's 1.2–1.6 mm skin. Sections were checked against the CAD outline.

**Fan.** The 5015 body is a solid block above its discharge plane, 35.56 mm above the tip. The inlet is the mouth opening (213 mm² on the mesh) with OpenFOAM's `fanPressure` condition on the curve above, so the operating point comes from the duct's resistance.

The C3 tray is open-topped, and its outlet socket is larger than the mouth. In the CAD, a gap of about 1.2 mm runs up the front of the blower to the tray rim, roughly 50 mm higher. The domain ends 3 mm above the mouth, which would turn that gap into a short vent, so the tray is treated as sealed above the mouth plane (blower seated in the tray).

**Solver.** OpenFOAM v1912 `simpleFoam` (official `openfoamplus/of_v1912_centos73` image), steady incompressible k–ω SST, linear-upwind velocity, SIMPLE with relaxation 0.2 (p) and 0.5 (U, k, ω). Air density 1.2 kg/m³, kinematic viscosity 1.5 × 10⁻⁵ m²/s. All meshes passed checkMesh. The model leaves out impeller swirl, toolhead motion, the hotend fan, heat transfer, deposited plastic and any tilt of the print. It predicts airflow only, not cooling or print quality.

## Saved data

- [Airflow.csv](Airflow.csv) has all six cases. Speeds are in m/s and pressures in Pa relative to ambient. The `speed_*` columns average the speed over the probe history, while `mean_velocity_*` is the speed of the averaged velocity, which is lower where the jets swing.
- `Simulation inputs.zip` contains each case's `system/`, `0/`, `constant/` (fan curve and models, no mesh), solver logs, metrics and probe histories. It also has the scripts (`gen.py` mesher, `analyze.py`, `report.py`, `setfo.py`, `foam.sh`, `lane4.sh`) and the STL export.

**To re-run** with Python 3.12 from `cad-python-packages.txt` and podman:

```
python gen.py CASE {bare|sock} DUTY {fine|base}
python setfo.py CASE END AVGSTART
./foam.sh CASE 'decomposePar -force -latestTime && mpirun --allow-run-as-root -np 10 simpleFoam -parallel; reconstructPar -latestTime'
python analyze.py CASE
```

The 100% cases started from the base 80% result. Their starting fields are not in the archive, because they are the base 80% final fields. Copy `U p k omega nut` from that run's last time into `0/`.
