from rack import *
a=lines(True,153.251)
with (work/'live.pkl').open('wb') as f:pickle.dump(Group(a),f)
print(len(a),all(s.isValid() for n,c,s in a.cad),a[4][2].bounds,flush=True)
