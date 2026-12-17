from inner75 import *
p=Path('preview75/light.pkl')
q=pickle.load(p.open('rb'))
q[1]=('Keeper',*tess(clip()),'283745')
pickle.dump(q,p.open('wb'))
