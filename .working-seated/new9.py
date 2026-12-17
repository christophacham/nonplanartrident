import json
d=json.load(open('run8.json'));old=json.load(open('run6a.json'));raw=json.load(open('run5.json'))
for k in ['B01','B02']:
 j=int(k[-1])-1;p=d[k];p[:6]=[old[k][0],[-253,320-j*2,-541-j*2],[-222,317-j*2,-540-j*2],[-201,305-j*2,-526-j*2],[-181,292-j*2,-513-j*2.3]]
d['K01']=raw['K01'][:-2]+[[-59,329,-511.7],[-59,318,-512.0]];d['K01'][-2][-1]=-512;d['K01'][1][:2]=d['K01'][0][:2];d['K01'][2]=[-25,353,-534]
d['Z1']=raw['Z1'][:1]+[[-14.1,376.1,-541],[-28,353,-523]]+d['Z1'][3:]
for k in ['Z3','Z2','Z4']:
 p=d[k];p[1]=raw[k][1];
for k in ['A31','A32','A36']:
 p=d[k];i=4 if k=='A32' else 2
 p[i][2]=-532.0-2.9*['A31','A32','A36'].index(k)
for k in ['S01','F00','Z0']:
 p=d[k];p[1][2]=-536
json.dump(d,open('seed9.json','w'))
