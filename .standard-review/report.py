from pathlib import Path
import csv,shutil
dest=Path('../outputs/R2 250/Standard extruder screen')
dest.mkdir(exist_ok=True)
shutil.copyfile('sweep.csv',dest/'Nebula sweep.csv')
with (dest/'Placement screen.csv').open('w') as new:
 writer=csv.writer(new)
 writer.writerow(['Drive','Yaw deg from motor rear','Base above nozzle mm','Upper CPAP Y','Lower arcs','Receiver','Latch hardware','Dock','Beam','Shaft at 198 mm lift','Lower arcs during pickup incl seated','Lower arcs vs neighbouring tool during pickup'])
 rows=[]
 for row in Path('fit.log').read_text().splitlines():
  if 'box' in row:continue
  n,r,z,*hits=row.split()
  rows.append([n,r,z]+['overlap' if v in hits else 'clear' for v in ['header','duct','receiver','latch','cradle','beam','shaft']]+['overlap' if any(t in hits for t in ['duct','duct-in'])else 'clear','overlap' if 'duct-nbr'in hits else 'clear'])
 assert len(rows)==48
 writer.writerows(rows)
 print('All overlaps with upper Y',sum(q[3]=='overlap' for q in rows))
 print('Nebula paired duct clears: ',[q[:3]for q in rows if q[-2:]==['clear']*2])
