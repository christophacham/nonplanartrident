from prepare import *
import re
def mesh(obj,idx):
 a=''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>\n'%tuple(k) for k in obj.vertices)
 b=''.join('<triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(k) for k in obj.faces)
 return f'<object id="{idx}" type="model"><mesh><vertices>{a}</vertices><triangles>{b}</triangles></mesh></object>'
def modify(side,look,wallcount,tl,root_end,rear_end):
 path=Path('slice'+look)/'front.3mf'
 with zipfile.ZipFile(path) as z:data={p:z.read(p) for p in z.namelist()}
 model=data['3D/3dmodel.model'].decode();cfg=data['Metadata/model_settings.config'].decode()
 objs=re.findall(r'<object id="(\d+)" type="model" name="[^"]+">.*?</object>',model,re.S)
 for index in objs:
  idx=int(index)
  sel=tr.load(side+str(idx-1)+'.stl')
  ctr=sel.bounds.mean(axis=0)
  lower=sel.bounds[0]-[1,1,1];upper=sel.bounds[1]+[1,1,1]
  upper[0]=rear_end if idx==3 else root_end
  modifier=tr.creation.box(extents=upper-lower)
  # bias the zone boundary so the wall ends are staggered
  modifier.apply_translation((upper+lower)*.5)
  v=modifier.vertices.copy()
  v[v[:,0]>upper[0]-1,0]+=v[v[:,0]>upper[0]-1,2]*.23+2.9
  modifier.vertices=v-ctr
  n,m=idx+10,idx+20
  model=model.replace(f'<object id="{idx}" type="model" name=',f'<object id="{n}" type="model" name=')
  model=model.replace('</resources>',mesh(modifier,m)+f'<object id="{idx}" type="model"><components><component objectid="{n}"/><component objectid="{m}"/></components></object></resources>')
  md=f'<part id="{m}" subtype="modifier_part"><metadata key="name" value="Carriage reinforcement - {wallcount} walls"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><metadata key="wall_loops" value="{wallcount}"/><metadata key="top_shell_layers" value="{tl}"/><metadata key="bottom_shell_layers" value="{tl}"/><mesh_stat face_count="12" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/></part>'
  cfg=re.sub(f'<part id="{idx}" subtype="normal_part">(.*?)</part>',lambda match:f'<part id="{n}" subtype="normal_part">'+match.group(1)+'</part>'+md,cfg)
  t=idx+30
  u=tr.creation.box(extents=(36,34,21))
  u.apply_translation([29.,0.,-3.9])
  u.vertices-=ctr
  model=model.replace(f'<component objectid="{m}"/>',f'<component objectid="{m}"/><component objectid="{t}"/>')
  model=model.replace('</resources>',mesh(u,t)+'</resources>')
  prev=md
  md=f'<part id="{t}" subtype="modifier_part"><metadata key="name" value="Guide seat - 6 walls"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><metadata key="wall_loops" value="6"/><metadata key="top_shell_layers" value="9"/><metadata key="bottom_shell_layers" value="9"/><mesh_stat face_count="12" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/></part>'
  cfg=cfg.replace(prev,prev+md)
 data['3D/3dmodel.model']=model.encode()
 data['Metadata/model_settings.config']=cfg.encode()
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for k,d in data.items():z.writestr(k,d)
if __name__=='__main__':
 side,label,w,h,w0,h0,x,r=sys.argv[1:]
 look=side+'_'+label
 plate(side,int(w),int(h),0,look)
 modify(side,look,int(w0),int(h0),int(x),int(r))
