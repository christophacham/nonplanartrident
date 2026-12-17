from rout import *
a=json.load(open('three.json'))
for k in ['K02','K03']:
 a[k].insert(8,[-151 if k=='K02' else -153.4,300,-515])
a['EC1'][2][2]=-462
a['EC2'][2][2]=-466
json.dump(a,open('fourstart.json','w'))
