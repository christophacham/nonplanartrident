from pathlib import Path
import re,shutil
kit=Path('kit')
src=kit/'Source'
home='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
link=home+'fc5db74eddaa1e983b4ce8fd'
old=Path('../.working-loom/kit/Read me.md').read_text()
doc="""# Trident R2 250 · Deck wiring 61

[Main assembly]("""+home+"""e1fc7d536dc0dd2fdafa8b66) · [61 in Onshape]("""+link+""") · [3D wiring](Wiring.html) · [Support map](Support%20map.html) · [Side comparison](Side%20comparison.png)

**The fixed runs are closer to 50B. Some spans still need physical retention.** The rear returns and the USB transition are the first places to check. No deck, skirt or frame features were added. Keep the printer unplugged during the fit check. The electrical layout still needs review by a qualified person before use.

## Inspect the underside

In **00 Trident R2 250**, select **01 - Wiring on** in Display states and use **Shift + 6**. The previous 60 harness is suppressed. The new 61 Part Studio sits beside it in the 60 Wiring folder. Its 158 solids form a single rigid instance fixed at the installed origin. The STEP includes 80 cable paths, 61 ties and 17 yellow PE markers. The marker bands carry no load.

| Display state | Use |
|---|---|
| 01 - Wiring on | Inspect the Pi USB data connection and the printer harness. |
| 02 - Wiring off | Work on mechanical parts with wiring hidden. |
| 03 - Wiring and all four USB fit models | Check clearance for the extra jackets in the front skirt. |

The side comparison measures the distance from the jacket surface to the flat Z = −508 mm reference at 0.1 mm intervals along the 65 lower routes inside Y ≥ 20 mm. This includes connector tails, stacked wires and turns. The median changed from 39.5 mm to 5.4 mm. About 1.9% of that path length remains more than 40 mm below the plane, down from 48.6%. The plane gives a consistent height reference over the hex openings. It cannot confirm physical contact, tie tension or sag.

## Fit the existing ties

Use the [tie list](Tie%20positions.csv) to match the identifiers in the model. Pre-thread the ties that the supplies and Octopus cover. Feed the strap through both openings around a single rib and keep the locking head accessible. Check the actual head and strap dimensions on a printed piece before fitting equipment.

| Fixture | Count | Modeled strap | Notes |
|---|---:|---:|---|
| 50B hex webs | 50 | 2.8 mm | HX022 carries the four left fan wires in two layers. HX485 captures the SHT36 jacket. HX458 captures its breakout. |
| 50B raised bridges | 4 | 3.5 mm | TD130 and TD276 retain the central power run. TLF1 and TLF2 guide the left fans. |
| Rear post slots | 6 | 2.5 mm | The left three also capture the existing servo lead. |
| Front Pi rest | 1 | 3.6 mm | TU2 captures the active lead. The spare channel stays open. |

## Where the existing points fall short

The [support map](Support%20map.html) shows the existing ties in green. Select **Only** for a group, then select a route and **Fit route**. Red marks long rear returns. Amber marks other long intervals. Purple marks the 16 shorter paths with no tie assigned, including the IEC leads, the short distribution branches and the blower and servo interface tails. The [span list](Support%20spans.csv) includes all 181 intervals considered. Its midpoint coordinates locate the span in the assembly and are unsuitable as drill locations.

The 125 mm highlight threshold is a review choice. It flags 44 intervals, some following the same bundle. Lengths follow the wire, including any contact with a surface and the distance from the terminal. Multiple intervals can share a future restraint. The bed service loop, flexible toolhead sweep, head-local leads and display ribbon are outside this fixed-run review.

| Priority area | Route to inspect | Remaining issue |
|---|---|---|
| Both rear corners | M07 → F01 and M06 → F00 | The first assigned deck ties are 420 and 400 mm along the blower runs, including the upper legs. Check both turns at the edge. A strain relief on each side would be my first change if additional supports become an option. |
| Right rear | M04 → K01, M08 → F02, M02 → Z1 | The fixed CAN jacket runs 265 mm to HX485. The Eco and right motor intervals are about 261 mm. Allow independent restraint for the fixed jacket and leave the moving sweep free. |
| Left rear | M03 → S01 and M01 → Z0 | About 237 and 204 mm to the next tie. Check the servo and motor return around the edge. |
| Front Pi and 5 V enclosure | TU2 → HX076 → HX344 | About 198 and 188 mm along the USB jacket. The plug is lower than the deck. A guide close to the enclosure exit would reduce pull on that turn. |
| Rear power and SSR | A31, A32, A36 and the shorter purple tails | Check the physical protected terminal locations before selecting separate strain relief. The route ends are provisional. |
| Left fan turn | TLF2 → HX022 | The four leads share a 167–170 mm interval after leaving the bridge. Check for sag beside the 5 V enclosure. |

## Editing cables in Onshape

61 uses a static imported STEP. The [routing points](Routing%20points.csv) preserve the ordered intermediate controls in printer millimeters. The [route schedule](Route%20schedule.csv) includes colors, diameters, endpoint positions, nominal bend radii and assigned ties. The files are geometry references. Assign verified connector IDs and pins before using a from-to list.

For the next editable revision, build a dedicated in-context wiring Part Studio. Define wire-clip waypoints at the existing molded passages, with the wire center offset to the service side by the jacket radius plus any stack height. A through-slot coordinate is the pass-through for the strap. Routing the conductor to that coordinate would put it inside the deck. Start with K01 → HX485 and K02–05 → HX458. Check the active branch in assembly context before expanding it to the other bundles.

- Onshape’s [Cable/Wire Routing suite](https://cad.onshape.com/documents/3599036701247d65f0106997) uses custom features for connectors, wire clips, bundles, radii and length tables. The [Onshape workflow](https://www.onshape.com/en/resource-center/tech-tips/tech-tip-how-to-use-custom-features-for-wiring-in-onshape) explains CSV mapping and clip offsets.
- [Routing Curve](https://cad.onshape.com/help/Content/PartStudio/routing_curve.htm) supports point references and individual bend radii. A sweep along this curve is practical for a single jacket like the Pi USB lead.

## Limits of the checks

The STEP reopened as 158 valid solids and translated to 158 Onshape parts. The solid-pair checks found no internal overlap above 0.00005 mm³. The modeled straps were checked against the registered equipment, including the rear slots and front rest. Component handoffs share end faces. This is a parked routing study. Real connector dimensions, access for tightening, full travel, fatigue and separation remain to be verified. The nominal clearance between M04 and M08 near the corner is only about 0.24 mm. Verify those jackets first. Real minimum bend radii may require a different corner exit.

"""
doc+=old[old.index('## Follow the harness'):old.index('## Restraints and clearance')]
doc+=old[old.index('## Before energizing'):old.index('## Files and changes')]
doc+="""## Rebuild files

The [STEP](61%20Deck%20routed%20wiring.step) uses the printer origin. Tabs 20, 37, 42 and 52 retain the moving or pre-existing segments. The [upper route notes](Upper%20routes.md) identify the handoffs. The [controls](Source/Controls.json) and [generator](Source/rebuild.py) reproduce the STEP locally using Python 3.12, CadQuery 2.8 and NumPy. After changing control points, recheck bend limits, tie capture and interferences. The route lengths exclude termination and service allowances.
"""
(kit/'Read me.md').write_text(doc)
q=kit/'Upper routes.md';q.write_text(q.read_text().replace('approximately 0.3 mm','approximately 0.24 mm'))
for f in ('view.json','61 Deck routed wiring.step','solids'):
 a=src/f
 if a.exists():a.rename(Path('final-source-'+f))
shutil.copy2('map-bay.png',kit/'Support map.png')
shutil.copy2('test-bay.png',kit/'Bay.png');shutil.copy2('test-all.png',kit/'Whole printer.png')
u=Path('../.working-loom/package.py').read_text()
u=u[:u.index("if (source/")]+u[u.index("intro="):u.index("index=top/")]
u=u.replace("'.tools'","'../.working-loom/.tools'").replace("dest=top/'Chainless wiring'","dest=top/'Deck routed wiring'").replace('R2 250 - Chainless wiring.zip','R2 250 - Deck routed wiring.zip').replace("'Chainless wiring/'","'Deck routed wiring/'").replace("relative_to('Chainless wiring')","relative_to('Deck routed wiring')").replace('==39','==61').replace('==160','==185').replace("'test3.log'","'exactLast'").replace("page=page.replace('<table>'","page=page.replace('<h2>Fit the existing ties','<img src=\"Side%20comparison.png\" style=\"width:100%\" alt=\"Wiring before and after\"><h2>Fit the existing ties').replace('<table>'")
exec(u)
index=top/'Read me.md'
g=index.read_text()
section='''## Chainless wiring in Main

[3D wiring](Deck%20routed%20wiring/Wiring.html) · [Support map](Deck%20routed%20wiring/Support%20map.html) · [Side comparison](Deck%20routed%20wiring/Side%20comparison.png) · [Guide](Deck%20routed%20wiring/Guide.html) · [61 Deck routed wiring]('''+link+''') · [Package](R2%20250%20-%20Deck%20routed%20wiring.zip)

In **00 Trident R2 250**, choose **01 - Wiring on**, **02 - Wiring off** or **03 - Wiring and all four USB fit models**. The rigid 61 harness replaces the suppressed 60 instance and uses 61 existing fixtures. Check the rear returns, Pi USB transition and short unrestrained tails before fitting. The 230 V layout, bend limits, interfaces and moving loops still need physical verification.

'''
g,n=re.subn(r'## Chainless wiring in Main\n.*?(?=\n## |\Z)',lambda m:section.rstrip()+'\n',g,flags=re.S)
assert n==1
index.write_text(g)
