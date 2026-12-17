from pathlib import Path
s=Path('strength.py').read_text()
s=s.replace("dec=splu(K[free][:,free],permc_spec='MMD_AT_PLUS_A')", """import pyamg
from scipy.sparse.linalg import cg
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1)
A=K[free][:,free].tocsr()
X=p-p.mean(0)
block=np.hstack([np.tile(np.eye(3),(len(p),1)),np.column_stack([np.cross(X,d).reshape(-1)for d in np.eye(3)])])
pc=pyamg.smoothed_aggregation_solver(A,B=block[free],smooth=('energy',{'krylov':'cg'}),strength='symmetric').aspreconditioner()
def solve(rhs):
 v,info=cg(A,rhs,M=pc,rtol=2.e-7,maxiter=400)
 print('solve',info,np.linalg.norm(A@v-rhs)/np.linalg.norm(rhs))
 assert info==0
 return v""").replace('dec.solve(rhs[free])','solve(rhs[free])')
s=s.replace("from threadpoolctl import threadpool_limits\nthreadpool_limits(limits=1)","")
Path('elastic.py').write_text(s)
