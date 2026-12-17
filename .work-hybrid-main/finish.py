from orders import *
import re,urllib.parse,zipfile
refs=json.loads(Path('onshape.txt').read_text())
prev=refs['savedV37'].split('/v/')[0]+'/v/'+refs['v36id']+'/e/'+refs['osOriginalURL'].split('/e/')[-1]
bomlink=refs['liveBedURL'].split('/e/')[0]+'/e/a3f9f21ea5587fc1df1722a7'
data=f"""# Trident R2 250 · Hybrid V2 in Main

[Open assembly 00]({refs['osOriginalURL']}) · [Edit tab 20]({refs['liveBedURL']}) · [BOM in Onshape]({bomlink}) · [V37 installed]({refs['savedV37']}) · [V36 magnetic reference]({prev})

The three sliding sockets and short MGN12C carriages are installed in Main. The existing pose control drives all three. The saved bed is level at +65 mm. The final feature in tab 20 switches the hardware. Suppress **Hybrid V2 radial lift 1** to recover the earlier magnetic seats. Leave **Import 1**, the frame and the wiring features active.

![V2 installed in the main printer](Screenshots/Installed%20in%20Main.jpg)

## Order sheet

[Illustrated BOM](V37%20Hybrid%20V2%20-%20Illustrated%20BOM.pdf) · [CSV](V37%20order%20list.csv) · [Interactive design and assembly comparison](Explore%20Hybrid%20V2.html)

The nine V2 lines were present in the cart at the 15 December 2026 check. No purchases were made. The AliExpress links include SKU references. Match the option labels and screenshots if the store opens another variant. The cart also contained selected M3 extrusion nuts and springs outside this order. The T-nut pack below is optional if you have three suitable M5 nuts.

| Item | Option in cart | Used | Order quantity | Goods, NOK |
|---|---|---:|---:|---:|
"""
for p in items:
 data+=f"| [{p['name']}]({p['link']}) | {p['original']} | {p['need']} | {p['cart']} × {p['pack']} | {p['cart']*p['price']:.2f} |\n"
data+=f"""
**Two checks before checkout.** Confirm that the 16 mm M5 ball has an 8 mm seating flat, 15 mm overall height and 7 mm usable thread depth. The sleeve in the cart has a nominal 5 mm bore. The model calls for 5.4 mm ID, 7 mm OD and 8 mm length. Confirm a free fit on the stud or request the exact bore. The rail solids use the supplier reference and the ball uses a nominal profile. These are dimension checks for the AliExpress alternatives.

The [cheaper ball candidate](https://www.aliexpress.com/item/1005013345120482.html) is an alternative to row 04. Its flat and thread depth also need verification. Quantities and screenshots reflect the current cart. Do not order both sets.

## Installation and verification

- The [installed STEP](CAD/V37%20Hybrid%20V2%20installed.step) is the 258-solid AP242 export of tab 20 at the saved pose. The live assembly retains the moving T-frame, existing cable cover, circuit routing, forward WAGOs and MultiHead Zero. The [interactive comparison](Explore%20Hybrid%20V2.html) illustrates the earlier trial geometry. The installed STEP and Main take precedence for the current wiring and probe.
- [29P]({refs['srcModuleURL']}) supplies 63 replacement solids. [29Q]({refs['newFeatureURL']}) removes the 33 former guide and stud bodies at regeneration time, then places the 63 bodies on the three radial paths. Its source and the input STEP are in CAD. The 29P input alone is only the replacement geometry at the zero-lift datum.
- The [export check](CAD/V37%20placement%20check.csv) matched every replacement body uniquely by bounding-box center and size. All 258 solids reopened as valid. At the saved pose, the check found no intersection volume above 0.001 mm³ between a new solid and a retained solid in the lift. This check covers the lift only.
- The [15° preview](Screenshots/Tilted%20preview.jpg) regenerated the full feature stack at 330° downhill and zero center lift. After previewing, the bed was returned to its saved pose. The [10,801-pose study](CAD/Travel.csv) is the earlier V2 travel study. Its minimum stop reserve is 3.11 mm. It does not cover every combination of toolhead, wire, part and Z travel in V37.

## First cold fit

Start with the [front-left 3MF](H2S%20-%20V2%20front%20left%20fit.3mf) or [individual parts](Fit%20parts/). The [exploded STEP](CAD/V2%20exploded%20-%20front%20left.step) shows the assembly order. Print one arm of each handedness and three seats and three top clamps for the full set. The H2S trial plate is an editable project. Re-slice and check the end routine. A prior trial slice flagged T65535 in the AMS unload sequence. No ready-to-run G-code is included.

Use a cold independently supported dummy load to check travel, play, stud locking and retention. Friction, tolerance, thermal creep, real-world load capacity and nozzle clearance under power remain unverified.

[Voron R2 source](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) · [Reference rail](https://www.damencnc.com/en/hiwin-profile-rail-mgnr12r100hm-l-100mm-e1-e2-12-5mm/a7265) · [Reference carriage](https://www.damencnc.com/en/hiwin-carriage-mgn-narrow-type-mgn-12-c-z0-hm-short/a1947)
"""
(out/'Read me.md').write_text(data)
for p in re.findall(r'\]\(([^)]+)\)',data):
 if not p.startswith('https'):assert (out/urllib.parse.unquote(p)).exists(),p
f=out.parent/'Read me.md';project=f.read_text()
if '## Hybrid V2 lift · V37' not in project:
 old=next(s for s in project.splitlines() if s.startswith('**Fit prototype.** The magnetic ball seats are open.'))
 intro=f"""## Hybrid V2 lift · V37

[Open the installed lift]({refs['liveBedURL']}) · [Illustrated BOM and order quantities]({bomlink}) · [Saved full printer]({refs['savedV37']}) · [Local build package](Hybrid%20Main/Read%20me.md)

Main uses the three captive Hybrid V2 supports. The original bed pose feature in 20 still drives the assembly. Suppress the last feature to restore the magnetic seats. The hardware is a cold-fit prototype. Support the bed independently until retention, heat and load tests are complete.

"""
 f.write_text(project.replace(old,intro+old.replace('**Fit prototype.**','**Earlier magnetic lift, V36 and before.**'),1))
zipname=out.parent/'R2 250 - V37 Hybrid V2 installed.zip'
with zipfile.ZipFile(zipname,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(out.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(out.parent))
with zipfile.ZipFile(zipname) as z:assert not z.testzip();print(len(z.namelist()),'files',zipname.stat().st_size)
