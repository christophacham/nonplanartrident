from stats import *
def buildpath(pts,step=5):
 xy=[np.array(pts[0])]
 for p in pts[1:]:
  xy.extend(np.linspace(xy[-1],p,max(2,int(np.ceil(norm(np.subtract(p,xy[-1]))/step))+1))[1:])
 return np.array(xy)
saved=[125,122.451]
# full perimeter including the nominal front-left corner for measurement only
main=[saved,[125,0],[0,0],[0,250],[250,250],[250,0],[125,0],[250,0],[0,250],[0,0],[250,250],[125,125],saved]
safe=[saved,[250,0],[16,0],[16,25],[0,25],[0,250],[250,250],[250,0],[0,250],[0,25],[16,25],[25,25],[250,250],[125,125],saved]
def route(locations,start=None,ref=True,L=L0,stages=None):
 if stages is None:stages=[(5,13,7,7,73),(77,105,91,121,82),(270,360,680,580,110)]
 seq=[];t0=time.time();loc=locations[0];x=opt(loc,seed(0),L) if start is None else start
 slow=0
 for i,uv in enumerate(locations):
  q=shift(x,loc,uv)
  if i: x=opt(uv,q,L,stages)
  s,p=examine(uv,x,L)
  if max(abs(s[:3]))>.18 or min(s[3:6]/[35,14,23])<1 or s[6:12].min()<.2 or max(s[12:])>.16:
   x=opt(uv,x,L,[(25,35,46,35,185),(210,340,720,620,300)])
   s,p=examine(uv,x,L);slow+=1
  if i%40==0 or min(s[6:12])<0 or max(abs(s[:3]))>.45:
   print(i,uv.round(1),s.round(2).tolist(),round(time.time()-t0,1),slow,flush=True)
  seq.append(x);loc=uv
 return np.array(seq)
if __name__=='__main__':
 name=sys.argv[1];step=float(sys.argv[2]);pts=main if name=='all' else safe
 xy=buildpath(pts,step)
 x=route(xy);np.savez(name+'.npz',xy=xy,x=x);report(xy,x)
