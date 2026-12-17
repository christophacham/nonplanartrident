from corrugate import *
e=h[-1]
w=[];vprev=None
for i in range(161):
 p=e.positionAt(i/160);v=e.tangentAt(i/160)
 # circles framed consistently
 r=8.45+1.05*(.5-.5*cos(2*pi*i/4))
 pl=cq.Plane(origin=p.toTuple(),normal=v.toTuple(),xDir=(0,1,0))
 w.append(cq.Workplane(pl).circle(r).val())
d=cq.Solid.makeLoft(w)
solid=sweep([e],7.5)
print('skin',d.isValid(),d.Volume(),len(d.Solids()),bounds(d),flush=True)
b=d.cut(solid)
print('bottom',b.isValid(),b.Volume(),len(b.Solids()),flush=True)
if b.isValid() and len(b.Solids())==1:
 save(b,'ribslow')
 g=read('ribs_upper').fuse(b)
 print('union',g.isValid(),g.Volume(),len(g.Solids()),flush=True)
 if g.isValid() and len(g.Solids())==1:save(g,'ribs2')
