import json
p=json.load(open('run10.json'));old=json.load(open('run9.json'))
p['PU1'][:4]=[[-304.4,41,-571.9],[-304.4,49.5,-571.9],[-285,89.6,-547],[-282,91.75,-531]]
p['D12'][3][0]=p['D12'][4][0]=-207.62
p['Z1'][2][0]=-13.5
# swing side controlled to land parallel to the lead passing out the corner
p['Z1'][1][2]=-543.8
json.dump(p,open('seed12.json','w'))
