from verify import *
def sg(name,group,folder=out):
    ass=cq.Assembly(name=name)
    for i,(n,g,c,m,k)in enumerate(group):
        assert g.isValid() and len(g.Solids())==1,(i,n)
        ass.add(g,name=f'{n} {i+1:03}',color=cq.Color(*(v/255 for v in bytes.fromhex(c))))
    fn=folder/(name+'.step')
    ass.export(str(fn),write_pcurves=True)
    gf=cq.importers.importStep(str(fn)).val()
    assert len(gf.Solids())==len(group)
    if not gf.isValid():print('invalid',[(i,group[i][0])for i,p in enumerate(gf.Solids()) if not p.isValid()],flush=True)
    print(name,len(group),gf.isValid(),fn.stat().st_size,flush=True)
    assert gf.isValid()
def saveinfo(group):
    report=[]
    for i,(n,g,c,m,k)in enumerate(group):
        lo,hi=bounds(g)
        report.append([i+1,n,c,m,k,((lo+hi)/2).round(5).tolist(),(hi-lo).round(5).tolist()])
    (out/'Level bodies.json').write_text(json.dumps(report))
    with (out/'Body groups.csv').open('w',newline='')as f:
        w=csv.writer(f);w.writerow(['No','Name','Group','Station','X','Y','Z','Size X','Size Y','Size Z'])
        for i,n,c,m,k,l,s in report:w.writerow([i,n,m,labels[k] if k>=0 else 'Common',*l,*s])
def offers():
    group=allParts()
    saveinfo(group)
    sg('4A V4 - bed rail lift',group)
    sg('V4 20 degrees - heading 5',at(group,20,5,0))
def compare():
    data=json.loads((root/'Hybrid V3/CAD/Placement.json').read_text())[0]
    # Compare the installed front-left alternatives, in the corresponding local frames.
    bodies=cq.importers.importStep(str(next((root/'Hybrid V3/CAD').glob('29U*step')))).val().Solids()
    a=basis(0)
    R,O,dz,slide=radial(20,5)
    rr=a.T@R@a;roll=math.degrees(math.atan2(rr[0,2],rr[2,2]))
    v3=[]
    for entry,g in zip(data,bodies):
        k,m,n,c,p,d=entry
        assert np.max(abs(bounds(g).mean(0)-p))<.02
        if k!=0:continue
        g=moving(g.translate(tuple(-points[0])),a.T,np.zeros(3))
        if m=='rock':g=g.rotate(zero,Y,roll)
        if m=='stud':g=moving(g,rr,np.zeros(3))
        if m!='guide':g=g.translate((slide[0],0,0))
        v3.append((n,g,c,m,k))
    v4=[]
    pose=compute(20,5)
    for n,g,c,m in station(0):
        r,o=change(0,m,pose)
        g=moving(put(g,0),r,o)
        g=moving(g.translate(tuple(-eyes[0]-kin.Z*pose[2][0])),a.T,np.zeros(3))
        v4.append(('V4 FL '+n,g,c,m,0))
    sg('4B V3 left - V4 right',[(n,g.translate((dx,0,0)),c,m,k)for side,dx in [(v3,-79),(v4,99)]for n,g,c,m,k in side])
    # Only selected working joint parts in this detail view
    ex=[]
    for n,g,c,m in station(0):
        off=np.zeros(3)
        if m=='bed' or 'Z fork'==n:continue
        if m=='block':
            if 'carriage' in n:off[2]=33
            if 'M3x8' in n:off[2]=-22
            if 'bush' in n:off[0]=-9 if bounds(g)[0,0]<40 else 9
        if m=='eye':
            if 'PHS6' in n:off[0]=-27
            if 'shoulder' in n:off[0]=38
            if 'shim' in n:off[0]=-14.5 if bounds(g)[0,0]<40 else 14.5
        if m=='z':
            off[0]=-27
            if 'pin D6' in n:off[1]=-35
            if 'locknut' in n:off[1]=14
            if 'spacer' in n:off[1]=8 if bounds(g)[0,1]>0 else -8
        ex.append(('V4 '+n,g.translate(tuple(off)),c,m,0))
    sg('4C V4 - exploded bearing stack',ex)
def fab():
    import trimesh
    for n,g,pr in [('01 FL printed fork',root4(0),True),('02 FR printed fork',root4(1),True),('03 Rear printed fork',root4(2),True),('04 FL bridge',holesPlate(0),False),('05 FR bridge',holesPlate(1),False),('06 Rear bridge',holesPlate(2),False),('07 Roll carrier x3',shoe(),False)]:
        p=here/'Parts'
        g=g.translate(tuple(-bounds(g)[0]))
        f=str(p/(n+'.step'))
        cq.exporters.export(g,f)
        re=cq.importers.importStep(f).val()
        print('part',n,g.Volume(),re.isValid(),flush=True)
        assert re.isValid()
        if pr:
            fn=p/(n+'.stl')
            g.exportStl(str(fn),.018,.12,relative=False)
            t=trimesh.load_mesh(fn)
            if not t.is_volume:
                t.update_faces(t.area_faces>1.e-10);t.remove_unreferenced_vertices();t.export(fn)
            print('stl',n,t.is_volume,t.is_watertight,sum(t.area_faces<1.e-10),flush=True)
            assert t.is_volume
if __name__=='__main__':
    for todo in sys.argv[1:]:dict(offers=offers,fab=fab,compare=compare)[todo]()
