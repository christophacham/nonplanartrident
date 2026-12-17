# Local rebuild

The shape scripts use CadQuery, NumPy, SciPy and trimesh. For an isolated rebuild in a scratch copy of this folder, run the following from the shape directory.

```sh
python make.py A B C D E F G H I J
python mount.py F I J
python deliver.py F
python wetted.py F
```

Substitute I or J for F on the last two lines for the alternatives. The fork air geometry here comes from the shared receiver study. The outlet and mount scripts use no downloaded components. The saved neutral files are in millimetres. The generator puts the nozzle tip at the origin. Printed shells contain two pilot holes per side. The separate insert reference oversizes the pilot to represent a seated heat-set insert.

For OpenFOAM reruns, extract the individual case archives into their own directories and follow the note in each archive. The input meshes in these archives are complete. The manifold is a separate case. The V9, F and J branches each have independent test domains. The pressure comparison archives start with fields scaled from the 110 L/min test at iteration 80. U scales with the ratio of target flow to 110 L/min, p and k with the squared ratio, and ω and turbulent viscosity with the ratio.

Rebuilding every original mesh or reproducing the motion study depends on geometry from the full local Trident project. Keep this project layout and copy this folder into the project root as a new working folder before using `run/gen.py`, `shape/sweep.py` or `shape/audit.py`. The historical duct and hotend paths are `.working-integral` and `.working-dd15/hot18/heatcore`. The assembly mesh checks read `.alps-lift` and `.alps-mech`. Run the case and report scripts in their own directories. The complete original work directory is `.alps-cooling`. The solver needs an active OpenFOAM v1912 environment. The generated CSV and plot scripts rely on the folder names used in that study.
