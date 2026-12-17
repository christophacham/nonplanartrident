from v3 import *
from compare import object_for,place,hit
from clearance import ductref,distance
from functools import lru_cache
@lru_cache(None)
def saved(i):return cq.Shape.importBrep('cache/'+str(i)+'.brep')
insertids=[11,52,55,94,129,149,154,177,184,195,206,208]
nutids=[166,169,151]
oldids=[int(r[1])-1 for r in list(csv.reader((root/'Hybrid Main/CAD/V37 placement check.csv').open()))[1:]]
retained=[i for i in range(258) if i not in insertids+oldids+nutids]
def structure():
    arr=[(i,saved(i),'','') for i in retained]
    b=np.array([bounds(g) for n,g,c,m in arr])
    ch=[]
    for k in range(3):
        for n,a,c,m in positioned(k,np.eye(3),np.zeros(3),np.zeros(3)):
            assert a.isValid(),(k,n)
            ab=bounds(a)
            mask=((b[:,1]>ab[0]+.0001)&(b[:,0]<ab[1]-.0001)).all(1)
            for i in np.flatnonzero(mask):
                v=overlap(arr[i][1],a)
                if v>.0001:ch.append((k,n,arr[i][0],round(v,4)))
    print('level against retained',ch,flush=True)
def motion():
    labels2=['Rod vs rocker','Rod vs saddle','Rod vs arm','Rocker vs saddle','Rocker vs arm','Frame vs saddle','Frame vs arm','Duct vs arm','Duct vs saddle','Frame vs rocker','Duct vs rocker']
    groups=station(0)
    # Deliberately exclude the intended conformal and clamped bearing contact interfaces.
    grab=lambda m:object_for(*(g for n,g,c,t in groups if m==t and not ('694ZZ' in n or 'shim' in n or 'Pivot D' in n or 'inner ball' in n or 'slot nut' in n)))
    rod=grab('stud');rock=grab('rock');slide=grab('slide')
    arms=[object_for(*(g for n,g,c,m in station(k) if m=='guide'))for k in range(3)]
    rim=object_for(*(saved(i) for i in [157,158,164,29,76,33,72]))
    duct=ductref()
    Bs=[rot(k) for k in range(3)]
    rows=[]
    for tilt in range(31):
        for h in range(360 if tilt else 1):
            R,O,dz,travel=radial(tilt,h)
            place(rim,R,O)
            for k in range(3):
                b=Bs[k]
                nr=b.T@R[:,2]
                a=math.atan2(nr[0],nr[2])
                Yrot=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
                e=math.degrees(math.acos(np.clip((R@b[:,0])@(b@Yrot[:,0]),-1,1)))
                shift=points[k]+[0,0,dz[k]]
                p=shift+travel[k]*b[:,0]
                place(arms[k],b,shift);place(rock,b@Yrot,p);place(rod,R@b,p);place(slide,b,p)
                pairs2=[(rod,rock),(rod,slide),(rod,arms[k]),(rock,slide),(rock,arms[k]),(rim,slide),(rim,arms[k]),(duct,arms[k]),(duct,slide),(rim,rock),(duct,rock)]
                rows.append([tilt,h,k,travel[k],min(14.5+travel[k],31.5-travel[k]),math.degrees(a),e,*[int(hit(i,j)) for i,j in pairs2]])
        if tilt%5==0:print('tilt',tilt,'collisions at angle',np.sum(np.array(rows)[-1080:,7:],axis=0),flush=True)
    A=np.array(rows)
    print('max angle',np.max(A[:,6]),'min gap',np.min(A[:,4]),flush=True)
    for i,name in enumerate(labels2):
        clash=A[A[:,7+i]==1]
        if len(clash):print(name,len(clash),clash[0,:7],clash[-1,:7],flush=True)
    with (out/'Sweep.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['Tilt','Heading','Station','Travel','Stop margin','Bracket tilt','Bearing misalignment']+labels2)
        for row in rows:w.writerow([row[0],row[1],labels[row[2]],*[round(float(x),5) for x in row[3:7]],*row[7:]])
def access():
    for k in [0,1,2]:
        st=station(k)
        for delta in [-14.5,-11.39,0,28,31.5]:
            for n,g,c,m in st:
                if m=='guide':continue
                v=overlap(g.translate((delta,0,0)),arm3(k))
                if v>.0001:print('arm clash',n,k,delta,v)
        for d in [-12,28]:
            for x in (screwxs[2:] if d<0 else screwxs[:2]):
                for part in [arm3(k),vendor()[1].translate((d,0,-3))]:
                    assert overlap(part,post(x,0,-21.45,50,3))<.0001
        for x,y in corners:
            assert overlap(shoe(),post(x,y,-8.79,50,3))<.0001
    print('Access passed')
if __name__=='__main__':
    for f in sys.argv[1:]:dict(structure=structure,access=access,motion=motion)[f]()
