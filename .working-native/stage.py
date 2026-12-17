import json
p=json.load(open('n3.json'))
p['A10'][-2:]=[[-231,314,-525],[-229,314,-540],[-229,309,-540]]
for k in ['A11','A12']:
 x=p[k][-1][0];p[k].insert(-1,[x,315,-540])
json.dump(p,open('nseed4.json','w'))
