from qual2 import *
def pick(k):
 cand=[]
 for file in Path('clips').glob(str(k)+'_*.npz'):
  a=dict(np.load(file))
  if abs(a['stations'][0]-120.44)>.001:continue
  s=ratings(a);s[0]+=.65
  cand.append((min(s),str(file),s,a))
 return max(cand)
if __name__=='__main__':
 for k in range(-1,121):
  score,file,ss,a=pick(k)
  if score<0.022 or not file.endswith('_5.npz'):print(k,file,ss.round(2),a['s'].round(2))
