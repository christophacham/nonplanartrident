from generate import *
def wing():
 g=status('web',loft('web'));s=status('liner',loft('skin'))
 g=g.fuse(box(151.05,157.92,-10,-3.2,-584.5,-521.6))
 ws=status('perforation',g.cut(*cells()))
 ws=status('laminate',ws.fuse(s,box(150.95,158.2,-3.94,3.6,-581.2,-524.3)).clean())
 fs=status('floor',loft('floor'))
 ws=status('bottom',ws.fuse(fs).clean())
 ws.exportBrep('wing.brep')
 return ws
def end():
 o=c.Shape.importBrep('../flush/crop.brep').translate((-.36,0,0))
 k=status('end',o.intersect(box(150.6,176,-10.5,11,-587,-520.0)).cut(box(159.3,165,8.3,12,-584,-574)).clean())
 k.exportBrep('key.brep')
 return k
if __name__=='__main__':
 e=end()
 w=wing()
 k=status('join',w.fuse(e).clean())
 k.exportBrep('side.brep')
