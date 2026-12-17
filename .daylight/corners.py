exec(open('../.daylight/B/present.py').read().split("ray.D['lights']")[0])
base=rows.copy()
# trace sections along a mitred 45-degree return around each post. CAD envelopes only
def sweep(line,sec,col):
 vs=[];fs=[];N=len(sec)
 for j,(x,y,nx,ny) in enumerate(line):
  vs.extend([[x+nx*u,y+ny*u,-40-z]for u,z in sec])
  if j:
   for i in range(N):
    a=(j-1)*N+i;b=(j-1)*N+(i+1)%N
    fs.extend([[a,b,a+N],[b,b+N,a+N]])
 for i in range(1,N-1):
  a=(len(line)-1)*N;fs.extend([[0,i,i+1],[a,a+i+1,a+i]])
 v=np.array(vs,float);f=np.array(fs,int);m=tm.Trimesh(v,f,process=False);m.unmerge_vertices();rows.append((m.vertices,m.faces,col))
def add(line,lit=False,color='303942'):
 sweep(line,[(-9.5,0),(6.7,0),(6.7,3.6),(-3.6,13.9),(-8.8,12.3),(-9.5,11.6)],color)
 if lit:sweep(line,[(-3.15,13.64),(4.35,6.14),(4.05,5.84),(-3.45,13.34)],'fff7da')
def corner(left,rear,lit,highlight=False):
 x0=-390 if left else 0;y0=390 if rear else 0
 a=1 if left else -1;b=-1 if rear else 1
 front=(49 if rear else 84 if left else 32)
 side=31 if rear else 85
 # shared bevel x+y=27 at rail center, reduced by outer width near post
 line=[(front-.3,0,0,1),(30,0,.4142,1),(0,30,1,.4142),(0,side-.3,1,0)]
 # offset outer side of diagonal to miss post
 line=[(x0+a*x,y0+b*y,a*u,b*v) for x,y,u,v in line]
 add(line,lit,'303942')
def kit(j):
 global rows
 rows=base.copy()
 if j:
  # cables are tucked behind the covers, tiny straight jumper segments hidden
  rows=[r for r in rows if r[2] not in ('d7352e',) and not (r[2]=='272e36' and r[0][:,2].min()<-40 and r[0][:,2].max()<-40 and r[0][:,2].min()>-48)]
  for l in [True,False]:
   corner(l,False,j==3)
   if j>=2:corner(l,True,j==3)
   else:
    x=-390 if l else 0
    add([(x,y,1 if l else -1,0)for y in [359.3,379.5]])
  if j>=2:
   for a,b in [(-340.7,-195.25),(-194.75,-49.3)]:add([(x,390,0,-1)for x in [a,b]],j==3)
 ray.D['lights']=mesh(rows)
 ray.scene=ray.static|{'lights':tri(*ray.D['lights'])}
 ray.scene.pop('beam');ray.scene.pop('head')
for j in [2,3,1]:
 kit(j)
 for nm,cam,W,H in [('detail',([-89,99,-131],[-12,28,-43],52),1020,645),('whole',([-195,197,-320],[-195,194,-40],88),950,950),('view',([-195,349,-214],[-195,94,-42],92),1140,570)]:
  if j==1 and nm!='whole':continue
  if j==0 and nm!='detail':continue
  ray.render(cam,W,H).save(w/('corner'+nm+str(j)+'.png'))
 print(j,flush=True)
