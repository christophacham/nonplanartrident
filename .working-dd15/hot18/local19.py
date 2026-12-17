from rings19 import *
if __name__=='__main__':
 main=cq.Assembly(name='00 DD19 - Installed hotends')
 for j,k in enumerate(codes):
  a=cq.Assembly(name='0%d DD18 - '%(j+1)+names[k])
  for i in group(k):add(a,i)
  main.add(a,loc=cq.Location(cq.Vector(X[k],0,0)))
 main.add(rings())
 main.export(str(dest/'00 DD19 - Installed hotends.step'),write_pcurves=False)
 print('done')
