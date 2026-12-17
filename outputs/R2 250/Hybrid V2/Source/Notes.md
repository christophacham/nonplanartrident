# Hybrid V2 source

These scripts reproduce the files inside the R2 250 project. They read the existing project folders named MK1 comparison, T-frame, Four-wall truss arms, WAGO 413 and Inside bed cable cover. The separate STEP files, STL samples and viewer in the package can be opened without those folders. The code requires Python 3.12 with CadQuery 2.8, SciPy, NumPy, trimesh and python-fcl. VTK renders the optional still. Use the existing code in place, with a writable scratch directory in the WORK environment variable.

## Vendor data

From the linked supplier pages, put the STEP214 downloads into WORK using the filenames below. These are the references used in this study. The original files are also in the local .work-hybrid2 directory. No login, special data source or other models are needed to open the finished CAD.

- [Rail 7882-1](https://www.damencnc.com/en/hiwin-profile-rail-mgnr12r100hm-l-100mm-e1-e2-12-5mm/a7265) as rail.stp. SHA256 74a2fffd080f0afebde65c2713aa1e9b9e604c35aa353ab43e879641da981fd0.
- [Carriage 3455-1](https://www.damencnc.com/en/hiwin-carriage-mgn-narrow-type-mgn-12-c-z0-hm-short/a1947) as block.stp. SHA256 2f4b009e585d22cffbf8e4a055b3a750d5035687be24e272710ac26462dd4111.

The original guide and carriage must use these same reference axes. The track occupies local X −41.5 to +58.5. Its four mounting centers are at −29, −4, 21 and 46. The seat screws are X ±7.5 and Y ±10. Local Z zero is the sphere center, the rail mounting face is −25 and the block top is −12.

Run hybrid.py for the local interference study, export.py for the assembly exports, kit.py for fit parts and exploded STEP, bench.py for additional solid checks and clearance.py for the CSV sweep. The main source is hybrid.py and v1.py holds the comparison version. library.py loads the inherited geometry. The nominal role of each fastener is detailed in the parts list. The STEP files model cylinders for threaded joints.

Run mesh.py, then render.py for the still. The renderer uses Noto Sans from /usr/share/fonts/noto. For the viewer, copy the package manifests into WORK and run npm ci there. Run viewer.py from this folder. The resulting viewer bundles [Three.js](Three%20LICENSE) and all meshes for offline use.

The optional plate.py builds an intermediate layout in WORK/plate2. The delivered project was exported and test sliced using Bambu Studio 2.9.2.65 with arrangement and orientation disabled. The existing H2S project supplies machine and material settings. The prototype uses four walls, 30% gyroid, 0.16 mm layers and a 4 mm brim. Floating vertical shell detection was disabled for the final slice to avoid a concentric fill diagnostic on the trial plate. Check top, bottom and bridging layers in the slicer before using any project settings. No printer commands are required to regenerate the CAD.
