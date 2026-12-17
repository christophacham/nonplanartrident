from library import *
def save(ass,fn,n):
    path=dest/(fn+'.step')
    ass.export(str(path),write_pcurves=False)
    a=cq.importers.importStep(str(path)).val()
    print(fn, len(a.Solids()), 'solids',a.isValid(),bounds(a),flush=True)
    assert a.isValid() and len(a.Solids())==n
def export():
    common,orig,hyb=models()
    print('Common',len(common),'old',len(orig),'hybrid',len(hyb),flush=True)
    assert len(common)+len(orig)==206
    dof=radial(15,330)
    a=variant(common,dof);b=variant(orig,dof);c=variant(hyb,dof)
    original=putassembly(a+b,'A Magnetic')
    revised=putassembly(a+c,'B Captive')
    side=cq.Assembly(name='Trident R2 250 - two radial lifts')
    side.add(original);side.add(revised,loc=cq.Location(cq.Vector(470,0,0)))
    save(side,'Side by side - 15 deg',2*len(a)+len(b)+len(c))
    save(revised,'Hybrid lift - 15 deg',len(a)+len(c))
    save(putassembly([(i,i.geo) for i in common+hyb],'B Captive'),'Hybrid lift - level',len(a)+len(c))
    station=[i for i in common+hyb if i.station==0]
    save(putassembly([(i,i.geo) for i in station],'FL Captive'),'Hybrid front left - level',len(station))
if __name__=='__main__':export()
