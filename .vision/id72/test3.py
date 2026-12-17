from arm import *
from PIL import Image,ImageDraw,ImageFont
def font(sz):
 return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-SemiBold.ttf',sz)
def inspect(rev):
 from scipy.spatial import ConvexHull
 im=Image.new('RGB',(1650,1220),'#f0f4f6');pen=ImageDraw.Draw(im)
 cams=list(camera())
 for j,k in enumerate('EFGC'):
  p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
  upper,lower,sa,sb,l1,l2=dims[k]
  tr=plane(p,R[:,0],R[:,2]).location
  ax=np.stack([d-s*A,Z-s*Bs],1)
  zOff=[360,227,327,306][j]
  scale=4.26 if j<2 else 5.1
  offset=np.array([80+830*(j%2),zOff+(j//2)*610])
  pen.text((offset[0]-53,offset[1]-zOff+25),k,font=font(26),fill='black')
  def xy(v):return [tuple(i)for i in np.array(v)*[scale,-scale]+offset]
  def proj(v):return (v-o)@ax+[L,0]
  def poly(v,col):pen.polygon(xy(v[ConvexHull(v).vertices]),fill=col)
  wp=profile(k,rev)
  poly2=np.array([wp.positionAt(t).toTuple()[:2]for t in np.linspace(0,1,480)])
  pen.polygon(xy(poly2),fill='#12344f')
  if rev>1:
   for wire in windows(k,rev):
    v=np.array([wire.positionAt(t).toTuple()[:2]for t in np.linspace(0,1,200)])
    pen.polygon(xy(v),fill='white')
  g=cq.Shape.importBrep('r'+str(rev)+'/'+k+'.brep')
  print(k,'valid',g.isValid(),len(g.Solids()),'volume',round(g.Volume()),flush=True)
  for name,h,c in cams:
   gg=h.moved(tr);v,_=tess(gg)
   if name not in ['Case','Electronics','Front cap','Rear cap','Lens hood','Mount shoe','Focus ring','Zoom ring','Receiver']:continue
   v=proj(v);poly(v,'#b4c7ce'if name!='Mount shoe'else '#fa8a22')
  for x,h in enumerate([upper,lower]):
   y=h-o[2];pen.line(xy(proj(np.array([a+Z*h-n*6,a+Z*h+n*40]))),fill='red',width=4)
   for length in [25,200]:
    tool=cyl(a+Z*h+n*6,n,2.55,length)
    if g.intersect(tool).Volume()>.001:print(' tool clash',x,length,flush=True)
  for name,h,c in cams:
   hh=h.moved(tr)
   if min(np.minimum(box(g)[1],box(hh)[1])-np.maximum(box(g)[0],box(hh)[0]))>.00001:
    q=g.intersect(hh);vol=q.Volume()
    if vol>.001:
     print(' camera clash',name,vol,box(q),flush=True)
     poly(proj(tess(q)[0]),'#b90008')
  for name,p1,r,l in [('bolt',o-u*9,3.,12),('washer',o-u*9,6.0,1),('head',o-u*13,5.4,4),('key',o-u*55,3,42)]:
   m=cyl(p1,u,r,l)
   poly(proj(tess(m)[0]),'#fdb758')
   if g.intersect(m).Volume()>.001:print(' bolt clash',name,g.intersect(m).Volume())
  im.save('exam%d.png'%rev)
if __name__=='__main__':inspect(int(sys.argv[1]))
