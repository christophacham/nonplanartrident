import csv,json
def d(k):return json.load(open(k+'.json'))
out=[]
for i,(group,rows) in enumerate(d('groups').items()):
 for k,od,col,name,pts in rows:
  for j,p in enumerate(pts):
   out.append([group,k,name,od,col,j,*p,0,0])
for k,pts,label in d('ties'):
 out.append(['Strap',k,label,0,'tie',0,*pts,0,0,0])
for k,(label,lo,hi) in d('mock').items():
 out.append(['Mock',k,label,0,'amber',0,*lo,*hi])
for j,(label,lo,hi) in enumerate(d('plugs')):
 out.append(['Plug','PL'+str(j+1),label,0,'dark',0,*lo,*hi])
with open('64 Harness points.csv','w')as f:
 c=csv.writer(f);c.writerow(['Group','ID','Label','OD','Color','Index','X','Y','Z','Radius or X2','Y2','Z2']);c.writerows(out)
print(len(out))
