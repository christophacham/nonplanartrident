import json
p=json.load(open('run13.json'))
for j in range(4):
 k='FL'+str(j+1);q=p[k]; y=55.52-(j//2)*1.9; z=-509.15-1.95*(j%2)
 q[9:11]=[[-286-(j//2)*2.,78,q[9][2]],[-286.9-(j//2)*2.1,y,z],[-262,y,z],[-238,y,z],[-221,54.6,-509.15-1.9*j]]
json.dump(p,open('seed15.json','w'))
