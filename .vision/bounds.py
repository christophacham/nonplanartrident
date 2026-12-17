import pickle,numpy as np
def bounds(v):return np.round(np.r_[v[:,:3].min(0),v[:,:3].max(0)],2)
def load(n):return pickle.load(open('../'+n+'.pkl','rb'))
if __name__=='__main__':
 for k,(v,f)in load('.feed43/motion/corner/render').items():print(k,bounds(v))
 for i,(name,(v,f),c) in enumerate(load('.feed43/motion/corner/bed')):
  if i<7:print(i,name,bounds(v))
 for k,m in load('.working-dock/scene').items():print(k,bounds(m.vertices))
 for fn in ['10','40','41']:
  for i,n,c,b,m in load('.working-dd15/hw/'+fn):
   if max(m.extents)>170:print(fn,i,n[-42:],bounds(m.vertices))
