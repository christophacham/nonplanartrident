from restore import *
load=lambda name:c.Shape.importBrep(name+'.brep')
rear=load('oldRear')
new=rot(load('rim2').translate((-195,0,0)))
def prep():
 a=box(-353, -37,345,495,-600,-510)
 t=rear.intersect(a)
 b=new.cut(a)
 print('b',b.isValid(),solids(b),flush=True)
 q=t.fuse(*b.Solids(),tol=.0001)
 if q.clean().isValid():q=q.clean()
 print('rear',q.isValid(),solids(q),flush=True)
 export(q,'endsRev')
 for f in ['chLfoot','chRfoot','chLpad','chRpad','chassis508','chassis645','chassis499','chassis489']:
  print(f,solids(q.intersect(load(f)))[:4],flush=True)
if __name__=='__main__':prep()
