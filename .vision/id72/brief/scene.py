import sys
sys.path.insert(0,'..')
exec(open('../solidbg.py').read().split('def meshes')[0].replace('d*425','d*1700').replace("'far_clip':1000","'far_clip':3300").replace(')*310',')*1030').replace('w*2.2,h*2.2','w*7.25,h*7.25').replace('max_depth\':5','max_depth\':3').replace('bg=np.array([.889,.913,.921])','bg=np.array([.869,.871,.841])').replace('result=(sig+bg*(1-alpha)).clip(0,1)','result=np.concatenate([(sig/np.maximum(alpha,.0001)).clip(0,1),alpha.clip(0,1)**2.2],2)'))
import json,base64
def meshset(case):
 objs={}
 for j,(name,c,p,f) in enumerate(json.load(open('../sense/context.json'))+json.load(open('../sense/addons.json'))):
  if case=='bed' and name not in ['base','eye0','eye1','eye2','block0','block1','block2','z0','z1','z2','imu']:continue
  if name in ['spool','accBed','stereo','air','acc','ref']:continue
  if case=='cams' and name in ['tape','bridge','imu','feed','read0','read1','read2']:continue
  v=np.frombuffer(base64.b64decode(p),'f4').reshape(-1,3).astype(float);f=np.frombuffer(base64.b64decode(f),'u4').reshape(-1,3).astype(int)
  if name not in ('frame','rgb','head','beam','feed','bridge','tape'):v+=[-195,140.082,-311]
  if name=='rgb' and c=='333f4b':c='637789'
  if name=='frame' and c in ('222a32','303944','232c35'):c='353b40'
  if name in ['head','beam'] and name=='head':v+=[-48,0,0]
  if name=='frame' and c=='df202c':c='e94e2e'
  m=tm.Trimesh(v,f);m.vcolor=c;objs[name+str(j)]=m
 if case!='bed':
  for j,(x,l,col,rad) in enumerate([(60,57,'ce361c',86),(31,6,'e8e9e7',99),(91,6,'e8e9e7',99),(61,67,'4a4d52',26)]):
   m=tm.creation.cylinder(radius=rad,height=l,sections=110);m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[0,1,0]));m.apply_translation([x,137,-27]);m.vcolor=col;objs['roll'+str(j)]=m
 return objs
def output(case,dc,angle,W=670,H=690,sp=6):
 d=norm(np.array(angle));r=norm(np.cross(Z,d));v=norm(np.cross(d,r));A=np.stack([r,v,d],1)
 pts=np.vstack([m.vertices for m in dc.values()])@A
 T=A@((pts.min(0)+pts.max(0))/2);wid=max(np.ptp(pts,axis=0)[:2]*[1,W/H])*1.065
 im=render(dc,d,T,wid,W,H,sp)
 im.save(case+'.webp',quality=95)
 im.thumbnail((548,530));im.save(case+'.png')
 def xy(xyz):return ((np.array(xyz)-T)@A)[:2]*np.array([1,-1])/wid*[1,W/H]+.5
 coords={k:(xy(p)*100).round(1).tolist()for k,p in {'C':[-466,342,-53],'E':[-380,-126,-185],'F':[-10,-125,-47],'G':[60,386,-200],'N':[-243,142,-186],'imu':[-165,225,-307],'Z':[25,14,-359],'thermal':[-195,156,194],'feed':[63,297,18],'L':[-315,71,-358],'R':[-75,71,-358],'Back':[-195,256,-358]}.items()}
 json.dump(coords,open(case+'.json','w'))
if __name__=='__main__':
 for n,d in [('main',[.72,-1.52,.72]),('cams',[.55,-1.65,.83]),('bed',[.035,-.4,1])]:
  output(n,meshset(n),d,*( [1400,1430,56] if len(sys.argv)>1 else [650,664,6]))
