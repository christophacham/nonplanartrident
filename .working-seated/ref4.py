from deck import *
d=json.load(open('run3.json'))
for j in range(2):
 x=-165.9+2.7*j
 d['P0'+str(j+1)][4:8]=[[-189,65,-518-j*3],[x,62,-519-j*3],[x,49,-517-j*1.5],[x,42,-515-j*1.4],[x,28,-518-j*3]]
 x=-165.7+2.5*j
 d['P0'+str(j+3)][4:7]=[[x,30,-516],[x,47,-510],[x,60,-509.8],[-186,64,-511-j*2]]
# low rear section passes a right-side tie shared with the isolated heater pair
for j,k in enumerate(['A31','A32','A36']):
 p=d[k]; jx=-103+2.55*(j-1)
 loc={'A31':5,'A32':7,'A36':5}[k]
 t=[[-141,311+j*3,-510-j*2.66],[-141,329,-511-j*2.4],[-121,331-j*3,-510.2-j*2.5],[jx,330-j*3,-509.6],[jx,343,-509.7]]
 if j!=2:t+=[[jx,352-j*4,-510.4],*p[loc+2:]]
 else:t+=[e for e in [p[-1]]]
 d[k]=p[:loc]+t
# LRS terminal bundle anchor approach from +Y
for i,k in enumerate(['A02','A03']):
 p=d[k]
 if i==0:d[k]=p[:3]+[[-314,321,-519],[-314,327,-510.1],[-314,347,-510],[-269,347,-509.6],[-251,345,-510.5],p[-1]]
 else:d[k]=p[:3]+[[-296,325,-516],[-296,342,-511],[-275,341,-512],p[-1]]
# Avoid fan clash center
d['S11'][1]=[-156,211,-512];d['S10'][1]=[-156,211,-510]
for i,k in enumerate(['Z0','F00','S01']):
 p=d[k]
# Raise bundles to cross one another only at intersections.
d['PU1'][6][2]=-516.6
# improve on-deck grip line across right rear
p=d['K01'];p[-2:]=[[-47,354,-520],[-55,347,-512],[-55,329,-511.6],[-59,318,-512]]
# Separate sensors at front on X
d['Z4'][2]=[-41,64,-541]
# rear top fixed cables lie against smooth face
for k,dep in [('M04',-496.73),('M06',-498.36),('M07',-498.36),('M08',-498.36)]:
 p=d[k]
 if k=='M04':
  p[1][2]=p[2][2]=p[3][2]=dep;p[3][1]=371.6
 if k in ['M06','M07']:
  p[3][2]=dep;p[4][2]=dep
 if k=='M08':
  p[3][2]=-494;p[4]=[-24.2,362,-493];p[5]=[-23,364,-494]
Path('seed4.json').write_text(json.dumps(d))
