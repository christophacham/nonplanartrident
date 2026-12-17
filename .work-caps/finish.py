from pathlib import Path
import csv,os,zipfile
from pypdf import PdfReader
p=Path(os.environ['CP'])
old=Path(os.environ['OUT'])/'Read me.md'
links=next(s for s in old.read_text().splitlines() if s.startswith('[5A Frame]'))
(p/'Read me.md').write_text("""# Trident R2 250 · Y-frame with rail caps

LINKS

[Print six](Parts/02%20Rail%20stop%20-%20print%206.stl) · [Inspect one arm](CAD/Front%20right%20-%20rail%20stops.step) · [BOM](Frame%20and%20lift%20BOM.csv) · [Guide and full-size templates](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf)

![One cap at each end of the MGN12 guide](Views/Rail%20caps.png)

Each stop uses one printed cap, one M3 × 8 button-head screw and one R2 slot-6 M3 nut. The cap fits either end. The notch faces the rail. Print the flat face down with the screw recess facing up. Use the 18 × 10.3 × 5.25 mm part supplied here for MGN12. The R2 Z stop was the reference for the layout.

## Placement

Use the same extrusion cuts, bed mounts, hub, joints and 100 mm MGN12C rails. Remove the former side angles, coupling nuts and their hardware. Keep the independent cable stay screws and 9 mm spacers.

Measure inward from the outer square-cut extrusion end. Align each rail with the bottom slot. The four rail screws remain recessed. The cap screws use the same extrusion slot just beyond the rail.

| Arm | Rail starts at | Cap screw centres | Change from side brackets |
| --- | --- | --- | --- |
| Both front arms | 9.45 mm | 5.05 and 113.85 mm | Slide each rail 4 mm toward the hub |
| Rear | 16.00 mm | 11.60 and 120.40 mm | Slide rail 6.5 mm away from the hub |

Point each cap nut's longer end toward the rail and each end rail nut's longer end toward the middle of the rail. This keeps the offset nuts apart. Confirm they seat fully, especially at the inner rear end. Check the M3 × 8 button head sits in the recess and the screw clamps the stop. Aim for 0.15 mm between the rail end and the back of the notch.

## Fit one before making the set

Keep the bed supported and power off. Slide a real MGN12C carriage gently to each stop, checking that both tabs retain it before it leaves the guide. The printed cap touches the carriage end. Check seal shape, contact, fastener clearance and resistance to sliding or twisting. Nominal rail past the block at contact is only 0.66 mm on the reference geometry. A longer block or different end cap can change this. Keep the stops out of normal travel. They are for handling and passive retention, with no powered impact rating.

The [motion check](CAD/End%20stop%20travel.csv) sampled level plus every degree of tilt through 30° at 360 headings with zero centre lift. The smallest calculated gap was 1.85 mm, on the rear arm. None of the 15 screened collision groups reported interference. This is a geometry check. It excludes physical tolerances, cable flex, printed strength, nozzle, printed object and full machine travel. See [contact dimensions](CAD/Stop%20contact.csv) for all six stops.

The local 5B STEP starts level. 5D poses the complete lift in Onshape. The separate 20° STEP is a fixed view. The Python sources extend the sibling Y-frame, Hybrid V4 and Hybrid V2 scripts and require their original CadQuery environment, project references and BREP cache. The STEP, STL, guide and BOM are standalone.
""".replace('LINKS',links))
data=list(csv.DictReader((p/'CAD/End stop travel.csv').open()))
assert len(data)==32403 and all(all(float(a)==0 for a in list(x.values())[10:]) for x in data)
print(min(float(r['Stop gap'])for r in data))
b=list(csv.DictReader((p/'CAD/Body groups.csv').open()))
assert len(b)==250 and sum('Rail stop' in r['Part'] for r in b)==6
assert not any('Angle 20' in r['Part'] or 'Stop post' in r['Part'] for r in b)
pdf=PdfReader(next(p.glob('*.pdf')))
assert len(pdf.pages)==6 and '1.85' in pdf.pages[2].extract_text()
for x in (old,Path(os.environ['YF'])/'Read me.md'):
 txt=x.read_text()
 marker='**Archived design.** [Use the current Y-frame with printed rail caps](../Y-frame%20rail%20caps/Read%20me.md) for the Onshape views linked below.'
 if marker not in txt:
  x.write_text(txt.splitlines()[0]+'\n\n'+marker+'\n'+'\n'.join(l for l in txt.splitlines()[1:] if not l.startswith('**Archived side plates.**'))+'\n')
archive=p.parent/'R2 250 - Y-frame rail caps.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for file in sorted(p.rglob('*')):
  if file.is_file() and '__pycache__' not in str(file):z.write(file,file.relative_to(p.parent))
with zipfile.ZipFile(archive)as z:
 assert z.testzip()==None
 print(archive,archive.stat().st_size,len(z.namelist()))
