from guarded import *
from sweep import buildpath
from review import assess,setup,headers
cost=0.0
# effective XY of nozzle axis in the assembly. Axis at X -195.00378 mm with bed centred at -195.
xc=.00378;yc=250.-.00006
def part(i):
  v=np.load(['usable3.npz','usable3.npz','upper3.npz','finepass.npz'][i])
  j=[116,216,858,405][i];old=v['xy'][j];x=v['x'][j];res=[];xs=[]
  start=[xc,150.] if i==0 else [xc+100,yc] if i==3 else [xc+125,yc] if i==2 else [xc+250,yc]
  dest=[xc,yc];extra=np.sqrt(8)-2
  locs=np.vstack([buildpath([start,dest],1.25),[xc-extra,yc+extra],[xc-2,yc+2]])
  print('PATH',i,'initial',old,start,'end',locs[-3:],flush=True)
  for k,loc in enumerate(locs):
   cur=shift(x,old,loc)
   cur=opt(loc,cur,L=L0-correct(cur,loc),stages=[(30,40,50,70,80),(270,380,420,630,126)],rads=[39.5,18.4,27.])
   x=opt(loc,cur,L=L0-correct(cur,loc),stages=[(1200,1800,37000,9000,105)],rads=[39.5,18.4,27.])
   row,alerts=assess(('flat',k,loc,x))
   if alerts or k>=len(locs)-3:print('case',i,k,'nozzle',np.round(loc-[xc,-.00006],3),row[5:8].round(2),row[23:].min().round(3),alerts,flush=True)
   xs.append(x);res.append(row);old=loc
  np.savez('corner/sweep%d.npz'%i,x=xs,xy=locs)
  res=np.array(res);res[:,:2]-=[xc,-.00006]
  np.savetxt('corner/sweep%d.csv'%i,res,delimiter=',',fmt='%.5f',header=','.join(headers),comments='')
if __name__=='__main__':
 setup()
 with mp.Pool(3)as pl:pl.map(part,[0,2,3])
