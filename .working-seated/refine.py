from deck import *
d=json.load(open('run1.json'))
for j in range(2):
 k='P0'+str(j+1);p=d[k]
 p[1:3]=[[-230,49.55+j*8,-546-j*4],[-215+4*j,49.55+j*8,-546-j*4],[-206+3*j,48,-532]]
 # preserve exit normal to terminal pocket for the second branch
 k='P0'+str(3+j)
 d[k].insert(-1,[-227,49.55+j*8,-542.5])
 # controller provisional connectors
d['F11'][0]=[-180,245,-530];d['F01'][-1]=[-175,250,-517]
d['F02'][-1]=[-171,254,-514]
# make room for 3-wire portal and under-controller bus
d['Z0'][1]=[-369.5,374,-541];d['F01'][1]=[-21,376.5,-535]
Path('seed2.json').write_text(json.dumps(d))
