import numpy as np,pickle,glob,csv
R={}
for row in csv.DictReader(open(glob.glob('../outputs/R2 250/MultiHead Zero/68*')[0])):
 R.setdefault(row['ID'],[]).append([float(row[k]) for k in ('X','Y','Z','Radius')])
for k,p in R.items():
 a=np.array(p)
 if max(a[:,2])>=-500 and min(a[:,2])<=-500:
  print(k, ' '.join(str(q[:3].round(1).tolist()) for q in a if q[2]>=-511 or False) if k in ['LP','RP','EC1','EV1','K02','M0A1','M1A1','A32','M2A1','M3A1','M4A1'] else a[0,:3].round(1))
print(len(R))
