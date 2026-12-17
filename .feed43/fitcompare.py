from quality import *
def collect(i):
 f=list(Path('clips').glob('*_'+str(i)+'.npz'));ns=[];scores=[];pos=[]
 for t in f:
  v=np.load(t);r=ratings(v);ns.append(int(t.name.split('_')[0]));scores.append(r);pos.append(np.percentile(np.abs(v['er'])+v['tilt']*.034,[50,100]))
 ns=np.asarray(ns);s=np.array(scores);p=np.array(pos);u=ns[(p[:,1]>.47)|(s[:,0]<0)]
 print(i,len(ns),np.sum(s<0,axis=0),len(u),np.sort(u),np.percentile(p[:,1],[50,75,90,98]).round(2))
if __name__=='__main__':
 import sys
 for i in sys.argv[1:]:collect(i)
