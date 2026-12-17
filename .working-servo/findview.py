from picture import *
for j,e in enumerate([[.45,-1,-.53],[1,-1,-.16],[.83,-1,.48],[.4,-1,.24],[-.15,-1,.3],[.7,-1,-.54]]):
 a=combine(0,0,1.27)
 if j>1:
  a={k:m for k,m in a.items() if not (k[0].isdigit() and int(k[0])!=14)}
  for k in list(a):
   if k[0]=='14':a[k[0],'f4b335']=a.pop(k)
 im=R.view(a,e,np.array([-343,24,-118.2]),32,(412,292),1)
 im.save(folder/('near%d.png'%j))
