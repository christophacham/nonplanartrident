from pathlib import Path
import os,csv,json,zipfile,math,re,urllib.parse
from pypdf import PdfReader
p=Path(os.environ['OUT']);v4=Path(os.environ['V4'])
u=json.loads(Path('onshape.txt').read_text())
u['E']=u['A'].split('/e/')[0]+'/e/0d7e933951bf927b985cabbd'
rows=[
('Frame','Front extrusion','2020 HFS5 compatible, slot 6, square ends, L155',2,'Cut all three from one new 500 mm bar.'),
('Frame','Rear extrusion','2020 HFS5 compatible, slot 6, square ends, L125',1,'Avoid stock with the original T-junction cross drill.'),
('Hub','Joiner plate','Aluminium 6 mm, file 01',1,'Short lug to rear.'),
('Hub','Button screw','M5 × 12',6,'Use with 1 mm washers.'),
('Hub','Washer','5.3 ID × 10 OD × 1',6,'One per hub screw.'),
('Side stops','Flat side limit strip','Aluminium 3 mm, file 02',6,'Two identical plates per arm. Keep both fingers toward the carriage.'),
('Side stops','Round spacer','5.3 ID × 10 OD × 6',12,'Between the stop strip and side of extrusion.'),
('Side stops','Button screw','M5 × 14',10,'At all side positions except the two shared with the loom stay.'),
('Side stops','Button screw','M5 × 20',2,'Through rear left loom stay and side strip.'),
('Rear','Upper accessory bar','20 × 13 × 72.85, file 03',1,'Tapped side pockets. Confirm the probe and holder fastener fits.'),
('Rear','Loom stay','Bench-fit print, file 04',1,'Replace the old cable bridge.'),
('Rear','Button screw','M5 × 18',2,'Top of rear accessory bar.'),
('Frame','T-slot nut','2020 slot 6, M5',20,'6 hub + 12 sides + 2 rear.'),
('Frame','T-slot nut','2020 slot 6, M3',15,'12 rail screws + 3 bed screws.'),
('Bed','Rigid standoff','4.2 ID × 10 OD × 24',3,'Maintain thermal expansion allowance.'),
('Bed','Socket head screw','M3 × 32',3,'Check head recess, real nut and engagement.')]
v=list(csv.reader((v4/'V4 bill of materials.csv').open(encoding='utf-8-sig')))
for r in v[1:]:
 if r[0] in ('Travel stop','Stop sleeve','Bridge nut','Bridge screw','Rail bridges'):continue
 rows.append(('V4 interface',r[0],r[1],int(r[3]),r[-1]))
with (p/'Frame and lift BOM.csv').open('w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerow(['Group','Part','Size in mm or reference','Pieces in completed lift','Notes']);w.writerows(rows)
s='# Trident R2 250 · Square-cut Y-frame\n\n16 December 2026 · Independent prototype in Onshape Main\n\n'+' · '.join('['+label+']('+u[id]+')'for id,label in zip('ABCDE',['5A Frame','5B Working lift','5C Exploded','5D Pose source','5E Guide']))+'\n\n'
s+='''[Cut guide and full-size templates](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf) · [Bill of materials](Frame%20and%20lift%20BOM.csv) · [Hub DXF](Parts/01%20Hub%206mm%20x1.dxf) · [Stop DXF](Parts/02%20Stop%203mm%20x6.dxf)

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
'''
(p/'Read me.md').write_text(s)
for x in re.findall(r'\]\(([^)]+)\)',s):
 if '://' not in x: assert (p/urllib.parse.unquote(x)).is_file(),x
pdf=PdfReader(str(next(p.glob('*.pdf'))))
links=[z.get_object()['/A']['/URI'] for pg in pdf.pages for z in pg.get('/Annots',[])]
assert all(u[k]in links for k in 'ABCD')
target=p.parent/'R2 250 - Y-frame study.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as w:
 for f in sorted(p.rglob('*')):
  if f.is_file(): w.write(f,f.relative_to(p.parent))
with zipfile.ZipFile(target)as w:print('Contents',len(w.namelist()),'CRC',w.testzip(),'bytes',target.stat().st_size)
