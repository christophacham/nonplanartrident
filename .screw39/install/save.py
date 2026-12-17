from pathlib import Path
import json,zipfile,re,shutil
from urllib.parse import unquote
d=Path('../outputs/R2 250');o=d/'Crossbow M3 option'
b='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/'
w=b+'w/3e161f1f36122bea34701aed/e/'
e='e1fc7d536dc0dd2fdafa8b66'
links='[Main printer]('+w+e+') · [Saved V29]('+b+'v/d4c18a33fc55271fc9fb8743/e/'+e+') · [39E dock]('+w+'3d9902488e6905f695368735) · [39C exploded view]('+w+'63de5353e9b9c570508791eb)'
i=Path('install')
target=o/'Main';target.mkdir(exist_ok=True)
shutil.copy2(next(i.glob('*.step')),target)
f=(o/'Source'/'39D M3 screw option.fs');new=(i/'web/mount.txt').read_text()
assert new.startswith(f.read_text())
f.write_text(new)
p=o/'Source'/'rebuild.py'
body=(i/'check.py').read_text().split('def inspect():')[1].split('\ninspect()')[0].replace("work/'39E","out/'39E")
if 'def mounted_step():' not in p.read_text():
 p.write_text(p.read_text()+"\n# 39E only, parked at the actual assembly origin.\ndef mounted_step():"+body+"\nif __name__=='__main__':mounted_step()\n")
p=o/'Read me.md'
s=p.read_text().replace('# Crossbow 39C · Standard M3 alternative','# Crossbow M3 · V29 installation and 39C bench\n\n'+links+'\n\n[Installation and fallback instructions](Main/Read%20me.md)').replace('The installed 39B dock still uses the smooth dowel. This independent bench keeps the original toolhead, cutter lever and CPAP duct.','The printer uses 39E with the original toolhead, cutter lever and CPAP duct. Tab 39C keeps the test bench separate and 39B retains the smooth dowel for rollback.')
p.write_text(s)
(target/'Read me.md').write_text(f'''# V29 · M3 Crossbow in Main

{links}

Open the assembly **00 Trident R2 250 - Nonplanar**. In Named views select **39E - M3 dock, front left**. The rigid instance in the R2 installation group holds 25 dock bodies, including the spring shown as a coil and two eyes. It contains no sample extrusion or toolhead references.

Tab 39E uses the same STEP source as 39C. In 39E, **Install M3 dock 1** places it on the front-left upright. Leave screw drop at **0 mm** for printing. Use **M3 screw option 1** in 39C to explore the 11 mm drop and complete cut sequence. Clear **Explode screw and insert** for the bench. For printing, use the [assembly and fit instructions](../Read%20me.md). The STEP here is a parked assembly reference with occupied insert seats.

The dowel dock is still available. Suppress 39E and unsuppress 39B to select it instead. For servo use, suppress both passive docks and unsuppress 36 and 37. Check the servo wiring before physical use. Avoid enabling two mechanisms at once.

Onshape reported no top-level interference with 39E in separate checks against chassis 10, toolhead 30A, hose and umbilical 42, and harness 65 at the displayed pose. The motion calculation is a separate bench study. Leave the 16 × 25 mm front-left corner clear and enter from the right only. Check actual screw length, lever wear, fit and unloaded return by hand. The M3 contact geometry changes the start and end of the press. Do not reuse a motion command from the dowel version. No printer firmware or machine settings changed.
''')
p=d/'Read me.md';s=p.read_text()
if '## Passive Crossbow in Main · V26' in s:
 a=s.index('## Passive Crossbow in Main · V26');z=s.index('## Servo fallback · V21',a)
 s=s[:a]+f'''## M3 Crossbow in Main · V29

{links}

Use named view **39E - M3 dock, front left**. The 39E installation is parked at zero drop. The original head, hose and wiring remain in place. The [guide and slider](Crossbow%20M3%20option/Read%20me.md) use standard M3×5×4 inserts. [Motion](Crossbow%20M3%20option/M3%20screw%20cycle.mp4) · [Installation and rollback](Crossbow%20M3%20option/Main/Read%20me.md)

## Dowel fallback · V26

[Saved dowel installation]({b}v/fece9b181c112ec68a0f6a9c/e/{e}) · [V24 mechanism and spring](Spring%20return%20Crossbow/Read%20me.md)

39B is suppressed in Main. Suppress 39E before restoring 39B. Tab 39 remains the original motion bench.

'''+s[z:]
 s=s.replace('| 39B | Installed front-left passive dock. Park at 0 mm drop. |','| 39B | Suppressed passive dock with smooth dowel. |').replace('| 39C | Alternate M3 screw bench. Tab 39D controls the motion and exploded view. |','| 39C | M3 screw bench. Tab 39D controls the motion, exploded view and installation. |\n| 39E | Active M3 dock on the front-left upright. Leave screw drop at 0 mm. |')
 p.write_text(s)
p=d/'Full Onshape wiring'/'Read me.md'
if p.exists():
 s=p.read_text()
 if 'Main uses passive 39B.' in s:p.write_text(s.replace('Main uses passive 39B.','Main uses passive 39E. The 39B dowel dock is suppressed.'))
for f in o.rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if not link.startswith('https:'):assert (f.parent/unquote(link)).exists(),link
shutil.copytree(o/'Source',i/'v29source',dirs_exist_ok=True)
