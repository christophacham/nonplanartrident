from arm import *
prefix={'C':'Rear left','E':'Front left','F':'Front right','G':'Rear right'}
colours=dict(base='333f4b',metal='9aa7b5',black='1e2630',alu='55616d')
def bolt(pt,n,t,rs,rh,l,pocket,col,dia):
 # fastener envelope with radiused head and tool recess
 x=unit(np.cross(n,[.05,.08,1]))
 shaft=cyl(pt-4*n,n,rs,t+4)
 h=cyl(pt+t*n,n,rh,l)
 h=h.fillet(l*.52,[e for e in h.Edges() if np.dot(np.array(e.Center().toTuple())-pt,n)>t+l-.005])
 q=cq.Workplane(plane(pt+(t+l-pocket)*n,x,n)).polygon(6,dia).extrude(pocket+.5).val()
 return h.fuse(shaft).cut(q).clean()
def items(k,arm):
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 a,n,t,holes=interface(k);loc=plane(p,R[:,0],R[:,2]).location
 yield 'Arm',arm,colours['base']
 for j,p1 in enumerate(holes):
  yield 'M3x%d rail screw %d'%(t+4,j+1),bolt(p1,n,t,1.48,2.80,1.65,1.05,'',2.31),colours['black']
  yield 'Slot nut '+str(j+1),B(p1-3.10*n,[9.8,7.8,2.2],.55,x=Z,n=n).cut(cyl(p1-6*n,n,1.51,6)),colours['metal']
 yield 'Flat washer 12 OD',cyl(o-9*u,u,6,1).cut(cyl(o-10*u,u,3.35,4)),colours['metal']
 # nominal thread size is only a mechanical reference until a sample is measured
 yield 'Camera screw check thread',bolt(o-u,-u,8,2.99,5.25,3.4,2.26,'',4.62),colours['black']
 for name,g,c in camera():yield name,g.moved(loc),c
def add(a,k,g,c):
 assert len(g.Solids())==1 and g.isValid(),(k,len(g.Solids()))
 a.add(g.Solids()[0],name=k,color=cq.Color(*[b/255 for b in bytes.fromhex(c)]))
def assemble(rev,k):
 src=Path(rev);g=cq.Shape.importBrep(str(src/(k+'.brep')))
 parts=list(items(k,g))
 a=cq.Assembly(name=k+' frame mount')
 rows=[]
 for n,f,c in parts:
  add(a,k+' '+n,f,c);rows.append((n,*tess(f),c))
 pickle.dump(rows,open(src/(k+'.pkl'),'wb'))
 a.export(str(src/(k+' mounted.step')))
