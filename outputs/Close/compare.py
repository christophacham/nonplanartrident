from pathlib import Path
import numpy as np,csv
with open('Comparison.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Carriage','Revision','Vertical load N','Slide position mm','Equivalent ball movement mm','von Mises p99.9 MPa','Mesh peak MPa','Max mesh size mm'])
 for i,n in enumerate(['Left','Right','Rear']):
  for rv,root in [('V28','prior'),('V29','Parts')]:
   p=Path(f'{root}/A{i}_2.0.csv')
   if not p.is_file() and i==1 and rv=='V28': continue
   a=np.loadtxt(p,delimiter=',')
   for r in a:w.writerow([n,rv,30,*r[:4].round(5),2])
