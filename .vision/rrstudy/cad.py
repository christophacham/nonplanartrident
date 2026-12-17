from pathlib import Path
exec(Path('imx.py').read_text().split('from zem import')[0])
exec(Path('../outputs/R2 250/IMX415 CEF/Source/build.py').read_text().split('X,Y,Z=np.eye(3)')[1].split('out=Path')[0].join(['X,Y,Z=np.eye(3)','']))
exec(Path('imx.py').read_text().split('case=')[0][-0:] if False else 'case='+Path('imx.py').read_text().split('case=')[1].split('def bridge')[0])
out=Path('../outputs/R2 250/IMX415 rear pocket');out.mkdir(exist_ok=True)
origin=np.array([-107.,351.,-200.])
a,b=np.radians([24,1.6]);r=np.array([-np.cos(a),np.sin(a),0]);w=np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),np.sin(b)])
tr=plane(origin,r,w).location
parts=[(n,g.moved(tr),c) for n,g,c in camera()]
def save(name,rows):
 a=cq.Assembly(name=name)
 for n,g,c in rows:
  assert g.isValid()
  a.add(g,name=n,color=cq.Color(*[i/255 for i in bytes.fromhex(c)]))
 a.export(str(out/(name+'.step')))
print('body bounds',np.max([box(g)[1]for n,g,c in parts if n not in ['USB lead stub','Grommet']],0),flush=True)
save('Fourth IMX415 at former lens datum',parts)
pickle.dump([(n,*tess(g),c)for n,g,c in parts],open('rrstudy/model.pkl','wb'))
d=cq.Shape.importBrep('../.working-arms/truss/install/frame.brep').Solids();bb=np.load('../.feed43/motion/corner/bb.npy')
i=np.argmin(abs(bb-[-70.1,354.9,-223,-27.49,397.1,-152.15]).max(1));print(i,bb[i],flush=True)
motor=d[106];assert abs(box(motor)[0,0]+70.1)<.01
scene=[('Motor',motor,'394551'),('Rear panel',cq.Shape.importBrep('../.feed43/motion/corner/frame668.brep'),'26303b'),('Crossrail',cq.Shape.importBrep('../.feed43/motion/corner/frame273.brep'),'445462'),('Drive mount',cq.Shape.importBrep('../.feed43/motion/corner/frame47.brep'),'363f46')]
for k,m,_ in scene:
 for n,g,c in parts:
  if min(np.minimum(box(g)[1],box(m)[1])-np.maximum(box(g)[0],box(m)[0]))<=0:continue
  v=g.intersect(m).Volume()
  if v>.001:print(k,n,v,flush=True)
clip=B([-95,376,-197],[165,122,122])
scene=[(n,g.intersect(clip),c)for n,g,c in scene]
scene.append(('CPAP',cq.Shape.importBrep('../.work-head-select/cache/h0.brep').intersect(clip),'eeeae4'))
save('Rear pocket - interference study',scene+parts)
