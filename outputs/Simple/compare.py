import numpy as np,csv
with open('Comparison.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Carriage','Case','Vertical load N','Slide position mm','Vertical motion mm','von Mises p99.9 MPa','Mesh peak MPa','Max mesh size mm'])
 for i,n in enumerate(['Left','Right','Rear']):
  base=np.loadtxt('../FullTilt/FE%d_2.0.csv'%i,delimiter=',')
  if i!=1:
   for h in [1.5,2.0]:
    stock=np.loadtxt(('ref/left' if i==0 else 'ref/rear')+'_'+str(h)+'.csv',delimiter=',')
    w.writerow([n,'Official R2',30,'',*stock[1:4].round(5),h])
  w.writerow([n,'First slider, V21',30,*base[base[:,0]==0][0,:4].round(5),2.0])
  data=np.loadtxt('Parts/A%d_2.0.csv'%i,delimiter=',')
  for row in data:
   w.writerow([n,'Simple slider',30,*row[:4].round(5),2.0])
  for t,force,j in [(0,[57.42439,57.42439,81.35122][i],1),(30,[131.3816,131.3816,156.0748][i],-1)]:
   w.writerow([n,'18 kg + 2 kg bed, %d deg, peak compression only'%t,force,data[j,0],*(data[j,1:4]*force/30).round(5),2.0])
