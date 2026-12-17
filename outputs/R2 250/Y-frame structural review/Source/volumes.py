from structure import *
with open(results/'Body volumes.csv','w') as f:
 w=csv.writer(f);w.writerow(['part','group','volume','x','y','z','dx','dy','dz'])
 for n,g,c,m,k in revised():
    b=bounds(g);w.writerow([n,m,round(g.Volume()/1000,4),*(np.array(g.Center().toTuple())-cen).round(2),*(b[1]-b[0]).round(1)])
