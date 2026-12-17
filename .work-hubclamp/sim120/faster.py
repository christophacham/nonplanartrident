from pathlib import Path
s=Path('sim120/coll.py').read_text()
s=s[:s.index('loaded={}')] + '''
moving=tr.collision.CollisionManager()
by={}
for i,(n,g,m,k) in enumerate(meshes('star120.json')):
 tag=(m+str(k)) if m in ('z','eye','block')else 'bed'
 name=str(i)+' '+n
 moving.add_object(name,g)
 by[name]=tag
''' + s[s.index('B=120') : s.index(' hits=[]')] + '''
 for name,key in by.items():moving.set_transform(name,mats[key])
 hit,names=moving.in_collision_other(fixed,return_names=True)
 hits=[]
 for n,r in names:
    j=int(r.split()[0])
    if 'T8 flange' in n and j in (926,957,991):continue
    if 'MGN9H' in n and j in (864,889,902):continue
    hits.append(n+' vs '+r)
 return [a,h,l,*dz.round(3),round(cl,3),' | '.join(sorted(hits))]
print("start")
with open("sim120/check.csv","w")as f:
 w=csv.writer(f);w.writerow(["Tilt deg","Direction deg","Centre lift mm","Left Z mm","Right Z mm","Rear Z mm","Plate plane margin mm","Possible mesh contact"])
 for i,r in enumerate([(0,0,z)for z in range(-110,91,5)]+[(a,h,0)for a in [10,20,25,30]for h in range(0,360,5)]+[(a,5,0)for a in range(1,21)]):
    q=test(*r);w.writerow(q)
    if i%10==0:print(i,q[7][:180]);f.flush()
'''
Path('sim120/sweep.py').write_text(s)
