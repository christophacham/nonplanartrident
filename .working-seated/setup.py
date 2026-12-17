from revised import *
def init(file='run2'):
 R.clear();make()
 p=json.loads(Path(file+'.json').read_text())
 for k,o in R.items():
  pts=p[k];seg,sm,rad=rounded(pts,o['bend'])
  o.update(path=vec(pts),segments=seg,points=sm,radius=rad,length=np.linalg.norm(np.diff(sm,axis=0),axis=1).sum())
 return R,T
