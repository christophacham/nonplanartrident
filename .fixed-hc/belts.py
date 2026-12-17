from screen import *
d=pickle.load(open(dd.parent/'hw/10.pkl','rb'))
for i,n,col,b,m in d:
 if i not in [361,362]:continue
 vs=m.vertices-org
 print(i,vs[(abs(vs[:,0])<32)&(vs[:,1]<60)][::max(1,len(vs[(abs(vs[:,0])<32)&(vs[:,1]<60)])//6)].round(2)[:6])
