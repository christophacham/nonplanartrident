import json
a=json.load(open('run16.json'));b=json.load(open('run15.json'))
for k in a:
 if k.startswith('FL'):a[k]=b[k]
json.dump(a,open('last.json','w'))
s=[q for q in json.load(open('crun16.json')) if not any(k.startswith('FL')for k in q['w'])]+[q for q in json.load(open('crun15.json')) if any(k.startswith('FL') for k in q['w'])]
json.dump(s,open('clast.json','w'))
