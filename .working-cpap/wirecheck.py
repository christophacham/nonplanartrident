from wire import *
def testwire(s):
 m=managers()
 # Cable starts on the flat face of its own boot. Ignore just this intended contact.
 m[2].remove_object('Umbilical boot')
 q=np.load(s+'.npz')
 marks=[]
 for k,(xy,st,ctrl) in enumerate(zip(a['xy'],q['st'],q['ctrl'])):
  line=W@ctrl
  hit=hits(line[::3],xy,m,r=3)
  if hit or st[2]<0:print(k,(xy+[125,122.451]).round(1),hit,st.round(2),flush=True)
  marks.append([*(xy+[125,122.451]).round(2),*st.round(3),hit])
 with open(s+'.csv','w') as f:
  z=csv.writer(f);z.writerow(['Bed X','Bed Y','Free cable arc','Bend radius','Hose gap','Saddle radial residual','Saddle tangent residual','Contact'])
  z.writerows(marks)
 print('cases',len(marks),'obstacle hits',sum(bool(v[-1]) for v in marks),'hose hits',sum(v[4]<0 for v in marks),flush=True)
testwire(sys.argv[1])
