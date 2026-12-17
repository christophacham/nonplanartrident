import numpy as np,pickle
pieces=pickle.load(open('pieces.pkl','rb'))
scene,meshes,col=pickle.load(open('main.pkl','rb')); matched=np.load('matching.npy')
bb=np.load('geom.npy')
def boxes():
 for i,(n,b,v,f,m) in enumerate(pieces):
  k=np.where((np.max(bb[matched,:3]-b[:3],axis=1)<.035)&(np.max(b[3:]-bb[matched,3:],axis=1)<.035))[0]
  if i in matched:yield int(np.where(matched==i)[0][0])
  elif len(k):yield int(k[0])
  else:yield -1
mp=np.array(list(boxes()))
def classify(i):
 if i>=len(mp):return 'frame'
 b=bb[i];n=pieces[i][0]
 if mp[i]>=0:return 'lift'
 if n>561:return 'head'
 if b[5]<-485:return 'low'
 if b[2]>-195:return 'over'
 if b[2]<-480 and b[5]>-270:return 'duct'
 if b[1]>315:return 'back'
 return 'other'
if __name__=='__main__':
 print('extra',np.unique(mp[np.isin(np.arange(len(mp)),matched,invert=True)],return_counts=True))
 for i,(n,b,v,f,m) in enumerate(pieces):
  lab=classify(i)
  if lab in ('duct','other','back') or lab in ('head','over') and b[2]<-160: print(lab,i,n,len(f),*np.round(b,1),scene[n][2][-1][:42])
 from collections import Counter
 print('shapes',Counter(classify(i)for i in range(len(mp))))
 print('chassis',sum(i>731 for i in scene))
 for i in [16,47,78,20,51,82]:print('color',i,np.unique(pieces[matched[i]][4]),col[int(pieces[matched[i]][4][0])]['name'])
