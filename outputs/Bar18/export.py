from test import *
colors=dict(navy='#254463',steel='#c6d4dc',gold='#e89d3d',rust='#973e37',dark='#303a48',teal='#18988d',slate='#637385',alu='#acbac6')
def clr(s):return cq.Color(*[int(colors[s][i:i+2],16)/255 for i in (1,3,5)])
def printer(g):return move(g,(-195,155.8,-362.45)).rotate((0,0,0),(1,0,0),90)
def posed(L,a,d,level=LEVEL):
 r,o,z,s=[u[0] for u in solve(P,D,[a],[d])]
 o[2]+=level
 arr=[]
 for u,g,c in L[0]:arr.append(('Bed '+u,rotate3(g,r,o),c))
 for k in range(3):
  for u,g,c in L[k+1]:arr.append((LABELS[k]+' '+u,move(g,(0,0,z[k]+level)),c))
  for u,g,c in L[4]:arr.append((LABELS[k]+' '+u,rotate3(spin(g,D[k]),r,(*P[k],z[k]+level)),c))
 return arr
def assembly(arr,name,cnv=False):
 A=cq.Assembly(name=name)
 for i,(n,g,c) in enumerate(arr):
  A.add(printer(g) if cnv else g,name='%03d '%(i+1)+n,color=clr(c))
 A.export(name+'.step',mode='default',write_pcurves=False)
 print(name,len(arr),flush=True)
if __name__=='__main__':
 L=group()
 for i in range(3):print(i,'arm volume cubic centimetres',L[1+i][0][1].Volume()*.001)
 for i,n in [(0,'Threaded ball'),(3,'Adapter'),(4,'Guide block envelope')]:cq.exporters.export(L[4][i][1],'Parts/'+n+'.step')
 for i,n in [(10,'Front crossbar 260'),(11,'Stem 232'),(15,'Guide 100'),(41,'Guide 80')]:cq.exporters.export(L[0][i][1],'Parts/'+n+'.step')
 cq.exporters.export(cap(),'Parts/Ring.step')
 import trimesh as tm
 for name,shape in [('Front left arm',L[1][0][1]),('Front right arm',L[2][0][1]),('Rear arm',L[3][0][1]),('Lock ring x3',cap()),('Block adapter x3',adapter())]:
  a,b,c,d,e,f=bbox(shape)
  path='Bench fit only/'+name+'.stl'
  move(shape,(-(a+d)/2,-(b+e)/2,-c)).exportStl(path,tolerance=.02,angularTolerance=.08)
  mesh=tm.load(path)
  mesh.update_faces(mesh.nondegenerate_faces()&mesh.unique_faces());mesh.remove_unreferenced_vertices();mesh.export(path);mesh=tm.load(path)
  print(name,mesh.is_volume,mesh.is_watertight,mesh.volume,shape.Volume())
  assert mesh.is_watertight and mesh.is_volume
 assembly(posed(L,0,0),'Stock T - level')
 assembly(posed(L,30,90),'Stock T - 30 deg rear low')
 assembly(posed(L,15,330),'NP250 - Stock T 260',True)
