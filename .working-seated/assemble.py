from mesh import *
def choice():
 pick=[22,485,458,1,7,11,17,46,55,76,90,102,133,135,151,157,162,187,201,224,236,344,262,280,296,313,321,330,338,347,357,370,378,390,398,400,405,415,429,436,441,442,453,456,470,475,484,490,494,495]
 ans={};orig=select('clast.json')
 for line in [*open('w10'),*open('wlast')]:
  w=line.split()
  if w[0].isdigit() and int(w[0]) in pick:
   i=int(w[0]);q=orig[i].copy()
   if set(q['w'])!=set(w[2:]):print('CHECK',q,w)
   q['h']=max(float(w[1]),q['h'])
   ans[i]=q
 return list(ans.values())
def selected():
 return [hextie(q) for q in choice()]+[item for item in special() if item[1]['id']!='TU1']
def items():
 a=makecables()
 hh=selected()+marker()
 return a+[b for b,j in hh]
def test(ass):
 def limits(a):
  b=a.BoundingBox();return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
 B=np.array([limits(o) for _,o,*_ in ass]);bad=[]
 for i,(name,s,col,grp) in enumerate(ass):
  for j in np.nonzero(np.all(B[i,1]>B[:,0],axis=1)&np.all(B[:,1]>B[i,0],axis=1))[0]:
   if j<=i:continue
   n,t,_,gr=ass[j]
   if s.distance(t)>.004:continue
   v=sum(abs(z.Volume())for z in s.intersect(t).Solids())
   if v>.00005:print('cross',name.split()[0],n.split()[0],round(v,5),flush=True);bad.append((i,j))
 print('pair conflicts',len(bad))
if __name__=='__main__':
 init('run12')
 ass=items();print('total',len(ass),flush=True)
 test(ass)
