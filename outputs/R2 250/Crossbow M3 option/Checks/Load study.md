# 39C load study

A linear solid model of the printed slider holds the two guide insert seats fixed and applies a 3 N spring pull, a 5 N pad load and a transverse screw contact load at Z 85 mm. The screw moment is transferred to two axial bands of the nose insert seat. No load-bearing credit is given to the lower guide. Assumed effective modulus is 1,200 MPa and Poisson ratio 0.35.

| Trial lever force | Peak slider movement | Peak insert-seat movement | Peak equivalent stress |
|---|---|---|---|
| 0 N | 0.146 mm | 0.028 mm | 3.63 MPa |
| 10 N | 0.243 mm | 0.147 mm | 6.95 MPa |
| 20 N | 0.352 mm | 0.266 mm | 13.90 MPa |

These are fine-mesh estimates. At 10 N the coarse mesh gave 0.139 mm at the seat. Loads are illustrative. This is not a proof rating or a contact simulation. It omits thread wear, insert pullout, print anisotropy, hot creep and clearance in the printed bushings. Inspect the lever, measure actual force and confirm return before powered use.

For reproduction, run elastic.py from this directory with arguments loaded 1.05 or loaded 0.83. Dependencies are Gmsh, NumPy, SciPy, scikit-fem and PyAMG.
