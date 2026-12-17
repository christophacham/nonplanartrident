from metrics import *
for name in sys.argv[1:]:
 t=table(name,False)
 print(name)
 print('slot, step, flow, speed, angle, drift')
 if len(t):
  ang=np.array([info(Path(name)/('%02d'%int(j)))[3][1] for j in t[:,0]])
  print(np.c_[t[:,[0,1,5,6]],ang,t[:,9]].round(4))
  q=t[:,5]
  print('total, deficit, CV,mean angle',q.sum(),1-q.min()/q.max(),q.std()/q.mean(),ang.mean())
