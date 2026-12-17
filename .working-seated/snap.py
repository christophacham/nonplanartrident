from setup import *
init(sys.argv[1])
for y in [130,276,158,246]:
 for k,o in R.items():
  p=detailed(o,.125)
  x=-203 if y in [130,276]else -342
  sel=(abs(p[:,1]-y)<.15)&(abs(p[:,0]-x)<8)&(p[:,2]<-508)
  if sel.any():print(y,k,p[sel][0].round(1),o['diameter'])
