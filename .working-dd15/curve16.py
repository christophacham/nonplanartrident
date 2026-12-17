from arc16 import *
def wing(s):
 cap=(30.470505 if s==1 else 30.529918)
 def p(x,z):return cq.Vector(s*x,-31,z)
 a=p(cap-8.4,17.30);b=p(cap+.012,24.47);c=p(cap+4,24.47);d=p(cap+4,13);e=p(cap-8.4,13)
 edges=[cq.Edge.makeBezier([a,p(cap-4.3,19.08),p(cap-.04,19.78),b])]
 edges+=[cq.Edge.makeLine(i,j) for i,j in [(b,c),(c,d),(d,e),(e,a)]]
 return cq.Solid.extrudeLinear(cq.Wire.assembleEdges(edges),[],(0,4.,0))
def design():
 v=cq.Shape.importBrep('arc16.brep')
 v=v.cut(wing(-1),wing(1),tol=1e-6).clean()
 print('round',v.isValid(),len(v.Solids()),v.Volume(),len(v.Faces()))
 v.exportBrep('curve16.brep')
 return v
if __name__=='__main__':design()
