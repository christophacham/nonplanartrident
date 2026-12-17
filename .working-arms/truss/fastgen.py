from pathlib import Path
src=Path('studyload.py').read_text()
src=src[:src.index(' if False:')] + ''' sys.path.insert(0,"fastlib")
 from cvxopt import spmatrix,matrix,cholmod
 lt=sparse.tril(K).tocoo()
 A0=spmatrix(lt.data,lt.row.astype('int64'),lt.col.astype('int64'),K.shape)
 fac=cholmod.symbolic(A0)
 cholmod.numeric(A0,fac)
 def solve(f):
  a=matrix(f);cholmod.solve(fac,a)
  return np.asarray(a).ravel()
''' +src[src.index(' values=[]'):]
Path('fast.py').write_text(src)
