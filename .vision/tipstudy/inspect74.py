from probe import *
sc=scene({'cover':fixed['32_0'],'fan':fixed['31_1']})
for x in [0,2,3.5,4,5,6,7,8,9,10,11,12,13,16,19,20,21]:
 z=np.arange(12,24.501,.25);p=np.c_[z*0+x,z*0-34,z]
 y=[]
 for j in range(6):
  q,ids=shoot(sc,p,p*0+[0,1,0])
  p[:,1]+=np.where(q>50,60,q);y.append(np.where(p[:,1]>1,100,p[:,1]).round(2));p[:,1]+=.001
 print('x',x,[(a,':'.join(str(t)for t in b if t<99))for i,(a,b) in enumerate(zip(z.tolist(),np.array(y).T.tolist()))if i==0 or abs(np.array(y)[:,i]-np.array(y)[:,i-1]).max()>.72][:7])
