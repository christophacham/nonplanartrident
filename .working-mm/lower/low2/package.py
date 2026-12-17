from geo import *
import shutil,json,csv,zipfile,re
from urllib.parse import unquote
dest=R2/'MultiHead Zero'
src=dest/'Source'
wg=R2/'WAGO 413'
for f in list(Path('output').glob('*'))+list(Path('../output').glob('Forward*')):
 shutil.copyfile(f,dest/f.name)
 if '413' in f.name:shutil.copyfile(f,wg/f.name)
for n in ['Probe','Signal','Rail','Side']:shutil.copyfile(n+'.png',dest/(n+'.png'))
shutil.copyfile('Signal.png',wg/'Both holders.png')
g=Path('geo.py').read_text().replace('from basecheck import *','')
g=g[:g.index('def unused():')]+g[g.index('def side():'):]
(src/'geo.py').write_text(g)
for n in ['rec','reachlog','sweep.log','installed.log','fglog']:
 q=src/(n+'.txt')
 if q.exists():shutil.move(str(q),'old-'+n)
for n in ['stocklog','prooflog','fit2','cableslog','rec2','contactlog','sweep2','installed.log']:shutil.copyfile(n,src/(n+'.txt'))
gg=np.load('lowMount.npy');wg1=np.load('../forward413.npy')
tt=np.c_[np.r_[0,np.repeat(np.arange(1,31),360)],np.r_[0,np.tile(np.arange(360),30)]]
np.savetxt(dest/'Rear arm gaps.csv',np.c_[tt,gg,wg1],delimiter=',',header='Tilt deg,Heading deg,Mount to FL lower bound mm,Mount to FR lower bound mm,Mount to rear lower bound mm,413 to FL lower bound mm,413 to FR lower bound mm,413 to rear lower bound mm',fmt='%.4f',comments='')
t=Path('../../deliver.py').read_text()
t=t[t.index('# Save the analytic'):t.index('gg=np.load')].replace('../.working-bed-electrical/','../../../.working-bed-electrical/').replace("np.load('cores.npy')","np.load('../../cores.npy')").replace('18,270,16.64','21,270,24.458')
exec(t)
read=(dest/'Read me.md').read_text()
read=read.replace('**9.0 mm**, down from 16.4 mm. The revised adapter shifts the sensor 7.4 mm down, 6 mm outward and 2 mm forward in the bed frame.','**1.0 mm**, down from 16.4 mm originally and 9 mm in the intermediate study. The revised ball centre is 41.6 mm to the right of the G rail centreline and 16.2 mm behind the edge of the sheet.').replace('Two M3 × 18 socket screws and two M3 2020 slot nuts. Seat the printed key in the slot.','Two M3 × 12 socket screws in recessed seats and two M3 2020 slot nuts. Seat the printed keys in the slot.').replace('2.81 mm','2.91 mm').replace('10.18 mm','7.64 mm')
read=read.replace('−163.4, 294.5, −274.4','−153.4, 299.0, −282.4').replace('18° rear-up','21° rear-up').replace('with about 2.27 mm of carriage stroke left for the lowest sampled side approach.', 'in the local geometry test. Onshape regenerated this pose with 228 parts. The saved 15° display pose remains unchanged. Always return to a single repeatable pose when comparing nozzle offsets. The signal was modelled as a dedicated calibration input. It has not been commissioned as a homing switch.')
read=read.replace('9.35 g and 50 min 37 s','13.58 g and 1 h 06 min 38 s').replace('146.9 mm','159.4 mm').replace('139.0 mm','151.5 mm')
read=read.replace('## Motion checks','## Motion checks').replace('## Clearance and calibration','''## Why one millimetre

![Local side view, normal to the bed rail](Side.png)

The [Trident R2 CAD](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) places its stock shaft top at −216.4595 mm and the flex sheet at −216.7500 mm, a nominal 0.2905 mm difference. Its shaft length depends on the installation. [Page 185](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/VTr2-20260624/Manual/Assembly_Manual_Trident.pdf#page=185) requires separation from the bed. The [SexBolt instructions](https://mods.vorondesign.com/mods/hartk1213/Voron2.4_SexBolt_ZEndstop) describe bushing projection above the housing. Neither source gives an installed height for the MultiHead Zero. The target here is based on the [fixed-mount Nudge guidance](https://github.com/zruncho3d/nudge/blob/main/INSTRUCTIONS.md) and the measured nozzle geometry. Confirm free height above the actual coated sheet, switch actuation and tip travel with the actual hardware.

## Clearance and calibration''')
read=read.replace('## Sources and rebuild','''## Geometry test only

The reference nozzle plane was Z −205.449 mm. For a 21° rear-up bed at heading 270°, the ball axis was at X −153.4 and Y 263.20 in CAD. The test used a 24.458 mm centre lift for top contact and 25.108 mm for the side check. The rear carriage reached +68.11 mm within the study’s +90 mm station limit. The test sampled four approaches from 8 mm away to about 3.18 mm from the axis. In that case, contact was on the modelled nozzle tip, near the upper cap. The closest sampled nozzle assembly gap to the sheet was 10.12 mm. The model assumes a rigid 10 mm ball and no switch deflection. Real trigger travel changes these numbers. This is a CAD check, not an operating sequence. Approach with a tilted target can introduce direction-dependent bias, and this test does not demonstrate repeatability or accuracy. Never copy these positions into firmware.

For normal level printing the ball begins at Y 294 mm, behind the sheet edge at Y 282.8. For other nonplanar poses check paths against the whole moving envelope. Only the installed reference tool and the sampled approach pose were checked for tip contact. No extra toolhead, clip, printed-object or full loom sweep is implied.

## Sources and rebuild''')
read=read.replace('This is a CAD check, not an operating sequence.','Keep these geometry checks separate from any operating sequence.')
(dest/'Read me.md').write_text(read)
idx=R2/'Read me.md';s=idx.read_text().replace('The Mellow ball stands 9 mm','The Mellow ball stands 1 mm');idx.write_text(s)
for path in [wg,dest]:
 for link in re.findall(r'\]\(([^)]+)\)',(path/'Read me.md').read_text()):
  if '://' not in link:assert (path/unquote(link)).exists(),link
 archive=shutil.make_archive(str(R2/('R2 250 - '+path.name)),'zip',R2,path.name)
 with zipfile.ZipFile(archive)as z:
  print(path.name,len(z.namelist()),z.testzip());assert not any(n.endswith('.gcode')for n in z.namelist())
