from prod import *
def export(parts,stem,shift):
 a=cq.Assembly(name=stem)
 for j,(n,g,c) in enumerate(parts):
  b=g.translate(tuple(shift))
  assert b.isValid() and len(b.Solids())==1,n
  a.add(b.Solids()[0],name=f'{j+1:02d} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
  bd=bounds(b)
  print(j,n,np.round((bd[:3]+bd[3:])/2,4),round(g.Volume(),4))
 f=project/(stem+'.step')
 a.export(str(f),write_pcurves=True)
 shapes=cq.importers.importStep(str(f)).val().Solids()
 assert len(shapes)==len(parts) and all(g.isValid() for g in shapes)
 print('valid',f,len(shapes),f.stat().st_size)
def single(g,n,axis):
 g.exportStep(str(project/(n+'.step')))
 v=g.rotate((0,0,0),axis,-90 if axis==Y else 90)
 v=v.translate(tuple(-bounds(v)[:3]))
 f=project/(n+'.stl')
 v.exportStl(str(f),tolerance=.009,angularTolerance=.1,relative=False)
 m=tm.load(f)
 print(n,m.is_volume,m.extents,len(m.split()))
 assert m.is_volume and len(m.split())==1
if __name__=='__main__':
 export(poseC(13),mount_name,offset)
 export(poseC(0),'C - lowered reference',offset)
 export(harness(),wire_name,np.zeros(3))
 single(body(True),'C - bracket with insert pilots',Y)
 single(arm_pair()[0][1],'C - slotted rocker - fit gauge',X)
 single(drive_pair()[0][1],'C - drive link - fit gauge',X)
