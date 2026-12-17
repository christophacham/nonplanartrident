from tristar import *
import newfork as nf
import forks as old
import inverted as ik
r0=np.array([0.,offset,0.])
B=120/s3; C=185-B
eyes=old.eyes
U=ik.geometry(120,B,C,43)[2]
V=np.cross(ik.Z,U)
def compute(t,h,z=0):
 R,O,dz,slide,_,err=ik.calc(t,h,z,120,B,C,43)
 O=O+R@r0-r0
 Fx=U@R.T
 Fy=V-Fx*(V*Fx).sum(1)[:,None];Fy/=np.linalg.norm(Fy,axis=1)[:,None]
 Q=np.array([np.stack([x,y,np.cross(x,y)],axis=1)@np.array([U[i],V[i],ik.Z]) for i,(x,y)in enumerate(zip(Fx,Fy))])
 return R,O,dz,slide,Q,err
def at120(ps,t,h,z=0):
 pose=compute(t,h,z)
 return [(n,old.moving(g,*old.change(k,m,pose)),c,m,k)for n,g,c,m,k in ps]
@lru_cache(None)
def revised():
 rows=[]
 for i,(n,g,c,m,k)in enumerate(items()):
    mode=m if m in ['eye','block']else 'bed'
    if i<24 or m in ['hardware','bed']:k=-1
    rows.append((n,g.translate(tuple(origin120)),c,mode,k))
 for i,(n,c,m,l,g) in enumerate([*groups('lift'),*ties()]):
    if not m.startswith('z'):continue
    k=int(m[-1])
    if k<2:
        if 'Z fork' in n:g=turn(nf.formed(k),axis[k]-180).translate(tuple(eyes[k]));n=n[:2]+' Z fork 120'
        elif any(q in n for q in ['Cross pin','inner ball','Eye spacer']):
            g=pivot(local(g),k).translate(tuple(origin120))
    rows.append((n,g,c,'z',k))
 assert len(rows)==249,len(rows)
 return rows
def front(ps):
 import trimesh
 for i,tag in enumerate(['left','right']):
    f=nf.formed(i);f=f.translate(tuple(-bb(f)[0]))
    fn=str(out/'Parts'/('Front '+tag+' fork 120'))
    cq.exporters.export(f,fn+'.step')
    f.exportStl(fn+'.stl',.012,.09,relative=False)
    mesh=trimesh.load_mesh(fn+'.stl');print(tag,mesh.is_volume,mesh.volume);assert mesh.is_volume
 b=[bb(g)for _,g,*_ in ps]
 for i,(n,g,c,m,k) in enumerate(ps):
    if 'Z fork 120' not in n:continue
    a,z=b[i]
    for j,(nn,p,_,mm,kk)in enumerate(ps):
        x,y=b[j]
        if i!=j and (x<z+.5).all() and (a<y+.5).all():
            vol=overlap(g,p)
            if vol>.0001:print('HIT',n,nn,vol,flush=True)
            elif mm=='z':print(n,nn,round(g.distance(p),3))
def feature(ps):
 s=next((here/'CAD').glob('5D*.fs')).read_text()
 rows=[]; geometry=[]
 for idx,(n,g,c,m,k) in enumerate(ps):
    a,b=bb(g)
    props=[*(.5*(a+b)).round(5),*(b-a).round(5)]
    rows.append([idx+1,n,m,k,*props])
    if m!='bed':
        def vec(vals):return 'vector('+','.join(map(str,vals))+')'
        group=dict(z=1,block=4,eye=7)[m]+k
        assert props[2]<-320
        geometry.append(f'    [{group},{vec(props[:3])},{vec(props[3:])}]')
 with (out/'Checks/Parts.csv').open('w',newline='')as f:
    w=csv.writer(f);w.writerow(['Index','Component','Motion group','Station','X','Y','Z','dX','dY','dZ']);w.writerows(rows)
 s=s[:s.index('    [1,vector')]+',\n'.join(geometry)+s[s.index('\n];'):]
 for a,b in [('5B STEP','5M STEP'),('Y-frame pose','Y 120 pose'),('Y-frame tilt','Y 120 tilt'),('poseRailY','pose120'),('155.8,-358','140.0820323027551,-358'),('185*85/120','185*69.2820323027551/120'),('vector(-100*(a*xy-b*yy),85*','vector(-115.7179676972449*(a*xy-b*yy),69.2820323027551*'),('256','249')]:
    if a=='256':s=s.replace('!=256','!=249').replace('the 256 bodies','the 249 bodies')
    else:s=s.replace(a,b)
 (out/'5N Y120 - pose.fs').write_text(s)
 print('features',len(geometry),len(s))
def view(ps):
 v.picture(v.resample(at120(ps,20,5)),'Lift',(.2,-.24,-1),(0,1,0),1650,1270,'eff4f7',1.08)
def export(ps):sg('5M Y120 - adjustable bed',ps,out)
def rails():
 ps=[(n,g.translate((0,0,20)),c,m,k)for n,g,c,m,k in items()if m not in ['hardware','bed','eye']]
 sg('5L Y120 - three brackets',ps,out)
if __name__=='__main__':
 for s in sys.argv[1:]:
    if s=='rails':rails()
    else:globals()[s](revised())
