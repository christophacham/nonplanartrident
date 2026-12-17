from repos import *
from cut import *
for k in sys.argv[1:]:
 g=rd(k);m=mm(g,.017,.15);m.export(k+'.stl');print(k,box(g),g.isValid(),len(g.Shells()))
 for h in {'X1':[21.27,17,10,5,3.9,2,0,-3,-7,-12,-15,-30,-40],'X0':[-57.89,-55,-53,-49,-44],'G0':[-25.745,-21.9,-5,0,15,25,41], 'T24':[60.8,58]}.get(k,[]):
  print(h,' '.join(','.join('%g'%v for v in t.round(2)) for t in sections(m,h) if t[2]>.8)[:172])
