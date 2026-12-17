from v4 import *
from compare import object_for,place,hit
from clearance import ductref,distance
from functools import lru_cache
I=np.eye(3)
def baseParts():
    old={int(r[1])-1 for r in list(csv.reader((root/'Hybrid Main/CAD/V37 placement check.csv').open()))[1:]}
    # keep only the rigid part of the bed and all three existing Z station interfaces
    skip={0,3,6,8,12,14,19,24,28,31,37,43,100,102,105,114,116,126,140,141,151,166,169,170,175,183,200,221,222,224,227,228,232,236,239,244,246,248,254,255,257}
    for i in range(258):
        if i in old or i in skip:continue
        g=sv(i);lo,hi=bounds(g)
        if lo[2]<-325:
            k=int(np.argmin(np.linalg.norm(eyes[:,:2]-(lo+hi)[:2]/2,axis=1)))
            n='T8 flange nut' if i in (205,148,189) else ('MGN9H' if i in (92,150,207) else 'Z fitting')
            yield (labels[k]+' '+n+' R'+str(i),g,copper if n.startswith('T8') else iron if n.startswith('MGN') else steel,'z',k)
        else:
            n={53:'Spring sheet',61:'Flex magnet',72:'MIC6 bed',93:'Bed heater',157:'2020 front 270',158:'2020 stem 210',164:'Cable bridge',33:'MultiHead mount',27:'Probe',66:'413 carrier',29:'Bed cable guide',76:'Wire guide'}.get(i,'Bed fitting')
            col=steel if n in ('Spring sheet','MIC6 bed') else fork if i in (157,158,164,33,66,29,76,147,61) else '866044' if i==93 else 'df7b32' if hi[0]-lo[0]<12 and hi[1]-lo[1]>13 else '8599a8'
            yield (n+' R'+str(i),g,col,'bed',-1)
@lru_cache(None)
def allParts():
    group=list(baseParts())
    for k in range(3):
        for n,g,c,m in station(k):group.append(('V4 '+labels[k]+' '+n,put(g,k),c,m,k))
    return group
def change(k,m,pose):
    R,O,dz,s,Q,err=pose
    if m=='bed':return R,O
    if m=='z':return I,kin.Z*dz[k]
    rot=Q[k] if m=='eye' else R
    return rot,eyes[k]+kin.Z*dz[k]-rot@eyes[k]
def at(group,t,h,lift):
    pose=compute(t,h,lift)
    return [(n,moving(g,*change(k,m,pose)),c,m,k) for n,g,c,m,k in group]
def solidcheck(group):
    b=np.array([bounds(g)for n,g,c,m,k in group])
    for j,(n,g,c,m,k)in enumerate(group):
        if not n.startswith('V4'):continue
        for i in np.flatnonzero(((b[:j,1]>b[j,0]+.0002)&(b[:j,0]<b[j,1]-.0002)).all(1)):
            other,sh,_,mm,kk=group[i]
            if other.startswith('V4') and k==kk:continue
            v=overlap(g,sh)
            if v>.0001:yield (j,n,i,other,round(v,5))
def meshes():
    group=allParts()
    def obj(m,k,cond=lambda n:True):
        return object_for(*(g for n,g,c,mode,j in group if mode==m and (j==k or k==99) and cond(n)))
    objs={'bed':obj('bed',99),'plate':obj('bed',-1),'duct':ductref(),'rear':object_for(sv(228),sv(232))}
    for k in range(3):
        objs['post'+str(k)]=object_for(post(*[(-358,36),(-32,36),(-195,358)][k],-595,-160,4))
        objs['z'+str(k)]=obj('z',k)
        objs['fork'+str(k)]=obj('z',k,lambda n:'Z fork' in n)
        objs['rod'+str(k)]=obj('eye',k,lambda n:'PHS6 M6' in n)
        objs['eye'+str(k)]=obj('eye',k)
        objs['block'+str(k)]=obj('block',k)
        objs['shoe'+str(k)]=obj('block',k,lambda n:'carriage' not in n)
        objs['mount'+str(k)]=obj('bed',k,lambda n:'rail 100' not in n and 'Rail M3' not in n)
    return objs
def sweep(step=1):
    groups=meshes()
    pairs=[('bed','z'),('bed','eye'),('bed','post'),('block','z'),('block','post'),('rod','fork'),('block','plate'),('block','mount'),('z','duct'),('block','duct'),('eye','duct'),('z','rear'),('block','rear')]
    columns=['Tilt','Heading','Station','Z offset','Inward travel','Stop gap','PHS cross tilt','Rigid eye tilt','Bushing roll','Closure error','Bed duct','Bed rear']+[a+' vs '+b for a,b in pairs]
    rows=[]
    for t in range(0,31,step):
        for h in range(0,360 if t else 1,step):
            pose=compute(t,h);R,O,dz,slide,Q,err=pose
            put2=lambda n,p:place(groups[n],*p)
            put2('bed',(R,O));put2('plate',(R,O))
            hb=[hit(groups['bed'],groups[n])for n in ['duct','rear']]
            for k in range(3):
                suf=str(k)
                for m,names in [('z',['z','fork']),('eye',['rod','eye']),('block',['block','shoe']),('bed',['mount'])]:
                    mov=change(k,m,pose)
                    for n in names:put2(n+suf,mov)
                def entry(n):return groups[n if n in ('plate','duct','bed','rear')else n+suf]
                checks=[int(hit(entry(a),entry(b)))for a,b in pairs]
                axis=R@U[k];v=R@V[k];w=Q[k]@V[k]
                roll=math.degrees(math.atan2(axis@np.cross(v,w),v@w))
                req=math.degrees(math.acos(np.clip(v@V[k],-1,1)))
                end=R@(eyes[k]+slide[k]*U[k])+O
                gap=min(CART+slide[k]-18.8+12,78-CART-slide[k]-18.8)
                rows.append([t,h,k,dz[k],slide[k],gap,err[k],req,roll,np.linalg.norm(end-eyes[k]-dz[k]*kin.Z),*hb,*checks])
        print('at',t,np.array(rows)[-(360//step*3):,10:].sum(axis=0).astype(int),flush=True)
    A=np.array(rows)
    print('range',A[:,3:10].min(0),A[:,3:10].max(0),flush=True)
    for j,n in enumerate(columns[10:],10):
        for k in range(3):
            hitrows=A[(A[:,j]>0)&(A[:,2]==k)]
            if len(hitrows):print(n,k,len(hitrows),hitrows[0,:3],hitrows[-1,:3],flush=True)
    dest=out/'V4 travel.csv' if step==1 else Path('coarse.csv')
    with dest.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(columns)
        for row in rows:w.writerow([*row[:2],labels[row[2]],*[round(float(x),8) for x in row[3:10]],*row[10:]])
if __name__=='__main__':
    if sys.argv[1]=='check':
        group=allParts();print(len(group),'groups',flush=True)
        print('level',list(solidcheck(group)),flush=True)
    else:sweep(int(sys.argv[1]))
