import zipfile,pathlib,numpy as np,json,struct,math,os
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree
d=pathlib.Path('../.working-full')
paths=json.load(open(d/'paths.json'))
z=zipfile.ZipFile(pathlib.Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
all=[]
for f in z.namelist():
 if ' - Surface ' not in f:continue
 b=z.read(f);t=np.frombuffer(b,dtype='3f,(3,3)f,u2',offset=84)['f1'];bb=[t.min((0,1)),t.max((0,1))]
 # use a decimated subset for gap comparison
 all.append((f,bb,t[::max(1,len(t)//17000),0,:].copy(),len(t)))
print('Routed bodies',len(all),flush=True)
def interp(r):
 pts=np.array(r['points'])
 return np.vstack([np.linspace(p,q,max(1,math.ceil(np.linalg.norm(q-p)/.4)),endpoint=False)for p,q in zip(pts,pts[1:])]+[pts[-1]])
def ext(r):
 pts=np.array(r['points']);return np.stack((pts.min(0)-r['diameter']/2,pts.max(0)+r['diameter']/2))
b=np.array([ext(r) for r in paths]);m=np.array([l[1]for l in all]);cost=np.linalg.norm((b[:,None]-m[None,:]).reshape(len(b),len(m),-1),axis=-1)
# Match by shape instead of file order to separate parallel cores
for i,r in enumerate(paths):
 tree=cKDTree(interp(r))
 for j in np.where(cost[i]<6.)[0]:
  v=all[j][2];sep=tree.query(v[::max(1,len(v)//500)])[0];cost[i,j]=np.abs(sep-r['diameter']/2).mean()
ids,js=linear_sum_assignment(cost)
out={}
for i,j in zip(ids,js):
 r=paths[i];v=all[j][2];sep=cKDTree(interp(r)).query(v)[0];dist=sep-r['diameter']/2;err=float(np.max(dist))
 out[r['id']]=[all[j][0],float(cost[i,j]),round(err,4),all[j][3]]
 if err>.16:print(r['id'],round(err,3),flush=True)
print('Count',len(out),'worst radial excess',max(row[2]for row in out.values()))
(d/'real.json').write_text(json.dumps(out))
