# Rebuilding the BLDC hex deck

Run `python rebuild.py` in a copy of this directory with CadQuery 2.8.0 and NumPy available. It writes intermediate BREP solids here and generates the STEP and ten STL files in a local `results` directory. Rerunning replaces those generated files. The script also checks seam hardware, retained equipment features, part intersections and STEP import.

- `together.brep` contains the integrated blank with the original equipment mounts. The separate tie holders have already been removed.
- `parms.py` defines joint positions and section names. Dimensions are in millimetres.
- `lattice.json` stores the selected cell centres and passages. Each passage records centre X, centre Y, path angle in degrees and the indices of its two cells. The locations are fixed for this deck. Changes to cell size, mounts or seam placement require a fresh clearance check.
- `pod.py` defines the integrated BLDC posts, pilot holes, open ribs, local seam route, support clearances and equipment seats. `podtest.py` cuts a full-size test piece from section 01. `fitprobe.py` verifies each new bore.
- `models.py` defines the lap sections, insert pads, screw seats, hex recesses, ramp profiles and tunnels. The local XY plane is the bed with the electronics face up. The STEP export rotates and places the four solids in printer coordinates.
- `testtile.py` and `coupon.py` make the seven-cell test tile and joint samples.
- After rebuilding, run `python meshcheck.py` here to inspect the curved strap intersections. This optional check also needs trimesh, manifold3d, shapely and mapbox-earcut. The 3.6 × 1.4 mm case is the design check. The larger simulated profile is a clearance probe.

The source generates geometry. If the design changes, update and re-slice the Bambu Studio plates separately. The supplied projects, routing map and estimates correspond to the original geometry in this kit.
