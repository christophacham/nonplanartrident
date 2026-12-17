from forks import *
from space import groups,table,ff,out as kdir
out=kdir/'Checks'
@lru_cache(None)
def revised():
 rows=table(ff/'CAD/Body groups.csv')
 ps=[]
 import space,stay
 for i,row in enumerate(space.oldgroups('lift')):
    mod=stay.updated(i,row)
    if mod is None:continue
    n,c,mode,l,g=mod
    k=rows[i]['Station'];k=-1 if k=='Common' else ['FL','FR','Rear'].index(k)
    ps.append((n,g,c,rows[i]['Motion group'],k))
 ps.append(('Rear cable tie',stay.band(),'d59836','z',2))
 from clamp import join
 return [(n,g,c,m,-1)for n,c,m,l,g in join()]+ps[1:]
def meshes():
    group=revised()
    def obj(m,k,cond=lambda n:True):
        return object_for(*(g for n,g,c,mode,j in group if mode==m and (j==k or k==99) and cond(n)))
    objs={'bed':obj('bed',99),'plate':obj('bed',-1),'duct':ductref(),'rear':object_for(*[g for n,c,m,l,g in groups('housing') if l in ('lid','tray')])}
    for k in range(3):
        objs['post'+str(k)]=object_for(post(*[(-358,36),(-32,36),(-195,358)][k],-595,-160,4))
        objs['z'+str(k)]=obj('z',k)
        objs['fork'+str(k)]=obj('z',k,lambda n:'Z fork' in n)
        objs['rod'+str(k)]=obj('eye',k,lambda n:'PHS6 M6' in n)
        objs['eye'+str(k)]=obj('eye',k)
        objs['block'+str(k)]=obj('block',k)
        objs['shoe'+str(k)]=obj('block',k,lambda n:'carriage' not in n)
        objs['mount'+str(k)]=obj('bed',k,lambda n:'rail 100' not in n)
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
                lo,hi=travel(k);gap=min(slide[k]-lo,hi-slide[k])
                rows.append([t,h,k,dz[k],slide[k],gap,err[k],req,roll,np.linalg.norm(end-eyes[k]-dz[k]*kin.Z),*hb,*checks])
        print('at',t,np.array(rows)[-(360//step*3):,10:].sum(axis=0).astype(int),flush=True)
    A=np.array(rows)
    print('range',A[:,3:10].min(0),A[:,3:10].max(0),flush=True)
    for j,n in enumerate(columns[10:],10):
        for k in range(3):
            hitrows=A[(A[:,j]>0)&(A[:,2]==k)]
            if len(hitrows):print(n,k,len(hitrows),hitrows[0,:3],hitrows[-1,:3],flush=True)
    dest=out/'End stop travel.csv' if step==1 else Path('coarse.csv')
    with dest.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(columns)
        for row in rows:w.writerow([*row[:2],labels[row[2]],*[round(float(x),8) for x in row[3:10]],*row[10:]])

if __name__=='__main__':sweep(int(sys.argv[1]))
