from shell import *
def bridge():
 p=top(1.72)
 pp=[rim(101,24.72,39.48,-.08,14.42,3.22,2.87),rim(106,24.66,39.38,-.08,14.48,3.22,2.9)]
 pp+=[poly(*s) for s in p[2:]]
 side=loft(pp)
 sp=socket(97.23,102.2,0)
 side=side.fuse(sp)
 u=trunk(11,146.8,34).fuse(side,side.mirror('YZ'),tol=1.e-5)
 stem=box((-7,27.86,149.5),(7,47,158.0),1.6,'|Y')
 seat=box((-10.4,43.55,146.2),(10.4,52.3,160.85),1.85)
 clear=box((-8.31,45.64,143),(8.31,50.34,159.22),.46)
 slot=box((-11,36.9,149.95),(11,39.3,153.8),.65,'|X')
 relief=cyl((-58,18,166),X,14.30,39.7).rotate((0,18,0),(0,18,1),-44)
 anchor=stem.fuse(seat).cut(clear).cut(slot).cut(relief)
 print('skin',u.isValid(),len(u.Solids()),flush=True)
 g=u.fuse(anchor).cut(read(home/'passupper9'),tol=1.e-5).clean()
 print('Crown',g.isValid(),g.Volume(),len(g.Solids()),len(g.Shells()),flush=True)
 return g
if __name__=='__main__':
 g=bridge();save(g,home/'crown')
 m=mesh(g);m.export(home/'crown.stl');print(m.is_volume,m.euler_number,m.bounds)
 test(g,verbose=1)
 for k in ['shellE']:
  a=read(home/k)
  print('Junction',a.intersect(g).Volume(),a.distance(g))
