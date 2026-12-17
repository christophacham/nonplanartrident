from parts import *
if __name__=='__main__':start('37')
def arc90():
 return arc((-12.25,26,166),(-3.587942,26,162.412058),(0,26,153.75))
def trunk(r,off):
 return sweep([line((-34-off,26,166),(-12.25,26,166)),arc90(),line((0,26,153.75),(0,26,146.8 if not off else 149))],r)
def arch(r,off):
 return sweep([line((30.8,18.7,101.75-off),(30.8,18.7,106)),bez([(30.8,18.7,106),(30.8,18.7,122),(30,23.5,134),(24,24,141)]),bez([(24,24,141),(18,24.5,148),(6.6,26,146),(1.8,26,153+off)])],r)
def half(r,off):
 arms=arch(r,off)
 return arms.fuse(arms.mirror('YZ'),tol=.00001)
def solid():
 shape=trunk(11,0).fuse(half(7.25,0),tol=.00001)
 print('outer',shape.isValid(),len(shape.Solids()))
 air=trunk(9.55,1).fuse(half(5.95,1),tol=.00001)
 print('air',air.isValid(),len(air.Solids()))
 g=shape.cut(air,tol=.00001)
 print('diff',g.isValid(),len(g.Solids()))
 return g
if __name__=='__main__':add('Low fork and 22 mm inlet',solid(),dark,'37')
