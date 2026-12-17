from mechanism import *
def export(u,base):
 a=cq.Assembly(name=base)
 v=pose(u)
 for j,(label,g,col) in enumerate(v):
  assert len(g.Solids())==1 and g.isValid(),label
  a.add(g.Solids()[0].translate(tuple(offset)),name='%02d %s'%(j+1,label),color=cq.Color(*(a/255 for a in bytes.fromhex(col))))
 file=out/(base+'.step');a.export(str(file),write_pcurves=True)
 bodies=cq.importers.importStep(str(file)).val().Solids()
 print(base,file.stat().st_size,len(bodies),flush=True)
 assert len(bodies)==len(v)
 for j,g in enumerate(bodies):
  if not g.isValid():print('invalid',j)
  assert g.isValid()
  print(j,bounds(g),round(g.Volume(),3))
 for j,n in [(13,'Crosshead'),(10,'Follower arm')]:
  if u==stroke:
   a=v[j][1]
   if j==10:a=horn()
   if j==13:a=slide()
   a.exportStep(str(out/(n+'.step')))
if __name__=='__main__':
 export(stroke,name)
 export(0,'Deployed reference - 13 mm')
if __name__=='__main__':
 g=chassis(True)
 assert len(g.Solids())==1 and g.isValid()
 g.exportStep(str(out/'Upright - insert pilot version.step'))
 print('pilot volume',g.Volume())
