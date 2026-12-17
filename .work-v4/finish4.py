import os,json,zipfile,csv,math,re,urllib.parse
from pathlib import Path
from pypdf import PdfReader
p=Path(os.environ['OUT'])
u=json.loads(Path('onshape.txt').read_text())
u['E']=u['A'].split('/e/')[0]+'/e/8c2ba3718faabe65d10cd27c'
refurl='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c'
s='# Trident R2 250 · Hybrid V4\n\n15 December 2026 · Mechanical study · Dimensions in mm\n\n'+' · '.join(f'[{n}]({u[k]})' for k,n in [('A','4A Adjustable lift'),('B','4B V3 and V4'),('C','4C Exploded joint'),('D','4D Motion source'),('E','4E Hardware and fit')])+f'\n\n[Installed V2]({refurl}) · [Order quantities](V4%20bill%20of%20materials.csv) · [Local guide](4E%20V4%20-%20hardware%20and%20fit%20guide.pdf)\n\n'
s+='''**Start with one front-left module.** Keep the original printer on V2 until the new pivot and its motion have been tested under load. V4 lives independently under **20 Bed - Hybrid V2 → 29 Hybrid V4 - bed rails** in Onshape Main. In 4A, double-click **V4 tilt** under Import 1. The pose is saved at 20° toward 5°, with centre lift at zero. The 30° test used a 101° heading. The comparison shows both front-left mechanisms at the same command in their local rail frames.

![Front-left supports V3 and V4](Views/V3%20and%20V4.jpg)

## What changes

The idea of placing the short guides beneath the bed comes from [HevORT ZR V2.6](https://docs.hevort.com/bom/BOM_ZR_V2.6.htm). V4 keeps the R2 250's shortened 270/210 T-frame, MIC6 bed, heater, T8 screw interfaces, MGN9H vertical blocks and 100 mm MGN12C pairs. The plate stays at the V37 level height. Three bridges attach to the lower slots with two M5 screws each. The rear bridge spans the bed wiring stay. Fork pin centres are at (−315, 70.8, −358), (−75, 70.8, −358) and (−195, 255.8, −358) at the level datum. The rear pin is 20 forward of V3 and all three are 18 lower.

The M6 female [PHS6](https://www.chenghuibearing.com/product-model/PHS6/) lets the unthreaded shoulder of a separate shaft run in plain bearings. A male POS6 would put the threaded shank in the rotating interface unless an additional sleeve were fitted. A rigidly fixed rod end would require up to 30° sideways swivel in the model. The free shaft rotates in two bushes and leaves 3.90° peak calculated swivel in the ideal alignment. The eye is held in double shear. The V3 swing brackets and 694ZZ bearings are omitted. There are six new machined aluminium parts and three printed fork candidates. The total nominal aluminium volume for bridges and carriers is about 128 cm³, approximately 346 g at 2.70 g/cm³.

## Buying and prototype fit

The guide and CSV include quantities for a single trial and all three Z supports. The [rod end](https://www.aliexpress.com/item/1005008721384963.html), [two shoulder sizes](https://www.aliexpress.com/item/1005004146573675.html) and [SF-1 bush candidate](https://www.aliexpress.com/item/32551479970.html) were checked for selectable options. The four new product lines total 308.14 kr before shipping and tax, based on three eyes and a ten-pack of each other size. This subtotal excludes the remaining hardware, machining and printing. Other links are sourcing leads. Freight and tax are not confirmed. No cart or order changes were made.

- Fit **one** carrier and one PHS6 before quoting all parts. Confirm the handle, lubrication port, bore, inner ring width, articulation, shank face and usable right-hand M6 × 1 thread depth. The catalogued PHS6 envelope is approximate. Verify at least 8° swivel under the actual mounting conditions as an initial engineering target, with enough extra allowance for actual friction, misalignment and free travel.
- Nominal 8 × 10 × 10 bushes sit flush at the ends of the 23.9 mm carrier. Set the press fit from the selected supplier's instructions and measure the resulting bore. Do not assume a generic SF-1 sleeve matches a solid oil-filled bronze bush. The Ø8 × 25 M6 shoulder screw seats against the rod end. Check that the shaft shoulder seats before the thread bottoms. Two 0.5 thrust shims give nominal 0.10 axial freedom. Select to the measured grip and operating temperature, verify free movement, and use a proven fastener locking method. [Vendor shoulder dimensions](Views/Shoulder%20tolerances.jpg).
- **Clearance risk.** For an ideal rigid shaft in two coplanar bushings spanning 23.9 mm, the full transverse swing at an overhung eye under complete load reversal is approximately 2 × 42.5 × diametral clearance / 23.9. A measured 0.05 mm diametral clearance could therefore allow about 0.18 mm at the eye. This is an isolated bounding estimate. It does not predict actual nozzle error. If the sample fails the repeatability test, try a closer-fitting ground shaft and matched bushes before committing to a set. Check bending of the shoulder and bracket separately.
- The printed forks are cold-fit geometries. Verify layer orientation, insert fit, access, strength and heat creep. Align the shank with the rail. Lock the Ø6 × 25 cross pin on the inner ball through the two spacers. Ensure the locking element is fully engaged and the fork does not pinch the moving housing. Perform cross pin installation before surrounding equipment obstructs the tool path.
- Machine guide bridges and identical carriers only after reviewing datums, radii, threads and actual bore fits with the shop. Bridge tap envelopes for the rail and stop posts represent M3 × 0.5 threads. Do not drill out the tap models to their major diameters. The 20° STEP represents a pose, not a machining layout. Install bridge screws before the rail. Slide the bare block aside to reach rail screws. Fit the carrier and the outboard stops before attaching the forks. The intended stop faces are the screw heads. Include real screw head and seal tolerances in the stroke test.

## Motion checks and remaining work

[Travel sweep](CAD/V4%20travel.csv) · [Height and centre drift](CAD/V4%20height%20screen.csv) · [Body list](CAD/Body%20groups.csv) · [View underneath](Views/Bed%20rails.jpg)

The level and 20° STEP models reopened as 262 valid bodies each. The comparison has 64, the exploded joint 17. The three trial STL files reopened as closed volumetric meshes. The level checks found no positive intersections over 0.0001 mm³ involving V4 components. Selected pivot parts were checked as solids at level, 20°/5° and 30° at 0°, 101°, 270° and 346°. Simplified straight tool envelopes cleared the bridge screws before rail installation, the rail screws with the bare block moved aside, and the carrier screws. Printed fit, Z mount tool access, preload, wear, tolerance and load capacity require bench testing.

The motion grid includes level and 1° steps through 30° across 360 headings at zero centre lift. All 32,403 station rows cleared the 15 mesh checks shown in the CSV, including two common checks repeated per station. The minimum calculated longitudinal margin to a conservative 3 mm stop radius is 3.55 mm. The model uses the two nominal front T8 axes and the rear axis as vertical Ø8 clearance cylinders. The old duct and rear cover are separate reference meshes. The STEP contains rigid bed hardware and the on-bed cable guides. The flexible rear loom and fixed rear enclosure parts are omitted from the driven import. These checks exclude the whole printer, nozzle, tools, printed object and cable flex.

The calculation uses a fixed XY pin triangle, allows the carriages to slide along the tilting bed guides, and enforces closure in both horizontal directions. The feature rejects travel beyond the chosen mechanical stop bounds, station heights outside −110…+90, or a sheet corner above −172, based on the previous parked beam height of −170 and a 2 mm study allowance. The 30° common lift interval across all headings is about −25.1 to +5.1 mm under that screen. The entire head and gantry require rechecking before motion. The sheet centre moves up to 51.19 mm in XY. Independent nozzle compensation must use the new transform. The FeatureScript drives CAD only.

Use an independently supported dummy plate. Check that the bushes rotate smoothly and every slider remains on the rail during small reversals. Measure play at the eye and return error at the bed surface under a repeatable load. Repeat across directions, at representative joint temperature and after cycling. A proposed target for a 0.20 mm layer is 0.02 mm return error. Check mounting stability and complete head, cable and enclosure clearance before any powered trial. No rated payload, heat limit or printing angle has been established.

## Files

- **CAD** contains the 4A level input, 4B and 4C static views, 4D FeatureScript, local 20° snapshot and motion tables. The local 20° file is generated from the same equations as the live feature. Add the pose feature only to the level input.
- **Parts** holds seven unique solid designs. Make the three different forks, three different bridges and three copies of the identical carrier. STLs are fit trials only.
- **Source** depends on the existing R2 250 project. Use Python 3.12 with CadQuery 2.8, SciPy, NumPy, trimesh and python-fcl. Put Hybrid V2/Source and Hybrid V4/Source on PYTHONPATH, set OUT to the V4 folder and WORK to the V2 reference directory holding rail.stp and block.stp. Run cache.py in a fresh scratch directory, then v4.py, verify.py check, verify.py 1, bench4.py, limits4.py, export4.py offers fab compare and makefs.py. HevORT is a design reference. The arm datums and retained bodies derive from the R2 project. See Voron LICENSE.
'''
(p/'Read me.md').write_text(s)
for x in re.findall(r'\]\(([^)]+)\)',s):
 if '://' not in x:assert (p/urllib.parse.unquote(x)).is_file(),x
pdf=PdfReader(str(next(p.glob('*.pdf'))))
links=[z.get_object()['/A']['/URI'] for pg in pdf.pages for z in pg['/Annots']]
assert all(u[k]in links for k in 'ABCD')
assert abs(sum([3*29.73,78.47,112.43,28.05])-308.14)<.0001
target=p.parent/'R2 250 - Hybrid V4 bed rail study.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as w:
 for f in sorted(p.rglob('*')):
  if f.is_file():w.write(f,f.relative_to(p.parent))
with zipfile.ZipFile(target) as w:print(len(w.namelist()),w.testzip(),target.stat().st_size)
