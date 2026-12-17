src=open('quickusb.py').read().split(" print(row")[0]
exec(src.replace("for row", "model=load('.feed43/motion/corner/render')\nfor row")+"""
 for off in ([0] if row['ID']=='C' else [0,8,10,12]):
  a=p+[0,off,0]
  h=tr.creation.box([15,15,22]);h.vertices=h.vertices@R.T+a-d*11
  pts=h.vertices
  margin=min(pts[:,1].min()+10,400-pts[:,1].max(),pts[:,0].min()+400,10-pts[:,0].max())
  sizes=[]
  for k in ['head','beam']:
   vert,face=model[k];q=vert[:,:3]
   mn=q[face].min(1)+[-125 if k=='head'else 0,-122.451,0];mx=q[face].max(1)+[125 if k=='head'else 0,127.549,0]
   sizes.append(np.min(np.linalg.norm(np.maximum(0,np.maximum(mn-h.bounds[1],h.bounds[0]-mx)),axis=1)))
  x=np.array([[xx-320,yy+30.8,-205.7] for xx in [0,250]for yy in [0,250]])-a
  fr=x@R; ang=np.degrees(np.arctan(fr[:,:2]/-fr[:,2:]))
  print(row['ID'],off,'frame',round(cm.min_distance_single(h),2),'edge',round(margin,2),'head/beam',np.round(sizes,1),'H/V',np.round(2*abs(ang).max(0),1),'min distance',round(np.linalg.norm(x,axis=1).min(),1),flush=True)
""")
