from pathlib import Path
import shutil
out=Path('../outputs/DownDraft17')
prev=out.parent/'DownDraft16'
for f in (prev/'R2 250').iterdir():
 if f.is_file() and not f.name.startswith('32 '):shutil.copyfile(f,out/'R2 250'/f.name)
shutil.copyfile(prev/'DD16 - upper hardware.step',out/'DD16 - upper hardware.step')
notes=(prev/'Read me.md').read_text()
txt='''# DownDraft 4010 · V17 rounded cover

[Previous V16](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/6df17f2e6d572c7cc51c63a8/e/a7ff85bbf95e998897680908)

**Upgrading V16** — print just one rounded cover. Use the face-down STL or the editable H2S project. Reuse the V16 hardware, both DD13 ducts, the fans and the silicone sock. Fit two M3 heat-set inserts at the top of the new cover. The lower bores remain plain.

## Option B

The two mirrored curves meet in a smooth central arch. A 0.40 mm bevel continues around the lower edge. The narrowest visible rim beside either screw measures about 1.58 mm. The 5 mm lower seats and the fan opening are unchanged.

The cover alone reaches a modeled all-direction cone of 22.54° versus 27.33° for V16. The sock still limits both assemblies to 20.15°. The new lip clears that cone by about 1.75 mm vertically at its closest point. This is a static geometric comparison using the modeled nozzle rim. It does not establish a safe bed angle. Check your real nozzle length, fitted sock and travel before use. Without the sock, the new cover now limits clearance ahead of the bare hotend.

'''
txt+=notes[notes.index('## Hardware and fit'):notes.index('## Files')].replace('| V16 |','| V17 |').replace('STEP with V16','STEP with V17').replace('stock and V16','stock and V17').replace('The cover STEP reopens','The V17 cover STEP reopens').replace('Both lower mounts','As in V16, both lower mounts')
txt+='''## Files

- **DD17 - H2S.3mf** and **DD17 - print face down.stl** are alternatives for the same cover. The ASA trial estimated 59 min 46 s and 11.06 g. Re-slice with your own filament and printer profile.
- **DD17 - rounded cover.step** replaces the V16 cover in toolhead coordinates. Use that one part when the rest of the hardware is already present. The optional **DD17 - mounting set.step** also includes the two M3×40 models. The upper hardware file is unchanged.
- **DD17 - assembled toolhead.glb** is for visual inspection. Use the STEP for dimensions.
- **R2 250** contains the same toolhead in the full printer coordinate system. Only file 32 changes from V16. The full-printer Onshape document is separate and was left unchanged.
'''
(out/'Read me.md').write_text(txt)
