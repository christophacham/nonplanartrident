from pathlib import Path
s=Path('fresh78.py').read_text().split("if __name__")[0]
s=s.replace("78 DownDraft M3","79 Single screw camera").replace("'v78'","'v79'")
s=s.replace(' for i in [-1,1]:\n  p=np.array([i*span',' for i in [-1]:\n  p=np.array([i*span')
s=s.replace(' g=seatCut(g,pr);g=apertures(g,pr)',' g=seatCut(g,pr);g=apertures(g,pr);g=g.fuse(optic(receiver())).clean()')
s=s.replace(' strip=b([0,deck+.5,depth],[20.10,6.84,1.0],3.10,x=X,n=Y)',' strip=b([-.25,deck+.5,depth],[19.5,6,1.0],.65,x=X,n=Y)').replace("for i,k in [(-1,'Left'),(1,'Right')]:","for i,k in [(-1,'Left')]:")
s+="""
def receiver():
 # Closed arch in the print. Straight slot through X, two webs, rounded outer edges.
 x1=5.35;x2=8.15
 a=b([(x1+x2)/2,deck+.765,depth],[8.98,4.23,x2-x1],.83,x=Z,n=X)
 a=a.chamfer(.21,None,end(a,0,x1)+end(a,0,x2))
 # Tongue slot, 0.25 above the bar, 0.25 on either side.
 cut=box(x1-1,x2+1,deck-.01,deck+1.25,depth-3.25,depth+3.25)
 feed=cq.Solid.makeLoft([cq.Workplane(pl([xx,deck+.60,depth],Z,X)).rect(w,h).val() for xx,w,h in [(x1-.1,7.21,1.97),(x1+.33,6.49,1.25)]],True)
 return a.cut(cut,feed).clean()
def strip():
 return b([-.25,0,.5],[19.5,6,1.0],.65).cut(cyl([-span,0,-1],Z,1.68,3))
"""
Path('fresh79.py').write_text(s)
