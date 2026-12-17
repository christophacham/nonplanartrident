from leads import *
from saved import flexref
from check import wrap,dist
import os
s=material()
add=s+list(staticparts())
movingcolors={0:'8699ad',2:'393f45',3:'34393d',4:'575b61',5:'b1bcc5',7:'45484d',9:'83522e',10:'a1acb6',12:'a1acb6',14:'a1acb6'}
def assembly(i):
 r,o,h=reference(i)
 lhs=[('Plate '+n,g,movingcolors.get(int(n),'565a63'))for n,g,c in plate()]+s
 res=[(n,moved(g,r,o),col)for n,g,col in lhs]
 for n,g,col in list(staticparts()):res.append((n,g.translate((0,0,h if n=='Moving tie' else 0)),col))
 res.append(('Teal rolling sleeve',flexref(r,o,h),teal))
 return res
def local(g,fn,flat):
 s=g
 if flat:
  b=bounds(s)
  s=s.translate(tuple(-b[0]))
 cq.exporters.export(s,str(out/(fn+'.step')))
 s.exportStl(str(out/(fn+'.stl')),.008,.09,relative=False)
 a=tm.load(out/(fn+'.stl'));print(fn,a.is_volume,a.extents)
if __name__=='__main__':
 export(add,'26 R2 tilting T frame',out/'26 R2 tilting T frame.step')
 for i,(n,g,c) in enumerate(add):
  b=bounds(g);mid=b.mean(0);s1=(b[1]-b[0]);print('%02d %s'%(i,n),mid.round(1),s1.round(1),flush=True)
 local(bridge(),'Bed cable stay',True)
 # Place the official rail holder in original STL orientation independently from the assembly.
 cq.exporters.export(p(6479),str(out/'WAGO holder - R2 reference.step'))
 cq.exporters.export(support(0,0).translate((0,0,335)),str(out/'Ball stud - machined reference.step'))
 export(assembly(1),'T frame and plate at level',out/'T frame - level.step')
 export(assembly(2),'T frame and plate - saved tilt',out/'T frame - saved tilt.step')
