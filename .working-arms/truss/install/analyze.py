from scan import *
print('bounds bed',hull(lift))
for i,(v,f) in fixed.items():
 b=bounds(v)
 if (b[2]<-154.8 and b[5]>-463 and b[0]<-33 and b[3]>-357 and b[1]<333 and b[4]>-8) and classify(i)!='head':
  print(i,title(i),np.round(b,1))
print('lift groups',[(hull(g),hull(g[21:30]))for g in groups])
