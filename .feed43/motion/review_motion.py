import csv,sys,numpy as np
for name in sys.argv[1:]:
 d=np.loadtxt(name+'.csv',delimiter=',',skiprows=1)
 print(name,len(d))
 for j,h in enumerate(next(csv.reader(open(name+'.csv')))):
  if j<2:continue
  mi,ma=d[:,j].argmin(),d[:,j].argmax()
  print(j,h,'%.3f'%d[mi,j],d[mi,:2].round(1),'%.3f'%d[ma,j],d[ma,:2].round(1))
