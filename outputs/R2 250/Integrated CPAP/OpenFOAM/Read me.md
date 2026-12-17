# V9 CFD files

BR is the delivered shape. It contains a complete OpenFOAM v1912 case. The supplied binary results use 64-bit little-endian scalars and 32-bit labels. From this directory, `python summary.py BR` reads the 210-iteration velocity and pressure fields with NumPy and scipy. The solver uses kinematic pressure. The analysis converts to Pa at 1.2 kg/m³. The pressure sample is flux-weighted total pressure at an inlet cross-section 55 mm from the bend axis, relative to the ambient outlet. Rate is in L/min.

To rerun, copy BR to a new folder, retain 0, constant and system, and start simpleFoam from time 0. The initial condition is a mapped screening field. The two log segments show the original run and a continuation from the saved iteration 90 to iteration 210. The extra cases BS and BW retain the same postprocessing data for comparison. Use the parent design table to identify the candidate codes.

The Python generator and STL references describe the fluid region. Use `python real.py 0 110 Trial 210 R` with NumPy, scipy, trimesh and VTK to generate the same harness with a fresh uniform initial field. BB.npz contains the reference Bambu body mask and lower grid. The inlet transition, upper junction and merged seams are idealizations. The full ribbed hose is outside the scope of this head comparison.
