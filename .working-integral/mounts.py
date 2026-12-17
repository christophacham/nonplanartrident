from contact import *
def sectionPad(s):
 xl=s*16.135;xu=16.13524 if s>0 else -16.13433
 b=cyl((xl,-15.62,19.445),Y,2.88,30.215)
 web=box((15.65,-15.62,17.35),(20.15,14.595,25.9),.72,'|Y')
 b=b.fuse(mirror(web,s)).cut(cyl((xl,-16.1,19.445),Y,1.76,31))
 u=cyl((xu,2.59685,71.05748),Y,2.56,11.998)
 u=u.fuse(mirror(box((16.1,2.597,66.7),(25.3,14.595,73.59),.76,'|Y'),s))
 u=u.cut(cyl((xu,-1,71.05748),Y,1.72,17))
 return b,u
if __name__=='__main__':
 mm=cmake()
 for s in [1,-1]:
  for g in sectionPad(s):test(g,mm,1)
