from pathlib import Path
import zipfile,shutil
r=Path('../outputs/R2 250')
d=r/'42B Braided umbilical'
(d/'Read me.md').write_text("""# Dual 4010 · Braided umbilical · V45

In [00 Trident R2](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66), select **DownDraft → Dual 4010**. Expand 30B then 42B. V44 is the pre-routing checkpoint.

## Fit set

- One rear saddle, one M5 × 10 button-head screw and one matching M5 2020 slot nut. The saddle keys into the inner face of rear extrusion D. Screw centre is 54.4 mm right of printer centre as viewed from the front. The cable drops 17 mm left of the screw. Check screw engagement and T-nut seating in the actual profile. The side window accepts a narrow retention tie around the saddle and sleeved cable. Leave it loose enough to avoid compressing the cable. Tie is not drawn.
- Black expandable braid around the existing 6 mm cable from the SHT36 boot through the rear saddle. Model length about 528 mm, nominal finished diameter 8 mm. Measure the installed sleeve and allow for end finishing, expansion and slack before trimming. CAD represents the outside envelope with a smooth hollow solid.
- Three identical red guides, 6 mm wide. The 8.6 mm seat goes on the braid and the 4.9 mm seat allows the 4 mm PTFE tube to slide. Pitch 11 mm. Approximate clip centres along the cable are 124, 191 and 260 mm from the toolhead boot. Print one test clip first. Check that the tube slides freely and the braid does not snag. No spring strip.
- Keep the same spool, tube, umbilical, rear entry and lower cable restraint. The 910 mm tube has two parked shapes in CAD. 42A carries the original CPAP feed, 42B carries the 4010 feed. The air hose and its clips are inactive with Dual 4010. The STEP file contains the nine new or repositioned solids only. The shared cable and spool stay in 00.

## Checks and limitations

The nine-body STEP reopened valid. Both STLs are single closed bodies in print orientation, millimetres. The centred clearance screen gave about 0.19 mm minimum between clips and nominal braid, 0.34 mm to PTFE, and 2.56 mm between the tube and braid. Contacts at the extruder inlet and boot had no positive volume in a solid check. The mesh check flagged the slot nut against the rail. The matching R2 2020 section showed no positive overlap in a separate solid check. Check the real parts before use.

The loops are rigid parked references. The full XY sweep, fatigue, drag, material temperature limits and braid stiffness have not been tested. Check travel unpowered with the lid fitted, especially the rear corners and direction reversals. Verify that the cable carries no pull at the plug and neither line sags onto the gantry or catches the belts. Do not assume the earlier CPAP motion results apply.
""")
shutil.copy2(r/'Source/Voron LICENSE',d/'Voron LICENSE')
for f in [r/'Read me.md',r/'DownDraft Bambu/Read me.md']:
 s=f.read_text();a=s.index('\n')
 note='\n\n## V45 · Dual 4010 routing\n\nThe shared folder retains the electrical cable, rear anchor and spool. The CPAP tube and filament now follow 42A. Dual 4010 activates 42B with black sleeve, rear saddle, three paired guides and the alternate feed path. [Fit notes and files]('+('../' if f.parent!=r else '')+'42B%20Braided%20umbilical/Read%20me.md). Earlier V43 counts and routing notes are historical.\n'
 if 'V45 · Dual 4010 routing' not in s:f.write_text(s[:a]+note+s[a:])
z=r/'V45 - Dual 4010 braid and clips.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED)as f:
 for p in sorted(d.glob('*')):f.write(p,p.name)
with zipfile.ZipFile(z)as f:print(f.testzip(),f.namelist())
