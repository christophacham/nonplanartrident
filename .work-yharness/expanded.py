from check import *
from route import active
from collections import Counter
activeparts=[(n,col,m,'wire',g)for n,g,col,m in active() if m=='bed' and 'MZ' not in n]
rest=[item for item in a+b if item[2]!='bed']
aux=[item for item in a+b if item[2]=='bed' and item[3]=='local']+activeparts
moving=cm(rest+c)
leads=cm(aux)
results=[]
for t,h,l in [(0,0,0),(20,5,0),(0,0,-110),(0,0,90)]+[(i,j,0)for i in range(5,31,5) for j in range(0,360,5)]:
 m=pos(t,h,l)
 for n,co,mo,la,g in rest:moving.set_transform(n,mat(m[mo]))
 for n,co,mo,la,g in aux:leads.set_transform(n,mat(m[mo]))
 co,ii=leads.in_collision_other(moving,return_names=True)
 if ii:print(t,h,l,ii,flush=True)
 results.append([t,h,l,' + '.join(str(i)for i in ii)])
with open(out/'Checks'/'Attached lead sweep.csv','w',newline='')as f:
 w=csv.writer(f);w.writerow(['Tilt','Heading','Lift','Attached lead vs moving supports and fixed case']);w.writerows(results)
print('clash poses',sum(i[3]!=''for i in results))
