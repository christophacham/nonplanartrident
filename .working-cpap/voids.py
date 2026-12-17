from seal import *
from route import *
def inside(g,n):
 assert len(g.Shells())==2
 a=min([cq.Solid.makeSolid(h) for h in g.Shells()],key=lambda t:abs(t.Volume()))
 print(n,bounds(a),a.Volume(),flush=True)
 a.exportStl('cfd/'+n+'.stl',tolerance=.02,angularTolerance=.13,relative=False)
inside(capfork(read('PLow fork with rear tab support')),'fork')
inside(capriser(read('PRight - swept riser')),'riser')
g=read('PRight - hollow fan cassette')
c=g.fuse(cyl((28.83,-9.75,44.65),X,6.7,.86),box((19.4,-24,24.8),(30,7,25.24)))
inside(c,'insert')
d=old/'flow20'
for case in ['BB','FB']:
 a=np.load(d/case/'mesh.npz')
 print(case,a['body'].shape,a['fluid'].sum(),np.unique(a['body']),a['tilt'],a['pitch'])
 Path('cfd/'+case+'.npz').write_bytes((d/case/'mesh.npz').read_bytes())
