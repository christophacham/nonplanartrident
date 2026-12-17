# Geometry rebuild

Use Python 3.12 with CadQuery 2.8, NumPy, scipy, trimesh and shapely. Run `python make.py` from this directory in a working copy. The script builds the two sides, splits the inlet and reopens the resulting STEP to check for four valid solids. The shipped H2S orientations are separate. BREP intermediates are in toolhead coordinates, and the STEP uses Trident assembly coordinates.

In refine.py, R is the selected outlet. The first seven fields of the R tuple set the exit X and Z centers, slot width and depth, and the Y centers at the mouth and next two stations. The following angle sets the opening plane, measured from the horizontal. The remaining field identifies a screening variant with a guide. The final model uses an open passage. Change the outside profiles in body2.py with the inside profiles, then verify wall thickness, fit and airflow again. Mount datums are in mounts.py. The rear hook and bridge are in crown.py. The seam is defined by the split parameters passed from make.py.

The files record the solid geometry only. Editing a local script does not automatically update an Onshape import. The live head and printer in the integrated workspace both reference Part Studio 35.
