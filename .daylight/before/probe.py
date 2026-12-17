exec(open('fit.py').read().split(' R=routes()')[0])
exec(open('audit.py').read().split('def rnd')[1].split('if __name__')[0].join(['def rnd','']))
from trimesh.collision import CollisionManager
D=pickle.load(open('../.feed43/motion/corner/render.pkl','rb'))
v,f=D['fixed']
q=v[f,:3];sel=((q.max(1)>[-401,-40,-133])&(q.min(1)<[-304,65,-38])).all(1)
keep=~np.isin(np.rint(v[f[sel,0],6:]*255).astype(int)@[65536,256,1],[int(i,16)for i in ['788C9B','AAB8C3','242E38','79452C','1CB6AB','5A6874','15B5AE','354352','CE1327','929FA8']])
def gen(v,f):
 m=tr.Trimesh(v[:,:3],f,process=False);m.remove_unreferenced_vertices();return m
m=gen(v,f[sel]);new=gen(v,f[sel][keep]);R=routes()
for name,p in R.items():
 if '3' not in name:continue
 r=curve(p);g=tr.proximity.closest_point(m,r[::5]);index=g[1].argmin();print(name,g[1][index],g[0][index],m.triangles[g[2][index]].round(1),'filtered',tr.proximity.closest_point(new,r[::5])[1].min())
for name in ['4010','cpap']:
 h=pickle.load(open('../.vision/illum/'+name+'.pkl','rb'));a=np.vstack([p for _,p,f in h]);a=a[(a[:,2]>-119)&(a[:,2]<-50)]-np.array([125,122.45,0]);print(name,a.min(0),a[a[:,0]<-346].min(0) if (a[:,0]<-346).any()else 'clear')
