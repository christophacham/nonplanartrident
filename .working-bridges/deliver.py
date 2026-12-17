from pathlib import Path
from shutil import copy2,copyfile
from zipfile import ZipFile,ZIP_DEFLATED
from urllib.parse import unquote
import re
root=Path('../outputs/R2 250')
kt=Path('kit')
dest=root/'Heat-set deck'
s=(Path('../.working-deck-v19/kit')/'Read me.md').read_text()
s=s.replace(' · [V19 printer',' · [Edit the tie bridges in 50B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cec95ac05eac4f4a3f6a4e41) · [V19 printer')
s=s.replace('All 12 deck joints now take', '''**02 Power has four integral tie bridges.** A deck that already has all 12 heat-set joints needs only a replacement 02. The parts print in one piece with the bridges. Allow nine M3 inserts for the replacement panel.

![Bridge and simulated 3.6 mm tie](Cable%20bridges.png)

See the [locations on the deck](Locations.png). The two points marked **1** take the left exhaust fan leads. The two marked **2** guide the main bundle between the PSU and Octopus. In the 50 Part Studio, edit **R2 power panel tie bridges 1** to switch either pair independently. The 50B Feature Studio contains their positions and profiles.

Each bridge is 6.8 × 8 mm and rises 5 mm above the deck. Feed the narrow tail through the rounded 4.8 × 2.6 mm opening from the side, then bring it up around the cable bundle. Set the tie heads on the side away from the PSU. Pre-thread the ties before installing the PSU for better access. The small sample is a 14 × 14 mm crop of the rear exhaust bridge. Check fit with the intended tie and look for sag under the roof.

All 12 deck joints take''')
s=s.replace('| Try the actual joint first |','| Try one bridge | [Cable tie sample](Test%20a%20cable%20tie.3mf) | 1.3 g · 28 min |\n| Upgrade an all-insert deck | [02 Power only](02%20Power%20only%20-%20tie%20bridges.3mf) | 272 g · 10 h 58 min |\n| Try the M3 joint |')
s=s.replace('12 h 34 min','12 h 37 min').replace('561 g · 22 h 46 min','562 g · 22 h 49 min').replace('The optional test uses','The optional M3 test uses')
s=s.split('The STL panels come')[0]+'''The Onshape exports confirm that only 02 changed in this revision. All four panels are closed solids and all nine insert pilots on 02 remain clear. The [installed STEP](Heat-set%20deck%20-%20installed.step) reproduces the updated deck locally in assembly coordinates. The teal tie and brass inserts in the images illustrate installation.

All 499 original tie passages on the bare deck cleared a 3.6 × 1.4 mm strap. The [map](Locations.png) shows straight access through a 15 × 7 mm window against the modeled equipment. Some other passages need pre-threading. Separate checks on the four new bridges used straight and bent tie tails at a 3.55 mm centerline bend radius. The nearest modeled equipment was the PSU, 2.4 mm from the bent strap on the exhaust side and 9.4 mm on the center side. These are CAD checks of individual straps. The locking heads, full wire bundles, flexibility, thermal behavior and retention under load still need a physical fit check.

Bambu Studio completed the slices. All three layouts containing 02 and the test sample left the straight 3.6 × 1.4 mm path clear with bridge toolpaths over the opening. The command-line log reported floating-fill calculations on the production plates and an invalid T65535 during unload. The editable projects contain no G-code. Re-slice with your H2S profile and check the infill, bridges and end sequence before printing.
'''
(kt/'Read me.md').write_text(s)
arch=root/'R2 heat-set deck - H2S.zip'
staged=Path(arch.name)
with ZipFile(staged,'w',ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(kt.iterdir()):z.write(f,arcname=dest.name+'/'+f.name)
with ZipFile(staged) as z:
 assert z.testzip() is None and len(z.namelist())==20
 for f in kt.iterdir():assert z.read(dest.name+'/'+f.name)==f.read_bytes()
for href in re.findall(r'\]\(([^)]+)\)',s):
 if not href.startswith('https:'):assert (kt/unquote(href)).is_file(),href
for f in kt.iterdir():
 t=dest/f.name
 if t.is_file() and f.read_bytes()==t.read_bytes():continue
 if t.exists():assert t.read_bytes()==(Path('../.working-deck-v19/kit')/f.name).read_bytes(),f
 copy2(f,t)
copy2(staged,arch)
p=root/'Read me.md'
guide=p.read_text()
key='All 12 panel joints use Ø5 × 4 mm Voron M3 inserts. If you have V19,'
addition='All 12 panel joints use Ø5 × 4 mm Voron M3 inserts. The four [integral tie bridges](Heat-set%20deck/Locations.png) are on 02. If you have the all-insert deck, [reprint only 02](Heat-set%20deck/02%20Power%20only%20-%20tie%20bridges.3mf). If you have V19,'
if key in guide:p.write_text(guide.replace(key,addition,1))
assert addition in p.read_text()
with ZipFile(arch) as z:
 assert z.testzip()==None
 for f in kt.iterdir():assert f.read_bytes()==(dest/f.name).read_bytes()==z.read(dest.name+'/'+f.name)
print('PASS',arch.resolve(),arch.stat().st_size)
