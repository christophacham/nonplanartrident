from picture import *
for j,e in enumerate([[.28,-.88,1.22],[.03,-.85,2.4],[.0,-1,1.70],[-.12,-1,2.1],[.34,-1,2.1],[.55,-1,.99]]):
 a=combine(0,19,10.616)
 if j>=0:
  a={k:m for k,m in a.items() if not (k[0].isdigit() and int(k[0])!=14)}
  for k in list(a):
   if k[0]=='14':a[k[0],'f4b335']=a.pop(k)
 im=R.view(a,e,np.array([-342,29,-118.2]),32,(412,292),1)
 im.save(folder/('end%d.png'%j))
