from setup import *
d=Path('../.working-full')
def standard():
 init('n4')
 for k in ['S01','S10','S11','S12','M03','M06','M07','M08','F00','F01','F02','F10','F11','F12','E00','E01']:
  del R[k]
 return R
def offset(P,a):
 p=vec(P);a=vec(a);out=[p[0]+a]
 for x,y,z in zip(p,p[1:],p[2:]):
  u=unit(y-x);v=unit(z-y)
  b=a-u*(a@v)/(1+u@v)
  out.append(y+b);a=b-v*(b@v)
 out.append(p[-1]+a)
 return np.array(out)
active=['LP','LN','RP','RN','EC1','EC2','EV1','EV2']
def build():
 standard()
 p=json.load(open('n4.json'))
 for n,(m,k,t,yy) in enumerate([('M06','F00','L',189.87),('M07','F01','R',196.22),('M08','F02','EC',183.52)]):
  # merge the old post handoff into a continuous run
  a=p[m][:-1]+p[k][1:-3];a=a[:-1] if n==1 else a
  if n==0:a=a[:-1] if a[-1][0]>-180 else a
  cut=len(a)
  for j in range(2):
   c=1 if j==0 else -1
   v=([.685*c,0,0]if n!=2 else [0,.59*c,0])
   path=offset(a,v).tolist()
   if n==0:path+=[[-190-j*2,233,-514],[-190-j*2,211,-518],[-189-j*2,yy,-541]]
   if n==1:path+=[[-148,284-j*2,-519],[-175-j*2,250,-515],[-180-j*2,236,-532],[-181-j*2,yy,-544]]
   if n==2:path+=[[-176-j*2,249,-519],[-184-j*2,235,-538],[-185-j*2,yy,-542]]
   x=-168.346+(1 if j==0 else -1)*1.35
   path+=[[x,yy,-543.2-n*1.4],[x,yy,-535.6]]
   code=active[n*2+j];add(code,'Cooling',code,(['red','black'] if n!=2 else ['yellow','white'])[j],1.20 if n!=2 else 1.04,path,5)
 for j in range(2):
  k='EV'+str(j+1);y=368.95+2.44*j
  path=[[-78,352-j*3,-448],[-73,352-j*3,-448],[-58,353-j*3,-480],[-54,355-j*3,-496.75],[-29,355-j*3,-497.3],[-12.4,355-j*3,-497.4],[-12.4,y,-497.3],[-12.4,y,-519],[-13.5,350-j*2,-531],[-38,343-j*2,-521],[-48-j*3,319,-516],[-47-j*3,289,-515-j*2.7],[-88,289-j*2.6,-512],[-116,291-j*2.6,-513],[-144,290-j*2.7,-516],[-171,282-j*3,-522],[-198+j*5,283,-521],[-198+j*5,283,-530]]
  add(k,'Cooling',k,['red','black'][j],1.9,path,6)
 return R
def fromRun(name='ready'):
 build()
 for k,q in json.loads((d/(name+'.json')).read_text()).items():
  o=R[k];s,w,r=rounded(q,o['bend']);o.update(path=vec(q),points=w,radius=r,segments=s,length=np.linalg.norm(np.diff(w,axis=0),axis=1).sum())
 return R
if __name__=='__main__':
 build()
 print([(k,len(R[k]['path']),R[k]['radius'])for k in active])
 print(pairs(.015)[:13])
