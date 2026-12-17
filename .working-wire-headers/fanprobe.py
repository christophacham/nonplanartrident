import pickle,numpy as np,trimesh as tr
obs=pickle.load(open('../.working-loom/obs.pkl','rb'))
cm={}
for k in ['01 Controller and BLDC','02 Power','03 Front corner','04 Rear corner']:
 v,f=obs[k];cm[k]=tr.Trimesh(v,f,process=False)
deck=tr.util.concatenate(list(cm.values()))
def grid(x,y):
 xy=np.array([(a,b) for b in y for a in x]);p=np.column_stack((xy,np.repeat(-600,len(xy))))
 hits,ids,_=deck.ray.intersects_location(p,np.tile([0,0,1],(len(xy),1)),multiple_hits=False)
 z=np.zeros(len(xy));z[ids]=-500-hits[:,2]
 z=z.reshape(len(y),-1)
 print('x values',x)
 for v,h in zip(y,z):
  print('%3d'%v,''.join('.' if k<9 else str(int(round(k/5))) if k<44 else '*' for k in h))
if __name__=='__main__':
 grid(range(-354,-331),range(74,270,4))
 grid(range(-62,-30),range(70,258,6))
 grid(range(-330,-40,5),range(10,40,2))
