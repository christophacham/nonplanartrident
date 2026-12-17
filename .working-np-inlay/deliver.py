from pathlib import Path
import zipfile,shutil
out=Path('../outputs/R2 250/Nonplanar deck')
url='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
shutil.copyfile('../../nonplanarslicer.com/public/licenses/fonts/dm-sans.txt',out/'DM Sans license.txt')
shutil.copyfile(out.parent/'Source/Voron LICENSE',out/'Voron LICENSE')
(out/'Read me.md').write_text(f"""# Nonplanar · Trident R2 250 deck

[Main assembly]({url}e1fc7d536dc0dd2fdafa8b66) · [50 BLDC tie deck]({url}2efc08800fc2ecccfe8eed4b) · [50D branding feature]({url}5c5d59996f22dc2174824321)

Use the **50 - Nonplanar deck branding** named view in the assembly. Shaded without edges makes small letters easier to read. Onshape’s branding feature sets each design independently. Double-click **Nonplanar deck branding 1** in 50 to reposition or hide either inlay. The four contours follow the printer accent by default and the lettering stays white. Suppress the feature to return to the original four panels. V33 is the pre-branding checkpoint.

## Print the two replacement panels

Open **Nonplanar - 02 and 03 - H2S AMS.3mf** as a project. It contains two aligned multipart objects. Keep the flat chamber faces down, maintain the grouping and leave the inlays in position. The lettering reads correctly when viewed from the finished face. Keep 01 Controller and BLDC and 04 Rear corner from the existing heat-set deck.

| H2S project filament | Material | Use |
| --- | --- | --- |
| 1 | Black ASA | Both panel bodies |
| 2 | Red ASA | 62 mm four-wave mark on 02 Power |
| 3 | White ASA | 116 mm nonplanarslicer.com on 03 Front corner |

Match the project filaments to the installed spools. The supplied project uses a 0.4 mm nozzle, a 0.20 mm layer height, a 4 mm brim, build-plate-only supports and a prime tower. Slice again after selecting your actual materials and build plate. The inlays occupy the first three layers and leave 2.4 mm of the existing 3 mm skin behind them. The colour is part of each print.

## Checks

Bambu Studio 2.9.2.65 returned success without a plate warning for the H2S test slice. The estimate was 12 h 52 min for both pieces and 314.79 g total including process material. Extrusion paths intersected all four wave sections and all 20 separate white outlines on layers 1 through 3. Assembly coordinates and source geometry preserve the cable ties and the Voron M3 heat-set joints. Onshape found no interferences across the four panels and 24 colour bodies. A physical test print is still pending.

The two panel STEP files are editable snapshots in installed coordinates. The 50C STEP contains only the artwork bodies. The curves follow the [Nonplanar site mark](https://nonplanarslicer.com/assets/fnps-BK5L07x6.svg) in a single accent colour. The domain uses DM Sans at weight 690 with adjusted spacing for printability.
""",encoding='utf-8')
pack=out.parent/'Nonplanar - branded deck and H2S project.zip'
with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED)as z:
 for f in sorted(out.iterdir()):z.write(f,'Nonplanar deck/'+f.name)
with zipfile.ZipFile(pack)as z:print(z.testzip(),len(z.namelist()),pack.stat().st_size)
