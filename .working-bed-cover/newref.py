import trimesh as tm,os
from pathlib import Path
p=Path(os.environ["OUT"]).parent/'V14 servo mockup'/'Trident with V14 wiring.glb'
s=tm.load_scene(p)
print(len(s.geometry),s.bounds)
print(list(s.geometry.keys())[-14:]); print(list(s.graph.nodes_geometry)[:7])
