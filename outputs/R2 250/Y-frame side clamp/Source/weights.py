from clamp import *
import csv,re
ps=[*join(),*list(groups('lift'))[1:],*ties()]
import inverted as ik
cen=ik.geometry()[0]
print(cen)
with (here/'Checks/Body volumes.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow('part group volume x y z dx dy dz'.split())
 for n,c,m,l,g in ps:
    a,b=bb(g)
    w.writerow([re.sub(' [0-9]{3}$','',n),re.sub('[012]$','',m),round(g.Volume()/1e3,6),*(np.array(g.Center().toTuple())-cen).round(3),*(b-a).round(3)])
