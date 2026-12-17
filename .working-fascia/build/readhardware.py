from readbay import *
fs=get(53).Solids()
for k,f in enumerate(fs):
 a,A,b,B,z,Z=bb(f)
 if k<10 and k not in [4,7] or ((A>-42 or a<-348) and Z<-520 and b>115 and B<277):
  f.exportBrep('fan'+str(k)+'.brep')
  print(k,bb(f),len(f.Faces()),flush=True)
