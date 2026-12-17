from study import *
import zipfile
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
m={}
for name in z.namelist():
 if not name.endswith('.stl') or 'Surface ' in name:continue
 v=np.frombuffer(z.read(name),dtype='3f,(3,3)f,u2',offset=84)['f1'].reshape(-1,3)
 if len(v)==0:continue
 lo,hi=v.min(0),v.max(0)
 if np.all(lo<[-95,400,-155]) and np.all(hi>[-290,345,-225]):
  keep=np.where(np.all(v<[-95,400,-155],1)&np.all(v>[-290,345,-225],1))[0]
  if len(keep):print(name,bounds(v[keep]));m[name]=(v.copy(),np.arange(len(v)).reshape(-1,3))
pickle.dump(m,open('wirer.pkl','wb'))
