from model import *
f,m,t=bodies()
top=S.read('31_35').translate(tuple(delta)).fuse(face()).clean()
print('top with integral actuator',top.isValid(),len(top.Solids()),bounds(top),flush=True)
a=cq.Assembly(name='Passive Crossbow - study at end of drop')
lv=S.read('31_50').translate(tuple(delta))
for i,(n,s,c0) in enumerate(f+m+[('Proposed integral striker and upper plate',top,honey),('Lever at rest',lv,'C81A28')]):
 assert s.isValid(),n
 a.add(s.translate(tuple(offset)),name=f'{i+1:02} '+n,color=cq.Color(*[k/255 for k in bytes.fromhex(c0)]))
# Reference spring shown as a coil between eyelet centres
h=0;v=np.array([6.8,16.94,111.8]);w=np.array([34.,16.94,139.])
u=(w-v)/np.linalg.norm(w-v);t=4.15
l=np.linalg.norm(w-v)-2*t
p=cq.Wire.makeHelix(l/17.,l,1.86)
s=cq.Solid.sweep(cq.Wire.makeCircle(.325,p.startPoint(),p.tangentAt(0)),[],p,True,True).rotate((0,0,0),(0,1,0),45).translate(tuple(offset+v+u*t))
assert s.isValid()
a.add(s,name='Spring envelope - coil only',color=cq.Color(.62,.69,.75))
file=out/'Passive Crossbow - concept only.step'
a.export(str(file))
q=cq.importers.importStep(str(file)).val()
print(len(q.Solids()),q.isValid(),[(i,s.isValid()) for i,s in enumerate(q.Solids()) if not s.isValid()])
