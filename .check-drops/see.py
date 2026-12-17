from rout import *
for k,v in json.load(open(sys.argv[1]+'.json')).items():
 X[k]=np.array(v);a=update(k)
 print(k,'min',a[1:-1,3].min().round(2),'rchange',np.where(np.abs(a[:,3]-rads[k])>.05)[0])
 if k in ['LP','LN','K04','K05','EV1','EV2']:print(a[:ends[k]+1].round(1).tolist())
