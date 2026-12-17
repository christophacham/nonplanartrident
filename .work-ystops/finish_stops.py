import json,os,sys,zipfile,csv
from pathlib import Path
p=Path(os.environ['OUT'])
u=json.loads(Path('onshape.txt').read_text())
old=Path(os.environ['YF'])/'Read me.md'
links=next(s for s in old.read_text().splitlines() if s.startswith('[5A Frame]'))
s="""# Trident R2 250 · Y-frame with mechanical stops

**16 December 2026 · Prototype in Onshape Main**

LINKS

[Front-right detail STEP](CAD/Front%20right%20-%20two%20mechanical%20stops.step) · [Bill of materials](Frame%20and%20lift%20BOM.csv) · [Layout, fit and templates](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf)

![Orange posts catch the two ends of the teal carrier](Views/Stop%20pair.png)

The two orange posts on each arm are steel M5 coupling nuts. Each hangs from a stock angle in the 2020 side slot. This leaves the full face of the MGN12 rail clear. The carriage crosses the end mounting holes during tilt, so those screws must stay recessed. Omit the old side plates and their spacers. There is no stop part to print or machine.

## Fit one arm first

1. Support the bed independently with power off. Bolt each angle to the side slot with a short M5 hammer nut and a low-head M5 × 8 screw. Fit the coupling nut below the horizontal leg with a low-head M5 × 12 screw from above. Hold the nut with an 8 mm spanner so a flat faces the carrier.
2. Use the table below to set the post centres. Measure toward the hub from the outer end of the extrusion. Left and right refer to the printer as seen from the front. Set the post axes 20 mm off the extrusion centreline. Verify about 2 mm of vertical overlap with the carrier pads.
3. Move the carrier slowly by hand in both directions. The metal carrier must touch the post before the block reaches either rail end. Check that the seals clear the posts and that the angles cannot slide or turn. The inner rear nut has only 0.6 mm nominal clearance to the cut end. Confirm full seating on the actual extrusion.
4. Mount the rear cable stay on its two M5 × 20 screws with 9 mm spacers at 52 and 99 mm from the rear end. Check the cable and probe routes, including strain relief and hot clearances.

| Arm | Outer stop | Inner stop |
| --- | --- | --- |
| Front left | 6.95 mm, left | 104.45 mm, left |
| Front right | 6.95 mm, right | 104.45 mm, right |
| Rear | 24 mm, left | 121.5 mm, right |

Six of each component are required for the stops. The [20 × 20 × 18 mm angle](https://www.harfington.com/products/p-1066453) is a size reference. The listing gives inconsistent slot lengths. Verify the 3 mm section, hole locations, clear slot and flat seating face on a sample. The [M5 DIN 6334 nut](https://www.asmc.net/product_images/ASMC_reference_full/metd6334.pdf) is 15 mm long and 8 mm across flats. Use [low-profile M5 screws](https://www.nbk1560.com/en/products/specialscrew/nedzicom/socketheadcapscrew/SSHS/SSHS-M5/) within the modelled head envelope and short hammer nuts 5.8 mm along the slot. These links illustrate dimensions. Actual parts and fit require verification.

## Reading the underside

![Tilted bed and supports from underneath](Views/Under%20the%20bed.png)

| Group | Function |
| --- | --- |
| Brass T8 nuts, vertical guides and dark forks | Each lead screw raises one fork. The vertical guide keeps it aligned. Different fork heights tilt the bed. |
| PHS6 rod ends and cross pins | Pivot at the fork so the bed can change angle without bending the guide. |
| Roll shafts, bushings and shims | Allow the joint to rotate about the arm axis. Check free rotation and end play. |
| Teal carriers and short MGN12C guides | Let each contact point shift along its arm as the bed tilts. The guides move passively. |
| Orange posts | Retain the sliders at the two travel limits. They should stay clear during normal tilt. |
| Black 2020 arms, centre hub and standoffs | Carry the heated plate and keep the three rails pointed at the same centre. The standoffs restore bed height. |
| Rear accessory bar and cable stay | Support the terminal holder, probe mount and wiring. They do not set the tilt angle. |

## Checks and limits

The [motion data](CAD/End%20stop%20travel.csv) covers 10,801 distinct poses at zero centre lift. The sample includes level plus 1° to 30° tilt in 1° steps at 360 headings. None of the 15 screened collision groups reported contact. The smallest nominal gap to a stop was 3.05 mm. The [end contact check](CAD/Stop%20contact.csv) gives 51.9 mm of available travel from −35.7 to +16.2 mm relative to level. About 6 mm of rail extends beyond the block at either stop.

The stops provide passive retention. A single screw clamps each angle. A powered crash can move it. Verify clamping and repeatability on a supported fixture before powered tests. These geometric checks exclude material strength, screw preload, real tolerances, the complete moving harness, nozzle, print and full Z travel. The tilt range is a simulation input. A working print angle has yet to be established.

## Files

5A and 5C show the bare and exploded frame. To adjust 5B in Onshape, edit its last feature. The local 5B STEP starts level for 5D. The other full-lift STEP is fixed at 20°. Use the hub DXF and PDF at actual size, checking the 100 mm scale. File 02 for the old side plates has been retired. The original full-printer assembly and earlier studies remain separate.

The STEP files, part files, guide and data can be used independently. The Python scripts in Source extend the sibling Y-frame, Hybrid V4 and Hybrid V2 source directories and require the original project reference geometry. Put those three source paths on PYTHONPATH, set WORK to the Hybrid V2 work directory, and use the V4 environment from a working directory with the V37 cache. Run package_stops.py with table, lift and art in turn. Run review.py for the level overlap screen and scan.py 1 for the tilt sweep.
""".replace('LINKS',links)
(p/'Read me.md').write_text(s)
with (p/'CAD'/'Stop contact.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Station','Stop','Inward travel from level (mm)','Pad to post gap (mm)','Rail past block (mm)'])
    for line in Path('newfit.log').read_text().splitlines():
        k,x,d,l=line.split()[-4:]
        assert float(d)<1e-6 and float(l)>5.9
        w.writerow([['FL','FR','Rear'][int(k)],'Outer' if float(x)<0 else 'Inner',x,round(float(d),5),round(float(l),3)])
mark='**Archived side plates.** [Use the revised Y-frame with six stock stops](../Y-frame%20end%20stops/Read%20me.md) for the current Onshape tabs. The files below preserve the earlier design.'
if mark not in old.read_text():
    h,rest=old.read_text().split('\n',1)
    old.write_text(h+'\n\n'+mark+'\n'+rest)
bodies=list(csv.DictReader((p/'CAD/Body groups.csv').open()))
assert len(bodies)==262 and not any('Limit strip' in x['Part'] for x in bodies)
assert len([i for i in bodies if 'Stop post' in i['Part']])==6
z=p.parent/'R2 250 - Y-frame end stops.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as a:
    for t in sorted(p.rglob('*')):
        if t.is_file() and '__pycache__' not in str(t):a.write(t,t.relative_to(p.parent))
with zipfile.ZipFile(z) as a:
    assert a.testzip() is None
    print(len(a.namelist()),'files',z,z.stat().st_size,'bytes')
    assert not any('02 Stop' in f for f in a.namelist())
