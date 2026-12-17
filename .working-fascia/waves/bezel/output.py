from pathlib import Path
import shutil,zipfile
root=Path('../../../outputs/R2 250')
pack=Path('pack')
dest=root/'Nonplanar ducts'
archive=root/'R2 Nonplanar ducts - H2S.zip'
for f in dest.iterdir():
 assert (Path('../flow/pack')/f.name).read_bytes()==f.read_bytes()
shutil.copy2(archive,'Previous offset waves.zip')
shutil.copy2(dest/'Voron LICENSE',pack/'Voron LICENSE')
txt=(dest/'Read me.md').read_text().split('\n\n')[1]
(pack/'Read me.md').write_text('''# Trident R2 250 · Center waves and accent fan covers

'''+txt+'''

The black housings have four centered waves and plain shoulders. The two red covers are identical. Their 82 mm openings leave 3 mm around the nominal 76 mm intakes. The covers are cosmetic and leave the impellers accessible.

![Installed cover and duct](Accent%20cover.png)

## Print

For existing R2 balanced ducts with the same three mounting holes, print just the red pair. Changing the artwork requires reprinting the black ducts. The STL and individual STEP files are in print orientation. The installed STEP is for assembly review.

| H2S project | Runs | Orientation | Estimate per run |
|---|---:|---|---|
| H2S - two accent covers | 1 | Both flat backs down, bevels up | 1 h 35 min · 38.7 g total |
| H2S - Nonplanar duct | 2 | Flat outer back down, waves up | 23 h 23 min · 480.6 g |

Both editable projects use ASA, 0.4 mm nozzle, 0.2 mm layers, four walls, five top and bottom layers, 40% gyroid and no supports. The covers use a 4 mm outer brim and the duct uses 6 mm. Bambu Studio completed both trial slices with zero support time and no plate warnings. Its command-line log flagged T65535 during AMS unload. Reslice for your printer, plate and spools. No machine G-code is included.

## Shared screws

![Fan mounting](Fan%20mounting.png)

1. Check that your fan has the 32.2 mm through bosses shown here. The upper left and both lower screws line up when viewed from the intake with the outlet up.
2. Seat the fan with its existing exhaust seal and route the wires through the open side slot. Place the cover flat against the fan with its beveled face toward the bed. **Remove the former 2 mm washer stacks.** The 2.4 mm cover takes their place.
3. Use three M3 × 40 button-head screws per side. Each screw passes through the cover and fan into a flush M3 heat-set insert in the duct. Nominal projection is 5.4 mm into a 6.1 mm blind hole. Check the actual screw projection, especially if your fan has thinner tabs. Only 0.5 mm of material separates the bottom of the hole from the outside of the print.
4. Both sides use the same print. Rotate the opposite assembly 180° about the vertical axis. Support the blower when removing a cover because the screws secure both parts.

The existing insert seats are unchanged. The original notes specify 5.7 mm-long inserts in Ø4.10 mm pilots. Compatibility with 5 mm OD × 4 mm Voron deck inserts has not been established. Check your insert's recommended pilot before installation.

![Exploded assembly](Exploded%20view.png)

## Edit and verify

In **40 Balanced twin 12032**, edit **R2 Nonplanar duct waves 1** for the logo and **R2 accent fan covers 1** for the thickness, inlet diameter and screw visibility. Suppress the cover feature to remove both covers and their fastener references. **01 Colors** controls the accent color and the color swap. The supplied print files use the default dimensions and colors.

Onshape reported no interferences within the 12 selected cooling parts. Both exported ducts retain their original fan pockets and air passages. The screw models are simplified and the inserts are illustrated only. A conservative box around each cover and its screw heads cleared the bed by at least 16.1 mm across 2,161 sampled mid-stroke poses from level to 30° tilt. The installed 15° pose gave 27.5 mm. Separate holder height samples also cleared these boxes. This check excludes loose wiring, vibration, thermal movement, manufacturing tolerances and full-stroke combinations. Physical fit and airflow are untested.
''')
for file,folder in [('H2S - Nonplanar duct.3mf','slice'),('H2S - two accent covers.3mf','red')]:
 with zipfile.ZipFile(pack/file) as a,zipfile.ZipFile(Path(folder)/'studio.3mf') as b:
  assert a.testzip()==None and not any(k.endswith('.gcode') for k in a.namelist())
  assert all(a.read(k)==b.read(k) for k in b.namelist() if not k.endswith('.png'))
with zipfile.ZipFile('accent.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(pack.iterdir()):z.write(f,f.name)
with zipfile.ZipFile('accent.zip') as z:
 assert z.testzip()==None and len(z.namelist())==13
 for f in pack.iterdir():
  if f.name!='Voron LICENSE':shutil.copy2(f,dest/f.name)
shutil.copy2('accent.zip',archive)
with zipfile.ZipFile(archive) as z:
 assert all(z.read(f.name)==f.read_bytes()for f in dest.iterdir())
 print(z.namelist())
ref=root/'Read me.md'
raw=ref.read_text()
new=raw.replace('Use **Nonplanar ducts** for the asymmetric waves and the [fan mounting diagram](Nonplanar%20ducts/Fan%20mounting.png). Print the same part twice. **R2 Nonplanar duct waves 1** changes both sides together.', 'Use **Nonplanar ducts** for the center-only waves and [shared fan screws](Nonplanar%20ducts/Fan%20mounting.png). Print two identical black ducts and one [plate of two accent covers](Nonplanar%20ducts/H2S%20-%20two%20accent%20covers.3mf). The covers replace the washer stacks. **R2 accent fan covers 1** controls both covers and the six screw models.').replace('rounded wave cover and Eco cradle and clamp','rounded wave cover, 12032 fan covers, Eco cradle and clamp')
if new!=raw:ref.write_text(new)
