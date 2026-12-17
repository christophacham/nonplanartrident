from pathlib import Path
s=Path('../../.working-cpap/cfd/gen.py').read_text()
s=s.replace("fluid[:,:,:k0]=tdata['fluid'][sel]","fluid[:,:,:k0]=tdata['body'][sel]<3")
s=s[:s.index('for k in [')] +"""def gridmask(k,isTwo):
 m=tm.load(k+'.stl')
 res=.165
 g=[np.arange(a-.52,b+.52,res) for a,b in m.bounds.T]
 v=vox(m,*g)
 coord=(abs(X) if isTwo else X,Y,Z)
 ix=tuple(np.clip(np.rint((a-b[0])/res).astype(np.int32),0,len(b)-1) for a,b in zip(coord,g))
 return v[ix]>0
key=sys.argv[5]
wall=gridmask('out'+key,True)
oldlip=(abs(X-0.0)>12.9)&(abs(X)<19.13)&(Y>-16.1)&(Y<14.6)&((abs(X)-16.135)**2+(Z-19.445)**2 < 2.93**2)
fluid &= ~wall & ~oldlip
lip=wall[:,:,k0-1]|oldlip[:,:,k0-1]
flow=gridmask(key,True)|gridmask('upper',False)
# Seal the joint at the inlet
fluid|=flow
""" +s[s.index('# Match a'):]
s=s.replace('h=.82 if fine else 1.18','h=.92 if fine else 1.18')
s=s.replace('p=np.stack(np.meshgrid(x,y,z,indexing=\'ij\'),axis=-1)','p=np.stack(np.meshgrid(x,y,z,indexing=\'ij\'),axis=-1)')
Path('gen.py').write_text(s)
