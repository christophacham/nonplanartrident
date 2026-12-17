import shutil,zipfile,os
from pathlib import Path
r=Path(os.environ['R']);o=Path(os.environ['C'])
p=Path('new/Read me.md')
s=Path('original/Read me.md').read_text()
s=s.replace('**Revision note.**','''The removable lid now has the same four NonplanarSlicer waves as the side fans and toolhead. The 23.94 × 19.45 mm mark sits at the centre of the previous three slashes. Each groove is 0.6 mm deep with 2.0 mm of solid backing. The screw positions, pinstripes, slot and other four prints are unchanged. The renders darken the grooves for clarity. Use a single filament.

[Replacement lid STL](Print%20STLs/01%20Full%20length%20cover.stl) · [Lid STEP](CAD/01%20Full%20length%20cover.step) · [Tilted bed with lid](Installed%20cover.png)

![NonplanarSlicer wave on the removable lid](Wave%20detail.png)

**Revision note.**''')
s=s.replace('The **Teal bed harness 1** feature now follows the cover in tab 20. It adds the plate leads, connector references, flexible sleeve, ties and five unconnected bay tails.', 'The **R2 tilting T frame 1** feature carries the active harness. The older **Teal bed harness 1** feature remains suppressed.')
s=s.replace('157.92 g, 5 h 17 min 50 s','157.90 g, 5 h 18 min 14 s').replace('Y 34.8–282.4 mm','Y 34.0–282.4 mm').replace('The end script matches the installed H2S template exactly.', 'The project omits the printer start and end tones. At three sample positions, all four recesses appeared as separate contours in layers 1–3 and closed on layer 4.').replace('The H2S print project is unchanged.', 'The source script needs [the four outlines](Source/NonplanarSlicer%20wave.brep) in the same folder.')
p.write_text(s)
for f in sorted(Path('new').rglob('*')):
 if not f.is_file() or '__pycache__' in f.parts:continue
 sub=f.relative_to('new');pre=Path('original')/sub
 if pre.exists() and f.read_bytes()==pre.read_bytes():continue
 target=o/sub
 if pre.exists():assert target.read_bytes()==pre.read_bytes() or target.read_bytes()==f.read_bytes(),sub
 shutil.copy2(f,target)
 print('updated',sub)
zfile=r/'R2 250 - Inside bed cable cover - H2S.zip'
with zipfile.ZipFile('ready.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(o.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,f.relative_to(r))
with zipfile.ZipFile('ready.zip')as z:
 assert not z.testzip()
 print(len(z.namelist()))
Path('ready.zip').replace(zfile)
p=r/'Read me.md';s=p.read_text()
insert='## Inside bed cable cover in Main\n\n'
if 'Inside%20bed%20cable%20cover/Wave%20detail.png' not in s:
 assert s.count(insert)==1
 p.write_text(s.replace(insert,insert+'The [four NonplanarSlicer waves](Inside%20bed%20cable%20cover/Wave%20detail.png) are recessed 0.6 mm into the removable lid. [Print only the replacement lid](Inside%20bed%20cable%20cover/Print%20STLs/01%20Full%20length%20cover.stl) or use the [whole H2S plate](Inside%20bed%20cable%20cover/H2S%20-%20Inside%20cover%20-%20one%20plate.3mf).\n\n'))
