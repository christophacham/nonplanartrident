from wire import *
import shutil
out=src.parent/'Direct cable drops'
shutil.copyfile(next(src.glob('67*')),out/'67 R2 from-to.csv')
url="https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/"
(out/'Read me.md').write_text(f"""# Trident R2 250 · Direct cable drops

[Main printer]({url}e1fc7d536dc0dd2fdafa8b66) · [Deck]({url}2efc08800fc2ecccfe8eed4b) · [50E]({url}b18b123bc0be1419ebc7c873) · [Electrical routes]({url}5baf74732c60b3c338fd693b) · [Guide file]({url}991b8056d929a5a548ac86d5)

The model in Main is authoritative. V38 is the recovery point before this change. The STEP files are local CAD equivalents of panels 01 and 02, with both edges of each bore rounded 0.6 mm. They reopen as one solid on 01 and five on 02, including four flush red waves. Panels 03 and 04 stay in service. Older print projects lack these holes. The STEP files use installed coordinates. For the established print orientation, put the smooth chamber face on the bed. Keep the red waves registered to the black panel as parts of the same object.

| Panel | Circuit | Centre X, Y in installed mm | Bore | Panel depth |
|---|---|---|---|---|
| 02 | Left blower, FAN1 | −373.2, 256 | 6 mm | 3 mm |
| 01 | Right blower, FAN2 | −28.5, 105 | 6 mm | 8 mm |
| 01 | Eco control and supply | −69, 366 | 8 mm | 3 mm |
| 01 | Fixed CAN and supply | −146, 366 | 8 mm | 3 mm |

All 12 routes are vertical through the material. Short approaches clear the ducts, controller ribs and rear Z mount. The left blower exits rearward and the right exits forward, inferred from the supplied photograph and orientation of the mounted 12032 housings. The bed loop and A/B corner returns retain their original openings.

The 87 entries in 67 retain their original from-to assignments. In 65, choose Custom tables → R2 Wire data. For further changes, update the existing 68 tab in place. A moved centre in 50E must also be reflected in 68. The other 75 routes keep their previous geometry. Existing ties are reused. HX344 carries USB and the toolhead supply, HX484 carries the relay control return and CAN pair, and HX485 and HX458 retain Eco power.

The 61-body static assembly test in the branch reported no interference. It covered the two panels, 12 changed wires, 12 ties, 22 neighbouring wires, rear Z bracket, two 12032 housings, covers and ducts, four bay fan housings, Eco blower and the toolhead sleeve. After merging, the guide checksum, deck feature and installed tie assignments were checked in Main. The comparison uses previous guide estimates and new Onshape route lengths. Sampled gaps use the local mesh and wire centrelines. These distances do not account for print tolerances, cable movement, insulation requirements or a sleeve around the individual conductors.

The bores are sized for individual leads. Test connector fit, bend allowance and tie access on the real parts. The tightest sampled gaps are below 0.1 mm. Review physical routing and electrical separation separately before use. No cut lengths, motion certification or power ratings are implied.
""")
with zipfile.ZipFile(out.parent/'R2 250 - Direct cable drops.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(out.iterdir()):z.write(p,p.name)
with zipfile.ZipFile(out.parent/'R2 250 - Direct cable drops.zip')as z:print(z.namelist(),z.testzip())
