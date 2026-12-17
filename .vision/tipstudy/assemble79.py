from fresh79 import *
import ezdxf
def add(a,n,g,c):
 assert g.isValid() and len(g.Solids())==1,n
 a.add(g.Solids()[0],name=n,color=cq.Color(*[j/255 for j in bytes.fromhex(c)]))
def verify(path,n):
 objects=cq.importers.importStep(str(path)).solids().vals()
 assert len(objects)==n and all(g.isValid() for g in objects)
 print(path.name,'valid solids',len(objects),flush=True)
 return objects
def printpart(g,path):
 m=mesh(g,.007,.1);print(path.name,'mesh',m.is_volume,m.body_count,m.extents,m.volume,flush=True)
 assert m.is_volume and m.body_count==1
 m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,X));m.apply_translation(-m.bounds[0]);m.export(path)
 m=tm.load(path);assert m.is_volume and m.body_count==1
def make():
 g=build()
 kit=[('Cover',g,'de2b1b')]+list(hardware())
 for name,u,c in kit:
  assert u.isValid()and len(u.Solids())==1
  u.exportBrep(str(work/(name+'.brep')))
 old=dst.parent/'78 DownDraft M3/78 Cover with EZON and hardware.step'
 unchanged=cq.importers.importStep(str(old)).solids().vals()
 a=cq.Assembly(name='79 Single screw')
 for name,u,c in kit:add(a,name,u.translate(tuple(datum)),c)
 for i,u in enumerate(unchanged[1:5]):add(a,'Upper '+str(i+1),u,'969fa8' if i%2==0 else 'c29344')
 for i,u in enumerate(unchanged[11:]):add(a,'EZON '+str(i+1),u,'0b7982' if i==0 else 'ffda61' if i in range(5,16,2) else '3c4858')
 w=dst/'79 Assembly.step';a.export(str(w));verify(w,44)
 g=build(True);g.exportBrep(str(work/'_print.brep'))
 path=dst/'79 Printable cover.step';g.translate(tuple(datum)).exportStep(str(path));verify(path,1)
 printpart(g,dst/'79 Cover.stl')
 sample=g.intersect(box(-12.2,12.2,-34,-8,5,22.34)).clean();assert len(sample.Solids())==1
 printpart(sample,dst/'79 Fit sample.stl')
 u=strip();p=dst/'79 Strap.step';u.exportStep(str(p));st=verify(p,1)[0]
 assert abs(st.Volume()-list(hardware())[-2][1].Volume())<.001
 p=dst/'79 Strap.dxf';cq.exporters.exportDXF(cq.Workplane('XY').newObject([u]).section(.5),str(p))
 f=ezdxf.readfile(p)
 for e in f.modelspace():
  for k in (['start','end'] if e.dxftype()=='LINE'else ['center']):
   x,y,z=e.dxf.get(k);e.dxf.set(k,(x,y,0))
 f.saveas(p)
 from ezdxf import bbox
 s=ezdxf.readfile(p).modelspace();print('DXF size',bbox.extents(s).size)
 assert len(s.query('CIRCLE'))==1 and np.allclose(bbox.extents(s).size,[18.5,6.,0])
if __name__=='__main__':make()
