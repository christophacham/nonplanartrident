from inspection import *
name=sys.argv[1]
a=cq.importers.importStep(name+'.step')
parts=a.val().Solids();print('count',len(parts),flush=True)
for j,s in enumerate(parts):
 b=bounds(s); size=b[3:]-b[:3]
 print(j,*np.round(b,3),'size',*np.round(size,3),flush=True)
 if name=='sherpa' or max(size)<52:s.exportBrep(name+'direct'+str(j)+'.brep')
