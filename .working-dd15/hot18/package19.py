from pathlib import Path
import zipfile,os,shutil
from pypdf import PdfReader
out=Path(os.getenv('ROOT'))/'outputs'
a=out/'DownDraft18'; d=out/'DownDraft19'
old=(a/'DD18 - Fit notes.md').read_text()
s=old.replace('V18 fit study','V19 installed clearance').replace('beb3fb8c2322a2b263dc1ef5','7210323b74c25c9d6e0d690d')
s=s[:s.index('In the master assembly')]+'''In the master assembly, use Front and Zoom to fit. The four heads share a mounting frame. Each teal clearance ring is centered on its installed nozzle. Hide **05 DD19 - Installed clearance rings** to turn off all guides, or expand the group to hide one at a time. The angles describe the complete toolhead with the sock fitted. The colored solids are visual guides, excluded from the mass and clearance calculations. The PDF is a static drawing with front, right, underside and tip views.
 
[V18 archive with separate hotends](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/beb3fb8c2322a2b263dc1ef5/e/2841e0ff091a1883019e26ca)

### Guide positions

Each spoke centerline starts on a 0.75 mm radius in the plane of the installed tip and reaches a 38 mm radius ring. The 0.58 mm diameter stroke is for visibility. Guide Y is zero. Coordinates below are in mm in the master assembly.

| Head | Tip X | Tip Z | Ring center Z |
|---|---:|---:|---:|
| Bambu | −153.000 | −0.640 | 13.027 |
| Dragon HF | −50.964 | 0 | 8.151 |
| Chube Compact | 51 | 0 | 10.608 |
| Rapido UHF | 153 | 0 | 14.805 |

'''+s[s.index('### What changed'):]
s=s.replace('00 DD18 - Four hotends.step','00 DD19 - Installed hotends.step').replace('333 solid occurrences including the lower row and guides','268 solid occurrences including the four guides').replace('DD18 - Side by side.glb','DD19 - Installed hotends.glb').replace('DD18 - Hotend comparison.pdf','DD19 - Installed clearance.pdf').replace('DD18 - Measurements.csv','DD19 - Measurements.csv').replace('Use the [DD13 source files](../DownDraft13/)','Use the project’s DD13 source files').replace('three alternate holesets','three alternate mounting patterns')
(d/'DD19 - Fit notes.md').write_text(s)
shutil.copyfile(a/'DD18 - Measurements.csv',d/'DD19 - Measurements.csv')
p=PdfReader(next(d.glob('*.pdf')))
assert len(p.pages)==1 and 'Installed nozzle clearance' in p.pages[0].extract_text()
f=out/'DownDraft19.zip'
with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for j in sorted(d.iterdir()):z.write(j,'DownDraft19/'+j.name)
with zipfile.ZipFile(f) as z:
 print('CAD package',len(z.namelist()),'files',f.stat().st_size,'bytes',z.testzip())
