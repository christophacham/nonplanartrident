from prod import *
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE,TopAbs_EDGE,TopAbs_WIRE,TopAbs_VERTEX,TopAbs_SHELL,TopAbs_SOLID
def check(g):
 ck=BRepCheck_Analyzer(g.wrapped)
 print(g.isValid(), sorted([round(e.Length(),5) for e in g.Edges()])[:12])
 for typ in [TopAbs_SOLID,TopAbs_SHELL,TopAbs_FACE,TopAbs_WIRE,TopAbs_EDGE,TopAbs_VERTEX]:
  it=TopExp_Explorer(g.wrapped,typ)
  while it.More():
   e=it.Current();res=ck.Result(e)
   if 'NoError' not in str(list(res.Status())):print(typ,list(res.Status()),bounds(cq.Shape.cast(e)))
   it.Next()
if __name__=='__main__':
 for h in [0,3.25,6.5,9.75,13]:
  check(turn(rock(),px,pz,rockerAngle(h)))
