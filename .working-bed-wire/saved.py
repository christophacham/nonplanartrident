from build import *
def flexref(r,o,h):
 v=lead(r,o,h)
 x=(v[0][0]+v[32][0])/2-v[16][0]
 p=controls(r,o,h,x)
 def bez(p):return cq.Edge.makeBezier([cq.Vector(*q)for q in p])
 def arc(p,q,v):return cq.Edge.makeThreePointArc(cq.Vector(*p),cq.Vector(*q),cq.Vector(*v))
 def line(p,q):return cq.Edge.makeLine(tuple(p),tuple(q))
 z=-281+h/2
 t=np.array([-248.,364.05,-344.+h])
 q=np.array([-248.,364.05,z])
 w=np.array([-305.,364.05,z])
 b=np.array([-305.,364.05,-418.])
 e=np.array([-269.95,373.3,-488.])
 segs=[bez(p[:4]),bez(p[3:]),arc(p[6],[-248.,335.55+28.5/math.sqrt(2),t[2]-28.5/math.sqrt(2)],t),line(t,q),arc(q,[-276.5,364.05,z+28.5],w),line(w,b),bez([b,[-305.,364.05,-448.],[-269.95,373.3,-456.],e]),line(e,[-269.95,373.3,-523.8])]
 path=cq.Wire.assembleEdges(segs)
 sec=cq.Wire.makeCircle(4.25,segs[0].startPoint(),segs[0].tangentAt(0))
 g=cq.Solid.sweep(sec,[],path,makeSolid=True,isFrenet=False)
 print('Sweep',g.isValid(),path.Length(),g.Volume(),flush=True)
 return g
def solids(i):
 r,o,h=reference(i)
 it=cad()
 return [(n,moved(g,r,o) if j<22 else g.translate((0,0,h)) if j>=30 else g,c)for j,(n,g,c)in enumerate(it)]+[('Bed loom - flex envelope',flexref(r,o,h),teal)]
if __name__=='__main__':
 for i,k in [(2,'15 deg'),(1,'level')]:
  its=solids(i)
  export(its,'Bed wiring - '+k,out/('Bed wiring - '+k+'.step'))
