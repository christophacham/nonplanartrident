from prepare import *
z=zipfile.ZipFile(Path.home()/'Downloads/R2 50B four-panel comparison.zip')
assert len(z.namelist())==4
for i in [1,3,4,2]:
 old=tr.load(ref/f'export{i}.stl')
 src=z.read(next(n for n in z.namelist() if f'0{i} ' in n))
 m=tr.load(io.BytesIO(src),file_type='stl')
 print('part',i,'vol',m.volume,'delta',m.volume-old.volume,'hash',m.identifier_hash==old.identifier_hash,'solid',m.is_volume,'degenerate',sum(~m.nondegenerate_faces()),flush=True)
 if i!=2:
  assert old.identifier_hash==m.identifier_hash;continue
 Path('02.stl').write_bytes(src)
 print('individual export matches',src[80:]==(Path.home()/'Downloads/R2 panel 02 four tie bridges.stl').read_bytes()[80:])
 print('expected addition',4*178.46552753,flush=True)
 for x,y in xy:
  roi=m.vertices[(abs(m.vertices[:,0]-x)<3.5)&(abs(m.vertices[:,1]-y)<4.1)&(m.vertices[:,2]<-507.99)]
  print('bridge',x,y,len(roi),roi.min(0),roi.max(0),flush=True)
  assert len(roi)>200 and np.allclose(roi.max(0)-roi.min(0),[6.8,8,5],atol=.01)
 assert abs(m.volume-old.volume-4*178.46552753)<2
 savepart(m,i-1)
