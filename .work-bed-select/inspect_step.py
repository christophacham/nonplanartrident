from pars import *
def xyz(q):
 return np.array([float(x) for x in line(q).split(b',(',1)[1].split(b')')[0].split(b',')])
def loc(a):
 o,z,x=map(xyz,refs(a))
 M=np.eye(4); M[:3,:]=np.array([x,np.cross(z,x),z,o]).T;return M
def matrix(n):
 a,b=refs(refs(refs(ctx[pds[n]])[0])[-1]);return loc(b)@np.linalg.inv(loc(a))
def part(n):return line(n).split(b"'")[1].decode()
def walk(n,M=np.eye(4),path=()):
 W=M@matrix(n)
 if n in (7443,7444,7445,7448,7449,7350,7446,7447,7454,7451,7452) or 7353 in path or n==7353 or (7484 in path and (len(path)<=3 or '2020' in part(n) or 'GE5' in part(n))):
  print(*path,n,part(n), W[:3,3].round(2))
 for j,(u,v) in edges.items():
  if u==edges[n][1]:walk(j,W,path+(n,))
if __name__=='__main__':
 walk(7484);walk(7487)
