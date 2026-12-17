from pathlib import Path
import os
p=Path(os.environ['TARGET'])/'scripts/hardware'/'pack-heads.py'
s=Path('graphics2.py').read_text()
s='''"""Extract shared bodies, fan positions and hotend modules from installed V20 CAD.

The source GLB uses metres and lays out heads as parent transforms. Read local
geometry to undo the sheet layout. Keep all positions in mm for the web viewer.
"""
from tempfile import TemporaryDirectory
import argparse
'''+s
s=s.replace("root=Path(os.environ['ROOT'])\ndest=Path('tmpweb')",'''parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("dest",type=Path)
parser.add_argument("--gltfpack",default="gltfpack")
args=parser.parse_args()
dest=args.dest''').replace("root/'outputs/DownDraft20/DD20 - 15 installed heads.glb'","args.source")
s=s.replace(" s.export(name+'.glb')"," with TemporaryDirectory() as scratch:\n  raw=Path(scratch)/(name+'.glb')\n  s.export(raw)").replace(" path=dest","  path=dest").replace(" subprocess.run(['tools/node_modules/.bin/gltfpack','-i',name+'.glb'", "  subprocess.run([args.gltfpack,'-i',str(raw)").replace('def normals(m):', '''def normals(m):
 # Split normals at machined edges but keep smooth highlights on round parts.''').replace(' for k,v in a.geometry.items():',''' # Front cover and heatsink fan move together by 0, 6 or 20 mm.
 for k,v in a.geometry.items():''').replace("  for n in a.graph.nodes_geometry:",'''  # Include just the seated mount, hotend and its fasteners.
  for n in a.graph.nodes_geometry:''').replace("  export('head%02d'%(i+1),gr)","  if not gr: raise ValueError(f'Missing hotend {i+1}')\n  export('head%02d'%(i+1),gr)")
p.write_text(s)
