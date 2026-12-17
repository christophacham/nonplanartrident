from yframe import *
from export4 import sg
import ezdxf
import trimesh
def saveinfo(group):
    report=[]
    for i,(n,g,c,m,k)in enumerate(group):
        lo,hi=bounds(g)
        report.append([i+1,n,c,m,k,((lo+hi)/2).round(5).tolist(),(hi-lo).round(5).tolist()])
    (out/'Level bodies.json').write_text(json.dumps(report))
    with (out/'Body groups.csv').open('w',newline='')as f:
        w=csv.writer(f);w.writerow(['No','Name','Group','Station','X','Y','Z','Size X','Size Y','Size Z'])
        for i,n,c,m,k,l,s in report:w.writerow([i,n,m,labels[k] if k>=0 else 'Common',*l,*s])
def stage():
    parts=[*hubset()]
    for k in range(3):
        for n,g,c,m in [*mountset(k),*track()]:
            if n.startswith(('Travel bumper','Stop M3')):continue
            parts.append((labels[k]+' '+n,put(g,k),c,m,k))
    return [(n,g.translate(tuple(-cen-[0,0,27])),c,m,k)for n,g,c,m,k in parts]
def exploded(frame):
    res=[]
    for n,g,c,m,k in frame:
        rad=0;dz=0;lat=0
        if k==-1:dz=34
        elif 'Hub M5' in n or 'M5 washer' in n or 'M5x12 button' in n:dz=0 if 'nut' in n else (41 if 'washer' in n else 52)
        else:
            rad=12
            if 'Stand-off' in n:dz=10
            if 'Bed screw' in n:dz=24
            if 'Rail M3' in n:dz=-33
            if 'rail 100' in n:dz=-19
            if 'carriage' in n:dz=-33
            if 'Roll carrier' in n:dz=-46
            if 'Carrier M3' in n:dz=-58
            if 'side button' in n or 'Limit strip' in n or 'Offset 6' in n:
                lat=(1 if np.dot(bounds(g).mean(0),V[k])>0 else -1)*(12 if 'strip' in n else 3 if 'Offset' in n else 21)
        r=-U[k]*rad+V[k]*lat+kin.Z*dz
        res.append((n,g.translate(tuple(r)),c,m,k))
    return res
def table():
    ls=stage()
    sg('5A Y-frame - rails and hub',ls,out)
    sg('5C Y-frame - exploded',exploded(ls),out)
def lift():
    group=everything()
    saveinfo(group)
    sg('5B Y-frame - adjustable lift',group,out)
    sg('Y-frame lift - 20 deg',at(group,20,5,0),out)
def drawing(g,filename):
    face=max([f for f in g.Faces() if f.geomType()=='PLANE' and abs(f.normalAt().z)>.999999 and abs(f.Center().z)<.00001],key=lambda f:f.Area())
    w=cq.Workplane('XY').newObject([face])
    cq.exporters.exportDXF(w,str(filename),doc_units=4)
    doc=ezdxf.readfile(filename)
    print(filename,doc.units,len(doc.modelspace()),len(face.Wires()),face.Area(),flush=True)
    assert doc.units==4 and len(doc.audit().errors)==0
def fab():
    base=here/'Parts'
    for name,g in [('01 Hub 6mm x1',hub()),('02 Stop 3mm x6',cheek())]:
        drawing(g,base/(name+'.dxf'))
    for name,g in [('01 Hub 6mm x1',hub()),('02 Stop 3mm x6',cheek()),('03 Accessory bar x1',rearblock()),('04 Cable stay x1',hanger()),('05 Front 2020 L155 x2',extrusion(0)),('06 Rear 2020 L125 x1',extrusion(2)),('07 Standoff L24 x3',next(g for n,g,c,m in mountset(0) if 'Stand-off' in n))]:
        g=g.translate(tuple(-bounds(g)[0]))
        f=base/(name+'.step')
        cq.exporters.export(g,str(f))
        assert cq.importers.importStep(str(f)).val().isValid()
        print(name,'Volume',g.Volume(),'size',bounds(g)[1].round(3),flush=True)
        if name.startswith('04'):
            stl=base/(name+'.stl')
            g.exportStl(str(stl),.01,.09,relative=False)
            t=trimesh.load_mesh(stl)
            print('watertight',t.is_volume,t.is_watertight,flush=True)
            assert t.is_volume
if __name__=='__main__':
    for t in sys.argv[1:]:dict(table=table,lift=lift,fab=fab)[t]()
