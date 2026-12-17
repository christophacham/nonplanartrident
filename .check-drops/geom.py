import pickle,numpy as np,trimesh as tr
db=pickle.load(open('../.working-wire-motion/actual.pkl','rb'))
def get(k):return tr.Trimesh(*db[k],process=False)
if __name__=='__main__':
 for k in ['fan0','fan1','fan7','fan6']:
  m=get(k)
  for z in [-499,-445,-428,-414,-399,-392]:
   a=m.section([0,0,1],[0,0,z])
   if a:
    print(k,z,' '.join(str(np.r_[p.min(0)[:2],p.max(0)[:2]].round(1).tolist()) for p in a.discrete if len(p)>3)[:210])
