from openrear import *
from trunk import plan
def grip(q):
 # Short land at the rear face, taper into the inner edge.
 def lip(x,X,z,sign,d=2):
  return across(x,X,[(10,z-sign),(10,z+sign*d),(9.2,z+sign*d),(7.0,z-sign*.2),(7.0,z-sign)])
 adds=[lip(-78.6,78.6,-527.4,-1),lip(-73.4,73.4,-583.4,1,1.6)]
 for side in [-1,1]:
  adds += [lip(*span(side,78.6,147.15),-524.98,-1),
           lip(*span(side,74,150.6),-579.02,1),
           plan(-575.7,-524.98,[(side*x,y) for x,y in [(148,10),(145.15,10),(145.15,7.5),(148,7.5)]])]
 k=status('wider',q.fuse(*adds).clean())
 cuts=[drill(i*109.5,5.5,-583,-577,3.3 if i<0 else 2.23) for i in [-1,1]]
 k=status('clearance',k.cut(*cuts).clean())
 print('shells',len(k.Shells()),'face',[(f.Area(),bb(f)) for f in k.Faces() if f.Area()>100 and bb(f)[2]>9.999])
 return k
if __name__=='__main__':
 name=sys.argv[1]
 u=grip(loadb('b06black' if 'black' in name else 'back06'))
 u.exportBrep(name+'.brep')
 ext(u,name)
