from util import *
def box(x,X,y,Y,z,Z):return c.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def trim(old):
 v=old.translate((195,0,0)).cut(box(-180,180,-110,-10,-600,-510)).cut(box(-153,153,-12,12,-579,-524.98)).clean()
 print(len(v.Solids()))
 for i,e in enumerate(v.Solids()):show(i,e)
 return v
if __name__=='__main__':
 v=trim(load(51)[0])
 v.exportBrep('trimmed.brep')
 for i,f in enumerate(v.Faces()):
  b=bb(f)
  if b[0]>-150 and b[1]<150 and f.Area()>22:print(i,*b)
