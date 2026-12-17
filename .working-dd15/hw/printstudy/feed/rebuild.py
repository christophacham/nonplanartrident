import numpy as np,os,sys
from pathlib import Path
from multiprocessing import Pool
target=Path.cwd()
base=Path(os.environ['ROOT'])/'.working-cpap'
sys.path.insert(1,str(base))
os.chdir(base)
src=Path('reach3.py').read_text().split("if __name__")[0].replace('  gg=M.T@gp','''  area=np.exp(-((p[:,0]+196.75)/36)**4-((p[:,1]-363)/48)**4)
  err=np.maximum(0,p[:,2]+76)*area
  err[:17]=0
  energy+=32*err@err
  gp[:,2]+=64*err*area
  gp[:,0]-=256*err**2*((p[:,0]+196.75)/36)**3/36
  gp[:,1]-=256*err**2*((p[:,1]-363)/48)**3/48
  gg=M.T@gp''')
h={};exec(src,h)
src=Path('wire3.py').read_text().split('if __name__')[0].replace('  gg=M.T@w','''  area=np.exp(-((q[:,0]+196.75)/28)**4-((q[:,1]-363)/46)**4)
  err=np.maximum(0,q[:,2]+69)*area
  err[:16]=0
  en+=24*err@err
  w[:,2]+=48*err*area
  w[:,0]-=192*err**2*((q[:,0]+196.75)/28)**3/28
  w[:,1]-=192*err**2*((q[:,1]-363)/46)**3/46
  gg=M.T@w''')
w={};exec(src,w)
q=np.load('motion496.npz');xy=q['xy'];controls=q['ctrl']
def process(i):
 hose=h['paths'](xy[i],controls[i],496.372,37,320)
 wire,stats=w['run']((xy[i],hose))
 print(i,h['stats'](hose).round(2),stats.round(2),flush=True)
 return hose,wire
with Pool(6) as pool:
 data=pool.map(process,range(121),chunksize=1)
for i,name in enumerate(['motion496','bundled']):
 np.savez(target/(name+'.npz'),xy=xy,ctrl=np.stack([v[i] for v in data]))
