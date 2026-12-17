TRIDENT 250  /  12 DEC 2026     CALCULATION FILES
Review 05 Trident simulation results.pdf in Onshape first. V22 stores the native Onshape inputs.
Never drive the printer with these study coordinates. No operating limit is assigned.

Statics.csv gives worst static reactions over direction for each listed tilt. Rear corner means
x = y = 100 mm. Front corner means x = 100, y = -100. Cable case assumes 3 N up at (0,115,34).
Magnet model.csv contains ideal-sphere estimates only. The 30 degree corner file lists each
heading. The 80 and 60 columns stand for the two bar lengths. No hot strength has been measured.
Circular motion.csv uses the mass and inertia model in forces.py. It prescribes tilt, varying
the direction of the low side. Acceleration is the largest acceleration of the modelled mass points.
A negative margin means an assumed pair of rod contacts can no longer be maintained. A positive
margin does not establish safety. No integrated toolpath collision or mechanical fall stop.
sweep/ contains the sampled clearance results at a fixed 100 mm drop.

FE0 = front left, FE1 = front right, FE2 = rear. The number after the underscore is nominal
maximum tetrahedron edge size in mm. 30 N down shared over two 10 mm seat patches. Reading is
force-weighted vertical displacement at the patches. Do not use peak stress to assign strength:
point peaks at mounting details are mesh sensitive. The rear was checked at 4, 2.7 and 2 mm.
The 30 N native study uses the actual rear shape and a separate rigidly bonded loading shoe.
The material values are assumptions. Measure real behaviour with a constrained dummy load.

Source scripts require Python 3.12 and project geometry.py on PYTHONPATH in
RatCurve rebuild/Trident 250 - Articulated mounts 30deg. The CAD and video regeneration scripts
also require the local v21.step copy, the RatCurve reference STEP and Onshape mesh exports.
Use the supplied project folder for reruns. commands from outputs/Study
 python field.py
 python forces.py
 python fe.py 0 2.7
 python fe.py 1 2.7
 python fe.py 2 2.0
 python collisions.py
The original printer tab is unchanged. No part design revision is included here.
