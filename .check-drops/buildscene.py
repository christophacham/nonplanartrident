from sites import *
exec(open('sites.py').read().split("if __name__=='__main__':")[1].split(' for k,(r,pp)')[0].replace('\n ','\n'))
for i in (3,4):add('sample '+str(i),piece(i))
for name in ['dc_a','dc_b','saddle','tie_a','tie_b']:
 add(name,tr.load('../.working-bay-review/'+name+'.stl'))
for k in list(nodes):
 if k.startswith(('HX485','HX458')):del nodes[k]
data={}
for k,(v,f) in nodes.items():
 if v[:,2].min()>-404 or v[:,2].max()<-550:continue
 data[k]=(v.astype(np.float32),f.astype(np.int32))
exec(open('../.working-seated/scene.py').read().split('from harness import *')[1].split('def audit')[0].replace("data=pickle.load(open('obs.pkl','rb'))","pass"))
