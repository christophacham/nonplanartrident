from screen import *
import json
def wires():
 paths=json.load(open('../.working-full/paths.json'))
 return {item['id']:(np.asarray(item['points'])-org,item['diameter']/2) for item in paths if item['id'][0]=='H'}
def tubes():
 return {k:tm.util.concatenate([tm.creation.cylinder(radius=r,segment=[a,b],sections=12)for a,b in zip(path,path[1:])if np.linalg.norm(a-b)>.001])for k,(path,r) in wires().items()}
if __name__=='__main__':
 c,h=pickle.load(open('check.p','rb'));tight(cm(tubes()),cm(c|Hmes(-8.6)),.3)
 for k,(a,r)in wires().items():
  print(k,np.round(a[::12],1).flatten())
