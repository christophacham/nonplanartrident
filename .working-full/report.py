from full import *
create()
for k,o in R.items():
 s=o['segments'];l=[np.linalg.norm(b[1]-b[0])for b in [s[0],s[-1]]]
 if min(l)<.12:print(k,l)
print('ties',len(set(t for o in R.values()for t in o['ties'])))
print('missing',set(o[0]for o in json.load(open('../.working-native/ties.json')))-set(t for o in R.values()for t in o['ties']))
print('ends',len(set(r for o in R.values()for r,t in [o['frompins'],o['topins']])))
print('same',[(k,l)for k,l in Counter(tuple(t)for o in R.values()for t in [o['frompins'],o['topins']]).items()if l!=1])
