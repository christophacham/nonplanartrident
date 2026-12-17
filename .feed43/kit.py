from pathlib import Path
import zipfile,shutil,numpy as np,trimesh as tm,os
d=Path(os.environ['R2'])/'Bambu feed'
d.mkdir(exist_ok=True)
s=Path('snap')
for p in ['43 Bambu 1 kg and PTFE.step','PTFE snap guide - print 2.stl','PTFE snap guide - print 2.step','Close.png','Clipped.png','Rear.png','Spool.png','Installed.png','Travel.html','Fit data.csv']:
 shutil.copy2(s/p,d/p)
src=d/'Source'
src.mkdir(exist_ok=True)
for f in ['build.py','stations.npz','loop.npy']:shutil.copy2(s/f,src/f)
g=tm.load(next(d.glob('*.stl')))
print('guide',g.bounds,g.volume,g.is_volume,len(g.split()))
z=d/'PTFE guide pair.3mf'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as a:
 a.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 a.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
 mesh=''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(v)for v in g.vertices)
 tri=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(f)for f in g.faces)
 build=''.join(f'<item objectid="1" transform="1 0 0 0 1 0 0 0 1 {x} 169 0"/>' for x in [158,192])
 a.writestr('3D/3dmodel.model',f'<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Trident R2 • PTFE guide pair</metadata><resources><object id="1" type="model" name="Sliding hose guide"><mesh><vertices>{mesh}</vertices><triangles>{tri}</triangles></mesh></object></resources><build>{build}</build></model>')
a=tm.load_scene(z);print('instances',len(a.graph.nodes_geometry),a.bounds);assert len(a.graph.nodes_geometry)==2
