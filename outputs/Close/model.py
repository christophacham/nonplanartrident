from gap_estimate import estimate
import numpy as np,csv
with open('Pull study.csv','w') as f:
 w=csv.writer(f);w.writerow(['Assumed temp C','Gap mm','Br T','Minimum predicted N','Maximum predicted N','Minimum at inward mm','At level N'])
 for t in [20,70]:
  b=1.3*(1-.0012*(t-20))
  for g in [.25,.35,.5,.6,2.65,3.05]:
   xs=np.linspace(-11.39,28.,82);vals=np.array([estimate(g,19.25+x,Br=b,n=20) for x in xs])
   row=[t,g,round(b,4),round(vals.min(),4),round(vals.max(),4),round(xs[vals.argmin()],3),round(estimate(g,Br=b,n=24),4)]
   print(row);w.writerow(row)
for g in [.25,.60]:estimate(g,19.25,Br=1.222,n=20,verify=True)
