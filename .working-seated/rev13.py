import json
p=json.load(open('run12.json'));p['M04'][1:2]=[[-165.5,364,-493.45],[-151,365,-493.45],[-136,366,-496.72]]
json.dump(p,open('run13.json','w'))
