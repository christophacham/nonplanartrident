from pr77 import *
def half(m):
 s=cq.Shape.importBrep('v77/C'+m+'.brep')
 g=s.cut(mount(B([0,0,-7.15],[40,40,20])))
 return mesh(g)
def section():
 return {k:half(k)for k in read('C')[0] if k!='Plate'}|{'Barrel':mesh(mount(cylZ(2.85,2.66,.25)))}
cols['Barrel']='22313d'
def mach():
 a=section();t=P+D*2.85
 im,xy=show(a,t-D*100,t,23,1300,790,8)
 print([xy(P+x*X+y*U+D*2.85)for x,y in [(0,2.83),(1.88,-1.88),(-6.15,0)]])
 im.save(work/'sec.jpg',quality=96)
if __name__=='__main__':mach()
