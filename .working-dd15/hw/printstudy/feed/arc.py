s=open('checkfit.py').read().split('p=runs')[0]
s=s.replace('start+[0,0,33],start+[0,5,69],start+[22,27,91]','start+[0,0,31],start+[0,0,56],start+[0,28,56]').replace('u+[54,54,54]', 'u+[0,114,0]').replace('(z-106)','(z-126)').replace('x*.21-78','x*.21-72').replace('z*.14+52','z*.14+72').replace('458','475')
s=s.replace('start+[0,0,31],start+[0,0,56],start+[0,28,56]','start+[0,0,33],start+[0,0,56],start+[0,38,56]')
open('newfit.py','w').write(s+'\np=runs(x,z,38)')
exec(open('envelope.py').read().replace('checkfit.py','newfit.py'))
p=runs(x,z,38)
step=np.diff(p,axis=1);l=np.linalg.norm(step,axis=2)
r=(l[:,1:]+l[:,:-1])/2/np.linalg.norm(np.diff(step/l[:,:,None],axis=1),axis=-1)
print('r',np.percentile(r.min(1),[0,5,50]),'L',length(p).min(),length(p).max(),'H',p[...,1].max(),'minheight',p[...,1].max(1).min(),'max X',p[...,0].max(), 'r center',r[60].min())
