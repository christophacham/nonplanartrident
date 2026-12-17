# OpenFOAM v1912 cases

These files preserve the solved head and tube fields. The head fields use OpenFOAM binary doubles, little endian, with 32-bit labels. Each runs subfolder has the final U, p and phi, a compressed map of the grid or tube parameters, initial fields and solver controls. Mesh inputs and logs are included. Pressure p is kinematic. Multiply by 1.2 kg/m³ for Pa.

In a working copy using Python with NumPy, SciPy, trimesh and VTK, run the commands below in this folder to reconstruct each mesh and case. Use an environment with OpenFOAM v1912 available. The saved solve.sh is for the Debian package in a container with the working folder mounted at /cfd. Otherwise use checkMesh and simpleFoam in each generated case. Cases were solved to 210 iterations for the head. The three flow inputs are in L/min. Q110 is the additional larger-domain check.

```sh
python gen.py 0 60 Q60 210
python gen.py 0 110 M110 210
python gen.py 0 160 Q160 210
python gen_original.py 0 110 Q110 210
python pipe.py smooth110 110 0 10
python pipe.py w60 60 .25 10
python pipe.py w110 110 .25 10
python pipe.py w160 160 .25 10
python pipe.py rib110 110 .55 10
python pipe.py finepipe 110 .25 16
```

Run the head generators before the pipe generators. The pipe generator reuses M110 settings. For pipe cases, copy the matching runs/CASE/system/controlDict to CASE/system/controlDict to use the final iteration counts of 600 or 420 for finepipe. The original pipe jobs first wrote to iteration 210 and then resumed. The raw logs cover both phases. After solving, run `python summary.py Q60 M110 Q160 Q110` and `python pipe_read.py`. For plotting from the available fields, the files ending in plot.npz contain the interpolated velocities and magnitudes from −16 to +16 mm in steps of 0.1 mm at 0.55 mm above the bed.

The travel arrays in motion496.npz and bundled.npz are separate geometric results. The small rigid clearance screen and cable guide candidates do not establish full continuous or powered travel. The earlier clearance logs containing smooth hose references document the design iterations. The final hose uses the same upper centerline with genuine rounded ribs and a revised lower curve.
