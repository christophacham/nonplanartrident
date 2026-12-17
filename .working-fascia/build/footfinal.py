from revise import *
from math import pi,cos,sin
a=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
feet=[o.translate((195,0,0)) for o in c.importers.importStep('14A Front corners.step').val().Solids()]
kit=c.Assembly(name='Curved front corners')
def canon(s,n):
 return s if n==1 else s.mirror('YZ')
def fix():
 for i in [0,2]:
  n=-1 if i==0 else 1
  t=feet[i]
  cuts=[drill(168,0,-535,-523,3.16),drill(168,0,-524,-518,1.72),box(171.8,185.1,2.82,6,-520,-518),box(171.8,185.1,-6,-2.82,-520,-518),box(190,192.18,10.2,37,-520,-518),box(197.82,200,10.2,37,-520,-518)]
  u=t
  for ix,k in enumerate(cuts):
   u=status(str(ix),u.cut(canon(k,n),tol=0.00015))
   if not u.Solids():raise ValueError(ix)
  hand='Left' if i==0 else 'Right'
  kit.add(u.translate((-195,0,0)),name=hand+' corner',color=c.Color(.14,.14,.14))
  u.exportBrep(hand+'.brep')
  ext(u,hand)
  for k in [a[16],a[16].rotate((0,0,0),(0,0,1),90).translate((195*n,195,0)),a[11 if i==0 else 6],drill(n*195,19,-598,-530,2.45),drill(n*168,0,-548,-526,1.55)]:
   hits=u.intersect(k).Solids()
   print(hand,len(hits),[round(h.Volume(),4) for h in hits],flush=True)
 kit.export(str(out/'Front corner bodies - installed.step'))
def access():
 for nm,n in [('Left',-1),('Right',1)]:
  u=loadb(nm)
  for t in [-50,-40,-30,-20,-10,0,10,20,30,40,50]:
   theta=t*pi/180
   k=c.Solid.makeCylinder(1.5,40,(n*168,0,-544),(-n*cos(theta),sin(theta),0))
   print('Key',nm,t,round(sum(v.Volume() for v in u.intersect(k).Solids()),3))
if __name__=='__main__':fix();access()
