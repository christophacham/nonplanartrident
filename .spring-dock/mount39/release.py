from pathlib import Path
import shutil
w=Path('mount39');d=Path('../outputs/R2 250');o=d/'Spring return Crossbow';m=o/'Main';m.mkdir(exist_ok=True)
for f in [*w.glob('*.step'),*w.glob('*.fs')]:shutil.copy2(f,m/f.name)
site='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/'
base=site+'w/3e161f1f36122bea34701aed/e/'
assembly=base+'e1fc7d536dc0dd2fdafa8b66'
version=site+'v/fece9b181c112ec68a0f6a9c/e/e1fc7d536dc0dd2fdafa8b66'
dock=base+'42c45fc11f0b39ae12793d0c'
bench=base+'1f16b22564d83a9543df7888'
links=f'[Main printer]({assembly}) · [Saved V26]({version}) · [Installed dock · 39B]({dock}) · [Motion bench · 39]({bench})'
(m/'Read me.md').write_text(f'''# V26 · Passive Crossbow in Trident Main

{links}

In the main assembly, open Named views and select **39B - Passive dock, front left**. The 24 dock bodies are a rigid instance in the R2 installation group. The dock sits on the inside of the front-left post and uses the original servo mounting datums. No test frame or toolhead sections are included. The main DownDraft and the CPAP duct are unchanged.

In **39B**, **Install passive dock 1** sets the pin drop. Leave it at 0 mm for normal motion. Preview up to 11 mm only when checking clearance. The separate **39** bench provides synchronized lever and head motion. The two studios use the same imported source. The FeatureScript in this folder includes both commands. The STEP is a parked reference in printer coordinates. Use the [V24 build files](../Read%20me.md) to fabricate the dock.

The MG90S dock in 36 and the motor lead and clips in 37 are suppressed. To restore that setup, suppress 39B and unsuppress 36 and 37 in the assembly. The broader wiring model in 62 retains its original provisions.

Onshape reported no top-level interference between 39B and chassis 10. The larger Onshape check did not finish. An independent comparison of the parked dock with the available centered head and carriage, CPAP bundle and routed harness meshes found no overlap in their modeled positions. These are static checks. The earlier bench motion study still applies. Allow 16 × 25 mm at the front-left, enter from the right only and verify the actual spring and release before powered motion. The CAD change does not configure the machine.
''')
p=d/'Read me.md';s=p.read_text()
if '## Passive Crossbow bench · V24' in s:
 a=s.index('## Passive Crossbow bench · V24');b=s.index('## Crossbow C in Main · V21',a)
 s=s[:a]+f'''## Passive Crossbow in Main · V26

{links}

Use named view **39B - Passive dock, front left**. The installed V24 dock is parked at 0 mm drop. The original head remains unchanged. Tab 39 is the separate motion bench. The servo dock in 36 and its lead in 37 are suppressed. [Installation and rollback](Spring%20return%20Crossbow/Main/Read%20me.md) · [Spring and print files](Spring%20return%20Crossbow/Read%20me.md) · [Motion](Spring%20return%20Crossbow/Full%20toolhead.mp4)

'''+s[b:]
 s=s.replace('## Crossbow C in Main · V21','## Servo fallback · V21').replace('| 36 | Crossbow C pivot and stop. Pin parked at 0 mm drop. The motion feature is in 36A. |','| 36 | Suppressed MG90S alternative. The motion feature is in 36A. |').replace('| 37 | Internal servo lead with four clips under the upper-left rail and two inside the rear-left upright. |','| 37 | Suppressed servo lead and six internal clips. |')
 line='| 38 | Separate comparison of four mounted cutter mechanisms. 38A controls the comparison only. |'
 if '| 39B |' not in s:s=s.replace(line,line+'\n| 39 | Passive dock test bench with head and frame references. 39A holds both motion and installation features. |\n| 39B | Installed front-left passive dock. Park at 0 mm drop. |')
 p.write_text(s)
p=o/'Read me.md';s=p.read_text()
if 'V26 installation' not in s:
 s=s.replace('The passive dock is a trial assembly in tab 39. The printer still uses the servo in 36.', 'The V24 bench stays in tab 39. The [V26 installation](Main/Read%20me.md) adds the passive dock in 39B to the main printer and suppresses the servo in 36 and its dedicated lead in 37.')
 p.write_text(s)
print([p.name for p in m.iterdir()])
