from revise import *
A=[(150.6,-524.2),(158.72,-524.2),(158.72,-532.45),(164.6,-535.84),(164.6,-554.07),(158.72,-557.46),(158.72,-578.5),(150.6,-578.5)]
B=[(157.4,-532.0),(161,-532.0),(170.3,-537.37),(171.1,-538.75),(171.1,-551.16),(170.3,-552.54),(161,-557.91),(157.4,-557.91)]
def fill():
 return [face(a,b,[(i*x,z) for x,z in p]) for i in (1,-1) for p,a,b in [(A,3,10),(B,-3.94,5)]]
def closed(v):
 r=status('closed',v.fuse(*fill()).clean())
 assert r.isValid() and len(r.Solids())==1
 return r
if __name__=='__main__':
 t=loadb('carrier')
 q=closed(t)
 print('shells',len(q.Shells()),flush=True)
 q.exportBrep('closed.brep');ext(q,'closed')
 for n,k in enumerate(q.cut(t).Solids()): show(n,k)
