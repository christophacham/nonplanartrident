from structure import *
for k in [0,2]:
 g=formed(k)
 print('fork',k,flush=True)
 for x in ([-78,-68,-63,-61,-60,-59.01,-58.99,-52,-45]if k==2 else [-55,-49,-46,-43,-41,-39.01,-38.99,-35])+[-30,-24,-20,-16,-13,-11.03,-10,-8,-4,0]:
    a=g.intersect(box(x,x+.003,-50,50,-50,50))
    data=[bounds(b)[:,1:].round(2).ravel() for b in a.Solids()]
    print(x,data,flush=True)
 print('Z vertical hardware')
 for n,geo,col,m,j in common():
    if m=='z' and j==k:
        loc=moving(geo.translate(tuple(-eyes[k])),basis(k).T,np.zeros(3))
        print(n,bounds(loc).round(2).ravel())
