from geo import *
from scipy.interpolate import CubicSpline
import shutil,zipfile,csv
dest=R2/'MultiHead Zero'
src=dest/'Source'
wg=R2/'WAGO 413'
old=Path('before');old.mkdir(exist_ok=True)
if not (old/'MultiHead Zero').exists():shutil.copytree(dest,old/'MultiHead Zero')
if not (old/'WAGO 413').exists():shutil.copytree(wg,old/'WAGO 413')
for path in Path('output').glob('*'):
 shutil.copy2(path,dest/path.name)
 if '413' in path.name:shutil.copy2(path,wg/path.name)
for n in ['Probe','Signal','Rail']:shutil.copyfile(n+'.png',dest/(n+'.png'))
shutil.copyfile('Signal.png',wg/'Both holders.png')
for n in ['armfinal','ftest','finalfit4','lastrecord4','reachfinal','wagolog','installed-screen.txt']:
 if (src/n).exists():shutil.move(src/n,old/n)
for n in ['rec','reachlog','sweep.log','installed.log','fglog']:shutil.copy2(n,src/(n+'.txt'))
s=Path('geo.py').read_text().replace('from basecheck import *','')
s=s[:s.index('def unused():')]+s[s.index('def side():'):]
(src/'geo.py').write_text(s)
g1=np.load('lowMount.npy');g2=np.load('forward413.npy')
head=np.c_[np.r_[0,np.repeat(np.arange(1,31),360)],np.r_[0,np.tile(np.arange(360),30)]]
table=np.c_[head,g1,g2]
np.savetxt(dest/'Rear arm gaps.csv',table,delimiter=',',header='Tilt deg,Heading deg,Mount to FL lower bound mm,Mount to FR lower bound mm,Mount to rear lower bound mm,413 to FL lower bound mm,413 to FR lower bound mm,413 to rear lower bound mm',fmt='%.4f',comments='')
np.savetxt(wg/'Forward clearances.csv',np.c_[head,g2],delimiter=',',header='Tilt deg,Heading deg,FL lower bound mm,FR lower bound mm,Rear lower bound mm',fmt='%.4f',comments='')
ref=(old/'MultiHead Zero/Read me.md').read_text()
intro='''# MultiHead Zero · Lower mount, forward WAGOs

[Onshape Main bed](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [Updated probe source](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/20809fc733de38981c1e8de8) · [H2S project](H2S%20-%20MultiHead%20Zero.3mf)

The measured height from the top of the spring-steel sheet to the top of the ball is **9.0 mm**, down from 16.4 mm. The revised adapter shifts the sensor 7.4 mm down, 6 mm outward and 2 mm forward in the bed frame. Measure an additional surface coating or sheet separately.

The three unused 221-413 connectors, their carrier, both screws and both nuts moved 80 mm toward the front of the printer. The left two-port bank retains its position and wiring. In tab 20 choose **Mellow - lower mount and forward WAGOs** under Named views.

![The revised assembly from below](Signal.png)

'''
s=intro+ref[ref.index('## Fit prototype'):ref.index('## Motion checks')]
s=s.replace('One M3 × 8 socket screw with one 2020 M3 slot nut, plus integral registration key','Two M3 × 18 socket screws and two M3 2020 slot nuts. Seat the printed key in the slot.')
s+='''## Installation references

Measure along rail G from its front cut end, where it meets crossbar F. The two WAGO M5 × 10 screw centres are 24.59 and 110.59 mm from that end. The Mellow mount uses M3 slot nuts at 169.2 and 192.2 mm. Verify the screw lengths, the insert seating and the working clearance of the plug and leads on the actual parts. The new adapter and signal stay are both in the print project. The spare WAGO holder does not require reprinting. The two forward WAGO STEP files are installed references. In Onshape the source in 28 retains the original datum. Feature 29 applies the 80 mm move once.

## Clearance and calibration

The measurement from the re-exported spare bank to the nearest part of the Mellow assembly is **27.15 mm**, previously 1.16 mm. The closest gap to the T-joint screw in the level fit study is 2.89 mm. The revised Mellow assembly and the rear arm cleared by at least 2.81 mm across 10,801 sampled orientations, including 10.18 mm in the saved 15° pose. The spare bank stayed at least 12.04 mm clear of the arms in that screen. The [orientation data](Rear%20arm%20gaps.csv) uses conservative bounding volumes for distant parts and a refined mesh check for small gaps. All levers are closed. No full-machine or tolerance certification is implied.

**Keep the bed supported during cold checks.** With the bed level, the ball centre is at (−163.4, 294.5, −274.4) mm in assembly coordinates. The nozzle cannot reach this point at normal Y travel. In the 18° rear-up study at heading 270° the ball centre moves into the reachable area. The rigid toolhead model cleared the bracket and bed for the top and four upper-cap approaches with about 2.27 mm of carriage stroke left for the lowest sampled side approach. An approach at the ball equator can hit the heater assembly first. Verify switch travel under tilt, true travel limits, cable clearance, the specific nozzle and the real ball diameter. Never use these assembly coordinates as machine commands. Calibration motion and firmware are unchanged.

[Sensor and bracket](Probe.png) · [Underside](Signal.png) · [View along the rail](Rail.png)

The two STL files test-sliced together on the H2S with a 0.4 mm nozzle, 0.20 mm layers, ASA, four walls and 26% gyroid. Bambu Studio estimated 9.35 g and 50 min 37 s including preparation, with zero supports and no plate warnings. Its parser logged T65535 in the stock AMS unload sequence. The 3MF is editable. Re-slice for the printer before use. No machine toolpath is supplied.

'''
s+=ref[ref.index('## Sources and rebuild'):ref.index('## Final check')].replace('and python-fcl ','').replace('The STEP file','The 29M STEP file')
s+='\n## Wire lengths\n\n'+ref[ref.index('| Wire | Sensor and stay'):].replace('146.6 mm','146.9 mm').replace('138.8 mm','139.0 mm')
(dest/'Read me.md').write_text(s)
s=(old/'WAGO 413/Read me.md').read_text()
s=s.replace('directly across from the wired two-port holder','80 mm farther forward than the original option, away from the probe and its cable stay').replace('104.59 and 190.59','24.59 and 110.59').replace('Two-port connectors on the left, three-port connectors on the right','The unwired three-port bank forward of the cable stay')
s=s[:s.index('The bed has 206 parts')]+'The shifted holder moves with the tilting rail. The wired two-port holder remains independent.\n\n'+s[s.index('## Print one part'):]
s=s[:s.index('## Checks and source')]+'''## Placement references

[Level](Forward%20WAGO%20413%20-%20level.step) · [Saved 15° tilt](Forward%20WAGO%20413%20-%20saved%20tilt.step) · [Arm clearance samples](Forward%20clearances.csv)

The new location clears the Mellow assembly by 27.15 mm in the exported model. The nearest sampled lower bound to the three Z arms is 12.04 mm. The sampled clearance check covers 10,801 orientations through 30°. It excludes travel under load, heat and open levers. Use the forward snapshots for installation. The earlier 28 STEP, 15° snapshot and Fit samples.csv describe the prior location. They are retained as original source references. Tab 29 applies the shift to tab 28. Avoid applying the 80 mm twice.

The [carrier source](Source/holder.py) and the printable part are unchanged. The M5 hardware references come from Voron Trident R2. See [Voron LICENSE](Voron%20LICENSE).
'''
(wg/'Read me.md').write_text(s)
idx=R2/'Read me.md';s=idx.read_text();a=s.index('## Three-port WAGO option in Main');b=s.index('[See both holders]',a)
s=s[:a]+'''## Lower Mellow mount and forward WAGOs

The Mellow ball stands 9 mm above the spring steel in the bed frame. Calibration still requires a rear-up bed pose in the current model. The three unused 221-413s sit 80 mm farther forward along the right side of the centre rail. The wired left bank stays in place.

[Probe and bracket](MultiHead%20Zero/Read%20me.md) · [Updated H2S project](MultiHead%20Zero/H2S%20-%20MultiHead%20Zero.3mf) · [Probe package](R2%20250%20-%20MultiHead%20Zero.zip)

'''+s[b:];idx.write_text(s)
a=Path('../deliver.py').read_text()
a=a[a.index('# Save the analytic'):a.index("gg=np.load('mmgaps")].replace('../.working-bed-electrical/', '../../.working-bed-electrical/').replace("np.load('cores.npy')","np.load('../cores.npy')").replace('18,270,16.64','18,270,24.30')
exec(a)
for fold in [dest,wg]:
 archive=shutil.make_archive(str(R2/('R2 250 - '+fold.name)),'zip',R2,fold.name)
 z=zipfile.ZipFile(archive);assert z.testzip()==None
 print(fold.name,len(z.namelist()))
