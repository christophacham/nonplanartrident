# Trident R2 250 · Square-cut Y-frame

**Archived geometry.** [Use the revised forks and carrier](../Y-frame%20structural%20review/Read%20me.md) for the current models in Onshape Main.



16 December 2026 · Independent prototype in Onshape Main

[5A Frame](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/88f228a29b50e97f156ab6a0) · [5B Working lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d) · [5C Exploded](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6b0c94175e9e08b0afade9a) · [5D Pose source](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/bef31f38c049d4ca58d1b858) · [5E Guide](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/0d7e933951bf927b985cabbd)

[Cut guide and full-size templates](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf) · [Bill of materials](Frame%20and%20lift%20BOM.csv) · [Hub DXF](Parts/01%20Hub%206mm%20x1.dxf) · [Stop DXF](Parts/02%20Stop%203mm%20x6.dxf)

![Hub side of the frame](Views/Y-frame.png)

## Start with the paper layout

Use a fresh 500 mm length of HFS5-compatible 2020, with a 6 mm slot on each face. The two 155 mm front pieces and one 125 mm rear piece all end square. Dry-fit on page 4 of the PDF at 100% on A3 landscape, or print pages 5 and 6 on A4 portrait. Trim one sheet inside the overlap and align both crosshair targets and the centreline. Check the 100 mm reference line before use. The mounting centres should measure 240 mm across the front and 205 mm to the rear line. Use the plate as a fit check. No new plate holes are intended.

## Layout and hardware

Each arm starts 15 mm out from the hub centre. The front axes slope 35.311° to the front edge, with a 109.378° included angle. The shorter hub lug faces the rear. Fit one 6 mm aluminium joiner to the top slots, two M5 screws per arm. The plate alone cannot fix the longitudinal position of the bars in their slots. Use the template and verify the mounts before final tightening. Retain the V4 rail centre lines, bearings and pin heights. The top of the hub fasteners is nominally 10.75 mm below the heater underside in the central area.

The rail base is now the bottom face of each 2020. Compared with the V4 T-frame the bars sit 16 mm lower. The three 24 mm standoffs restore the original plate height. The 5A model intentionally shows the plate screws at installed height with the plate omitted. The two rear side screws retain their full-lift length for the cable stay. Use the complete 5B view for how these fasteners seat.

The side stops replace the stop posts on the V4 machined bridges. Two laser-cut plates on each arm, spaced 6 mm from the profile, catch the carrier pads. DXFs are 1:1 millimetres with closed contours. Review cut tolerance, flatness, corner radii, fastener seats, purchased hardware and deburring with the fabricator. No kerf offset is applied. The rear accessory bar has two upper clearance holes and near-side thread envelopes for the 412 holder (M5 left) and probe bracket (M3 right). Treat the horizontal thread models as nominal diameters. Specify actual taps and pilot drills after checking the originals.

The retained 412 terminal bank has about 1.84 mm clearance to the revised hub. The upper accessory bar starts 0.85 mm behind the rear tip of the hub. Check against burrs and actual holder dimensions. The left cable stay shares both side screws. A long straight tool encounters the printed stay. A nominal Ø4.7 mm tool envelope cleared the stay at 8° and 12° from the screw axis, and a short straight reach of 14 mm also cleared. Dry-fit with a short key and check access before attaching the wires. The old cable ties and sleeve position, wired 412 bank and Mellow probe are reference geometry. The spare 413 bank, probe lead and old signal stay, flexible rear loom and enclosure are omitted. A new lead route and strain relief still need testing.

## Movement and fit

In the Onshape folder **20 Bed - Hybrid V2 → 29 Y-frame - square cuts**, use 5A for the open frame, 5C for the exploded layout and 5B for motion. Edit the last feature in 5B. The bed was left at 20° toward 5° with zero lift. The full feature regenerated at 30° toward 101°. The four STEP files reopened as valid models. Both frame views have 118 solids and both complete lifts have 268. The local 5B file is level, ready for the 5D feature. The other lift STEP is a static 20° snapshot. The original printer, V3 and V4 remain unchanged.

The [sweep](CAD/Y%20travel.csv) has 32,403 station rows for 10,801 poses at zero centre lift through 30°. No intersections were reported by the listed mesh checks. The level assembly also passed the solid overlap screen for new parts. The minimum longitudinal stop margin is 3.55 mm. The actual side strips are checked by mesh as well. The guide stroke and nozzle compensation still use V4's inverted bed geometry. The inherited height screen is a geometry reference for the same points and plate height.

Use a supported, unpowered test fixture before loading the plate. Check joint play, free travel to both sides, heat exposure, terminal and cable clearance, and repeatability after thermal cycling. Verify the three standoffs and joint clamp loads, thermal expansion of the hot plate, standoff flex, any hub slip, and real fastener locking. Toolhead, printed object, all positions of the gantry and harness, full Z stroke, strength and powered print angles are unverified.

## Package

The CSV counts hardware for the new frame and V4 interfaces. Reuse the actual R2 plate assembly, existing wired connector bank and probe fittings, Z nut hardware and vertical blocks. The Parts folder contains the Y-specific parts plus the V4 fork and carrier references. Use the DXFs for the two flat profiles. The STL is a fit prototype. The CAD, templates and images are standalone. Regeneration scripts use the sibling Hybrid V4/Source and Hybrid V2/Source projects, a cache directory with the V37 level BREP references, and WORK pointing to the V2 rail references. Use Python 3.12 with CadQuery 2.8, NumPy, SciPy, python-fcl, ezdxf, trimesh and VTK. Run yframe.py, check_y.py 1, export_y.py fab table lift and render_y.py. OUT is the Y-frame folder for makefs_y.py.
