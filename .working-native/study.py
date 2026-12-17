from setup import *
import pickle
init('last')
g=pickle.load(open('obs.pkl','rb'))
for k,(v,f) in g.items():
 if np.max(v[:,0])< -73 or np.min(v[:,0])>-9 or v[:,1].min()>128 or v[:,1].max()<60 or v[:,2].min()>-508:continue
 if np.max(np.ptp(v,axis=0))>240:continue
 print(k[:33],np.round(v.min(0),1),np.round(v.max(0),1))
