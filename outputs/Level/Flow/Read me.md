# V31 • Airflow results

This is a steady numerical comparison at identical pressure conditions. The simulation resolves the 12 passages inside one housing independently. The second housing rotates 180 degrees about vertical, reversing the order of its channels from front to rear.

| Model | Assumed pressure | Per housing | Weakest relative deficit | Up angle at the exit |
|---|---:|---:|---:|---:|
| V30 finer | 60 Pa | 10.86 L/s | 19.6% | +6.43 to +7.19° |
| V31 finer | 60 Pa | 10.13 L/s | 4.0% | −0.16 to −0.04° |
| V31 coarse | 30 Pa | 6.87 L/s | 3.7% | −0.18 to −0.05° |
| V31 coarse | 60 Pa | 10.36 L/s | 2.6% | −0.20 to −0.01° |
| V31 coarse | 120 Pa | 15.34 L/s | 3.9% | −0.20 to +0.01° |

The imbalance is one minus the ratio of minimum to maximum volume flow. The 60 Pa finer case predicts 0.825 to 0.860 L/s per slot and mean outward speeds of 6.74 to 6.96 m/s. The finer and coarser predictions for individual channels differed by up to 4.6%. Treat the predicted residual imbalance as approximate. Both grids support the improvement in distribution. The drop in total flow can matter if the real fan is pressure limited.

![Internal speed field](V31%20airflow.png)

## Limits and checks

The model uses the same OpenFOAM simpleFoam v1912 steady incompressible setup as V30, with k-omega SST wall functions, smooth walls, limited gradients, upwind convection, air density 1.2 kg/m³ and kinematic viscosity 0.000015 m²/s. All entrances have uniform total pressure. Each outlet sees zero gauge static pressure. The test pressures are assumptions. The fan curve, scroll velocity profile, leakage and print roughness remain unknown. Air outside the openings, collisions between the opposing jets and cooling on the actual print are outside this study. Exit angles are flux-weighted at the boundary. The remaining fraction of a degree is too small to rely on physically.

The meshes follow the V31 cross sections, including the taper, roof relief, rounded elbow and straight run. The two sizes have 8,448 and 18,720 cells per slot. All 48 mesh checks passed. The finer mesh volumes agree with the CAD air solids to within 0.04%. The four columns in vol2.log give channel, CAD volume in mm³, mesh volume in mm³ and percent difference. At 60 Pa the finer case ran 500 iterations. The largest volume flow change from iteration 400 to 500 was under 0.002%, with net inlet vs outlet flux discrepancy below 0.001% on each channel.

## Reproduction

The separate study archive contains V31 case data and scripts. Run python report.py and python compare.py with Python, NumPy and Matplotlib to reproduce the charts. The V30 slots CSV records the original baseline. To generate new OpenFOAM cases in a clean folder with the scripts, install SciPy and use these commands with the OpenFOAM environment active.

    python flow.py base 1 60 500
    python flow.py moderate .75 60 400
    python flow.py low .75 30 350
    python flow.py high .75 120 350
    for d in base/?? moderate/?? low/?? high/??; do
      checkMesh -case "$d" > "$d/meshcheck"
      simpleFoam -case "$d" > "$d/log"
    done

Run python verifyvoid.py with CadQuery 2.8 if checking the CAD volume too.
