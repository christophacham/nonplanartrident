exec(open('fit.py').read().split(' R=routes()')[0])
for k,p in segs.items():
 if len(p)<2:continue
 q=pts(p);q=q[(q[:,0]>-31)&(q[:,1]>377)&(q[:,2]>-479)]
 if len(q):print(k,q.min(0).round(1),q.max(0).round(1))
w=np.load('wire2.npy')
for y in [58,256]:
 q=w[(abs(w[:,1]-y)<9)&(w[:,0]<-372)&(w[:,2]>-125)]
 if len(q):print(y,q.min(0),q.max(0))
for i in 'CEFG':
 for k,v,f,c in pickle.load(open('../.vision/id72/r7/'+i+'.pkl','rb'))[:1]:print(k,v.min(0),v.max(0))
