from check3 import *
def exportstep(name,parts,save=True):
    a=cq.Assembly(name=name)
    for i,(n,g,c,m) in enumerate(parts):
        assert g.isValid() and len(g.Solids())==1,(name,n)
        a.add(g,name=f'{n} {i+1:03}',color=cq.Color(*(q/255 for q in bytes.fromhex(c))))
    if save:
        fn=out/(name+'.step')
        a.export(str(fn),write_pcurves=True)
        p=cq.importers.importStep(str(fn)).val()
        print(name,len(parts),len(p.Solids()),p.isValid(),flush=True)
        assert p.isValid() and len(p.Solids())==len(parts)
    return a
def local(g):
    return g.translate(tuple(-points[0])).rotate(zero,Z,-angles[0])
def views():
    # Matched front-left components, aligned X toward inside, positive Z upward.
    v2=[]
    for j,i in enumerate(oldids[:21]):
        n,g,c,m=('Arm',None,dark,'guide') if j==0 else list(cartridge())[j-1]
        v2.append((n,local(saved(i)),c,m))
    v2.append(('M5 lower-slot nut',local(saved(166)),steel,'stud'))
    v3=station(0)
    R,O,z,trv=radial(20,5)
    RR=rot(0).T@R@rot(0);t=roll(0,R)
    print('FL 20 deg heading 5. travel and rocker',trv[0],t,flush=True)
    for full in [False,True]:
        group=[]
        for j,variant in enumerate([v2,v3]):
            for n,g,c,m in variant:
                if not full and m=='guide':continue
                if m=='stud':g=moving(g,RR,np.zeros(3))
                if m=='rock':g=g.rotate(zero,Y,t)
                x=(j-.5)*(172. if full else 53.)+(trv[0] if full and m!='guide' else 0.)
                group.append(('V'+str(2+j)+' '+n,g.translate((x,0,0)),c,m))
        name='29S V2 left - V3 right - joint detail' if not full else '29T V2 left - V3 right - complete arms'
        exportstep(name,group)
    ex=[]
    for n,g,c,m in v3:
        if m=='guide':continue
        x=y=z=0
        if m=='slide':
            z=-54 if 'MGN12' in n else -32 if 'Bearing' in n else -16 if 'Foot' in n else 0
        if n.endswith((' A',' B')):
            y=(1 if n.endswith(' A') else -1)*next(d for a,d in [('694',22),('Ring shim 0.5',10),('Ring shim 0.2',15),('Head shim',29),('Pivot',36)] if n.startswith(a))
        if n.startswith('Eye pin'):x=-32
        if m=='stud' or n.startswith('SA4'):z=29 if n.startswith('SA4') else 39 if n.startswith('M4') else 49
        ex.append(('V3 '+n,g.translate((x,y,z)),c,m))
    exportstep('29X SA4 and bearings - exploded',ex)
def modules():
    world=[]; report=[]
    for k in range(3):
        for n,g,c,m in positioned(k,np.eye(3),np.zeros(3),np.zeros(3)):
            s='V3 '+labels[k]+' - '+n
            lo,hi=bounds(g)
            world.append((s,g,c,m))
            report.append([k,m,s,c,((lo+hi)/2).round(5).tolist(),(hi-lo).round(5).tolist()])
    old=[]
    for i in oldids+insertids+nutids:
        lo,hi=bounds(saved(i))
        k=np.argmin(np.linalg.norm((lo+hi)/2-points,axis=1))
        if i in oldids:
            k=oldids.index(i)//21
            j=oldids.index(i)%21
            m=0 if j<10 else 2 if j>=17 else 1
        else:m=2 if i in nutids else 0
        old.append([int(k),m,((lo+hi)/2).round(4).tolist(),(hi-lo).round(4).tolist()])
    assert len(old)==78 and len(world)==84
    (out/'Placement.json').write_text(json.dumps([report,old]))
    exportstep('29U Hybrid V3 - three modules',world)
    for name,g in [('01 FL arm',arm3(0)),('02 FR arm',arm3(1)),('03 Rear arm',arm3(2)),('04 Saddle x3',shoe()),('05 Swing bracket x3',rocker())]:
        fn=here/'Parts'/(name+'.step')
        cq.exporters.export(g,str(fn))
        assert cq.importers.importStep(str(fn)).val().isValid()
        print(name,g.Volume(),flush=True)
if __name__=="__main__":views();modules()
