# Rebuilding the V8 delta

Run `bash rebuild.sh` in this folder, in a working copy. The CAD scripts use Python 3.12, CadQuery 2.8, NumPy and trimesh. The imported board and ribbed hose BREP references are supplied. The STEP pair and test meshes are written to a sibling Regenerated folder. Rebuilding does not edit Onshape. To regenerate the ribbed hose from the path instead of using the verified reference, run `python lo2.py` first. The final ribbed assembly uses the rounded lower biarc, 0.08 mm shorter than the initial cubic path used during optimization.

The clearance scripts are provided for inspection and depend on the original project meshes and caches. The optimized hose and cable control points are included in the separate simulation archive. The standalone HTML viewer contains the sampled curves. The original fit-check meshes in the project include supplier and earlier toolhead references. The archived SHT36 placement model is simplified.
