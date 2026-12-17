from rout import *
a=json.load(open('two.json'))
for k in ['LP','LN']:
 a[k][6][2]=-509.4 if k=='LP' else -509.4
 a[k][6][1]=282 if k=='LP' else 286
 a[k][5][1]=254 if k=='LP' else 257
 a[k][5][2]=-512.2 if k=='LP' else -513
for k in ['EV1','EV2']:
 i=int(k[-1])-1
 a[k][7]=[-54-i*1.6,329,-512+i*.5]
 a[k][9]=[-58-i*2.28,284,-511.3]
 a[k][8]=[-58-i*2.28,302,-511.3]
for k in ['K02','K03']:
 a[k][6]=[-153 if k=='K02' else -158,312,-511]
 a[k][7]=[-153 if k=='K02' else -158,300,-511]
json.dump(a,open('seed.json','w'))
