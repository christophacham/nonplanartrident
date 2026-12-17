from deck import *
import pickle
g=pickle.load(open('obs.pkl','rb'))
def rig(ex=[]):
 ts=[]
 for k,(v,f) in g.items():
  if any(k.startswith(a)for a in ex):continue
  if v[:,2].min()>=-508.9 or v[:,2].max()<-540:continue
  ts.append(tr.Trimesh(v,f,process=False))
 return tr.util.concatenate(ts)
if __name__=='__main__':
 m=rig(['01 ','02 ','03 ','04 '])
 xy=np.array([(x,y)for x in range(-374,-10)for y in range(12,379)])
 o=np.column_stack([xy,np.full(len(xy),-508.003)])
 loc,i,j=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1)),multiple_hits=False)
 H=np.full((400,400),78.)
 H[-xy[i,0],xy[i,1]]=-508-loc[:,2]
 np.save('h',H)
 for x,y in [(-234,80),(-270,56),(-252,145),(-280,155),(-92,150),(-120,262),(-112,290),(-180,260),(-210,130),(-122,70),(-333,290)]:
  print(x,y,H[-x,y],H[-x-6:-x+7,y-5:y+6].min())
