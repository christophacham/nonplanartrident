from search import *
hd=pieces()
K=wrap(tm.util.concatenate(hd['rear']))
ix=10441+np.arange(0,360,3)
def compare():
 for y in [290,294,297,300,303,306,309,312,315]:
  vals=[]
  for x in [-163.4,-160.4,-157.4,-154.4,-151.4,-148.4,-145.4,-142.4]:
   u=tm.creation.box([17.2,20.,22.]);g=sample(u,K,ix,[x,y,-310.9])
   vals.append(round(float(min(g)),2))
  print(y,vals,flush=True)
 for y in [293,295,297,299,301,303,305,307,309,311,313]:
  vals=[]
  for x in [-185,-181,-177,-173,-169,-165,-161,-157]:
   for z in range(-317,-297):
    g=sample(tm.creation.box([4,2,3]),K,ix,[x+2,y-1,z+1.5])
    if min(g)>3:break
   vals.append(z)
  print('tip',y,vals,flush=True)
compare()
