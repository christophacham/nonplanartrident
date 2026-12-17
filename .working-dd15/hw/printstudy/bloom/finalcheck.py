from run import *
from validate import tool
from collections import Counter
centers=setup()
def evaluate(s,a,park=0):
 t,d,R,w,world,dz,sl=points(centers,s,np.array([a]))
 z=-205.449-world[0,2]-9*ease(2*park)
 x,y=world[0,:2]-[-195,153.251]
 x+=(109-x)*ease(2*park-1)
 place(tool,o=np.array([x-195,y+153.251,-204.809]))
 return t,d,z,x,y,dz,sl
def shapes(t,d,z,x,y):
 yield from pairs(t,d,z,(x,y))
 yield 'bed-tool',bed,tool
 for i,h in enumerate(holders):
  yield 'beam-holder'+str(i),h,beam
  yield 'gantry-holder'+str(i),h,xy
  yield 'holder-bottom'+str(i),h,bottom
 yield 'carriage-side',carriage,sides
 yield 'tool-side',tool,sides
 yield 'tool-fix',tool,fixed
 yield 'tool-xy',tool,xy
 place(ends,o=np.array([0,y,0]))
 yield 'head-idlers',tool,ends
 yield 'holder-plate',plate,bottom
ends=pack([v for v in chassis if 157<=v[0]<=260])
bottom=pack([v for v in chassis if 391<=v[0]<=435 and v[0] not in (391,406,421)])
if __name__=='__main__':
 n=int(sys.argv[1])
 counts={};mins={}
 envelope=[]
 tot=int(M/.3+1)
 for i in range(tot*n+1+20):
  tn=min(i/n,tot)
  s=max(0,(tn-1)*.3)
  p=max((i-tot*n)/20,0)
  t,d,z,x,y,dz,sl=evaluate(s,tn*2*pi,p)
  envelope.append([tn,t,d,z,x,y,*(z+dz),*sl])
  for name,a,b in shapes(t,d,z,x,y):
   if test(a,b):counts.setdefault(name,[]).append(i/n)
   elif i%(n*20)==0 or abs(s-114)<.1 or p==1:
    if name not in ('bed-tool','tool-fix','tool-xy'):mins[name]=min(mins.get(name,(1e6,)),(distance(a,b),i/n))
  if i%(100*n)==0:print(i/n,list(counts.keys()),flush=True)
 print('Ranges',np.min(envelope,axis=0).round(2),np.max(envelope,axis=0).round(2))
 print('Counts',[(k,len(v),v[0],v[-1]) for k,v in counts.items()])
 print('mins',{k:(round(v[0],3),round(v[1],2)) for k,v in mins.items()})
 np.savetxt('poses.csv',envelope,delimiter=',',fmt='%.4f',header='turn,tilt,heading,lift,tool_dx,tool_dy,z_fl,z_fr,z_rear,slide_fl,slide_fr,slide_rear',comments='')
