import os,zipfile,csv,shutil
from pathlib import Path
from pypdf import PdfReader
import trimesh
p=Path(os.environ['XOUT'])
for file in ('stay.py','root_new.py','routing.py','bare.py','space.py','save.py','check.py','assembly.py','snap.py','route.py','probe.py','expanded.py','motion.js','runfit.py','panel.py','last.py','meshes.py','view.js','index.html','build.sh'):
 shutil.copy(file,p/'Source'/file)
for f in ['last','panel','latestfab','finalassembly','finalbare','finalsweep','exp2','fea2','axis']:
 shutil.copy(f+'.log',p/'Checks'/(f+'.txt'))
a=p/'Checks'
def table(name):return list(csv.reader((a/name).open()))[1:]
v=table('Cable sweep.csv');q=table('Attached lead sweep.csv');r=table('End stop travel.csv')
assert len(v)==len(q)==436 and len(r)==32403
assert not any(l[4] or l[5] for l in v) and not any(l[3]for l in q)
assert not any(any(map(int,t[10:]))for t in r)
print('Lengths',min(float(i[3])for i in v),max(float(i[3])for i in v))
assert len(PdfReader(next(p.glob('*.pdf'))).pages)==7
for fn in ['Rear fork','Compact stay']:
 m=trimesh.load(p/'Parts'/(fn+'.stl'));assert m.is_volume and m.is_watertight;print(fn,m.extents,m.volume)
(p/'Read me.md').write_text("""# R2 250 · Compact cable stay and rear fork

[5B Adjustable lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d) · [5H Wired snapshot](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cf292bfc48266ee7e7ce3427) · [Interactive viewer](Compact%20stay%20in%20motion.html) · [Fit guide, page 4](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf)

![Bed stay and tie](Views/Cable%20mounts.png)

Print one Compact stay and one Rear fork from Parts. The other parts carry over. No separate rear saddle, long mounting screws, saddle spacers or 9 mm bed-stay spacers are needed. The gold loop is a purchased cable tie.

1. Bolt the 44.5 mm short stay directly to the rear extrusion with two M5 × 12 buttons and two slot nuts. The screw centres are 23.8 and 51.3 mm from the back cut end. Keep the two original exit ties. Fit the screws first. A long straight 3.5 mm driver envelope touches the stay at the rear hole. A 5° approach cleared it in CAD.
2. The rear fork has the longer pad for the full MGN9H screw pattern. Use four M3 × 10 buttons. Verify thread engagement on the chosen carriage. The nominal panel gap is 1.3 mm using the available R2 panel reference. Check the actual build.
3. Feed a 2.5 mm wide tie from the side through the diagonal passage on the fork underside. The channel is 3.6 mm wide along the cable and about 2.4 mm across the narrow section. Check for support residue. Seat the 8.5 mm sleeve in the shallow groove, leave the lock underneath and trim the tail flush. Do not crush the cable. The two illustrated probe leads now cross above the rear extrusion. Check heat and chafe clearance.
4. Inspect with the plate supported and printer disconnected. Verify the cable bend limit and pull relief with real hardware. The viewer shows an ideal path with its upper turn lowered by 14.25 mm to preserve approximate sleeve length. Use the physical harness for sizing.

5B has 247 solids and includes the tie reference. 5H is a fixed 20° inspection pose with 641 solids. In the offline viewer choose Short stay, Fork tie or Rear guide. Hide the sleeve and zip tie to see the openings. The old accessory and old cable route are superseded for this Y-frame only.

The mechanical sweep checked 10,801 poses. The 436 sample cable checks include level, the saved pose, two level lift endpoints and every fifth heading at 5° tilt intervals through 30° at zero centre lift. No tested mesh intersections were flagged in the final CSV files. The sleeve screen excludes its intentional boot and fixed tie contacts. Other systems in the bay are reference geometry. The comparison does not establish physical strain relief, electrical suitability, printed strength or fatigue life.

The local solid ASA model of the changed fork gave about 0.438 mm maximum displacement at 100 N. It uses the same pin loads as the prior study. The longer mounting pad changes the support near the rear guide, so this is only a screening result. Real screw preload, layer orientation, temperature and creep remain untested.

The STEP, STL and HTML files stand alone. The Python sources reference this workspace's Y-frame, V4, bed hardware cache and wiring inputs. These project dependencies are required for rebuilding.
""")
for k in ['Compact cable mounts','Y-frame compact stay']:
 with zipfile.ZipFile(p.parent/('R2 250 - '+k+'.zip'),'w',zipfile.ZIP_DEFLATED,compresslevel=4)as z:
  for f in sorted(p.rglob('*')):
   if not f.is_file():continue
   if k.startswith('Compact'):
    if f.stem in ['Rear fork','Compact stay']and f.parent.name=='Parts' or f.name in ['Cable mounts.png','Frame and lift BOM.csv'] or f.suffix=='.pdf':z.write(f,f.name)
   else:z.write(f,f.relative_to(p.parent))
 fn=p.parent/('R2 250 - '+k+'.zip')
 with zipfile.ZipFile(fn)as z:assert z.testzip()==None;print(k,fn.stat().st_size,len(z.namelist()))
