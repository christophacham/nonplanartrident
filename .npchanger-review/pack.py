from pathlib import Path
import csv,shutil
out=Path('../outputs/R2 250/Toolchanger review')
shutil.copyfile('Lift.mp4',out/'A - Lift cycle.mp4')
shutil.copyfile('Tray.mp4',out/'B - Slide cycle.mp4')
shutil.copyfile('/tmp/npindxref/results.csv',out/'INDX 1.19 angle check.csv')
shutil.copyfile('/tmp/npgeom/samples.csv',out/'Core extraction samples.csv')
def data(p):return {r[0]:r for r in list(csv.reader(open(p)))}
e=data('/tmp/npgeom/results.csv');f=data('/tmp/npgeom/offset.csv');s=data('summary.csv')
names={'B':'Bambu H2S / H2D','H':'HeatCore Air'}
notes={'B':'Existing R2 reference. Confirm actual sock, latch, lead exit and heat shield. Almost no angular margin.','Z':'V6 model. Check supplied TZ nozzle shape before ordering multiples.','H':'Air estimate based on ALPS body without probe hardware. Confirm exact Lite variant.','M':'MZE plus V6 reference, standard block sock. Verify extender stack.','P':'Original HF reference has open surfaces. Measure lead bends.','X':'Source body has a validity warning. Verify the tip stack.','G':'Raised fan to 60.5 mm for this concept to avoid lead contact. Needs thermal and mount checks.','R':'Existing straight lead reference clashes. New lead route needed.'}
keys='BZHMPXGEAVR'
with open(out/'Clearance by hotend.csv','w',encoding='utf-8-sig')as fp:
 w=csv.writer(fp)
 w.writerow(['Priority','Hotend','Seat to tip (mm)','DD20 previous assembly (deg)','V9 plus bare hotend, 0.75 mm rim (deg)','V9 plus bare hotend, 0.20 mm vertical gap (deg)','Minimum gap at 20 degrees (mm) without margin','Core to V9 withdrawal gap (mm)','New cartridge hardware to V9 withdrawal gap (mm)','Smallest combined sampled gap (mm)','Status'])
 d0={r['Hotend']:r for r in csv.DictReader(open('../outputs/DownDraft20/DD20 - Measurements.csv',encoding='utf-8-sig'))}
 for i,k in enumerate(keys):
  a=e[k];b=f[k];new=s[k][1] if k in s else ''
  w.writerow([i+1 if i<7 else '',names.get(k,a[1]),a[2],d0[a[1]]['Assembly slope deg'],round(float(a[16]),3),round(float(b[6]),3),round(float(b[2]),4),round(float(a[23]),4),new,round(min(float(a[23]),float(new)),4) if new else '',notes.get(k,'Additional core and duct check only.')])
