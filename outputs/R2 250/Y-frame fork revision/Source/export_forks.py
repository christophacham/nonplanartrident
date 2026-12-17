from forks import *
from export4 import sg
import trimesh
def volume(g):
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    v=GProp_GProps()
    BRepGProp.VolumeProperties_s(g.wrapped,v,1e-8)
    return v.Mass()
def files():
    for k,n in enumerate(('Front left fork','Front right fork','Rear fork')):
        g=formed(k)
        print('at level',n,bounds(put(g,k)).round(5),g.Volume(),flush=True)
        new=g.translate(tuple(-bounds(g)[0]))
        loc=here/'Parts'/'Joint'/n
        cq.exporters.export(new,str(loc)+'.step')
        test=cq.importers.importStep(str(loc)+'.step').val()
        print('STEP volume',volume(new),volume(test),flush=True)
        assert test.isValid() and len(test.Solids())==1 and np.allclose(bounds(test),bounds(new),atol=.002) and len(test.Faces())==len(new.Faces())
        new.exportStl(str(loc)+'.stl',.012,.09,relative=False)
        obj=trimesh.load_mesh(str(loc)+'.stl')
        print(n,obj.is_volume,obj.is_watertight,obj.volume,flush=True)
        assert obj.is_volume and obj.is_watertight
        # Compare independent triangulations because spline trim integration changes after STEP import.
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            tmp=str(Path(d)/'readback.stl')
            test.exportStl(tmp,.012,.09,relative=False)
            back=trimesh.load_mesh(tmp)
            print('readback triangulation',back.volume,abs(back.volume-obj.volume)/obj.volume)
            assert back.is_volume and abs(back.volume-obj.volume)/obj.volume<1.e-5
def model():
    group=revised()
    with (out/'Body groups.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['No','Part','Motion group','Station','X','Y','Z','Size X','Size Y','Size Z'])
        for i,(n,g,c,m,k)in enumerate(group):
            bb=bounds(g)
            w.writerow([i+1,n,m,labels[k] if k>=0 else 'Common',*bb.mean(0).round(5),*(bb[1]-bb[0]).round(5)])
    sg('5B Y-frame - adjustable lift',group,out)
    sg('Y-frame lift - 20 deg',at(group,20,5,0),out)
if __name__=='__main__':globals()[sys.argv[1]]()
