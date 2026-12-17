from run import *
def report(xy,x):
 a=np.array([examine(l,z)[0] for l,z in zip(xy,x)])
 print('min',np.round(a.min(0),3));print('max',np.round(a.max(0),3))
 bad=np.any(abs(a[:,:3])>.28,1)|(a[:,3]<33)|(a[:,4]<13)|(a[:,5]<22)|(a[:,6:12].min(1)<.05)|(a[:,12]>.245)|(a[:,13]>.45)
 print('bad',bad.sum())
 for i in np.where(bad)[0][:12]:print(i,xy[i],a[i].round(2).tolist())
if __name__=='__main__':report(table[:,1:3],np.load('fixedfull.npy'))
