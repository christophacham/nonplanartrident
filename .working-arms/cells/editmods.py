from pathlib import Path
p=Path('mod.py').read_text()
a=p[p.index('  md='):p.index(" data['3D/3dmodel.model']=model")]
b=a.replace("id=\"{m}\"","id=\"{t}\"").replace("Carriage reinforcement - {wallcount} walls","Guide seat - 6 walls").replace('value="{wallcount}"','value="6"').replace('value="{tl}"','value="9"').split('  cfg=re.sub')[0]
p=p.replace(a,a+'''  t=idx+30
  u=tr.creation.box(extents=(36,34,21))
  u.apply_translation([29.,0.,-3.9])
  u.vertices-=ctr
  model=model.replace(f'<component objectid="{m}"/>',f'<component objectid="{m}"/><component objectid="{t}"/>')
  model=model.replace('</resources>',mesh(u,t)+'</resources>')
  prev=md
'''+b+'''  cfg=cfg.replace(prev,prev+md)
''')
Path('dual.py').write_text(p)
