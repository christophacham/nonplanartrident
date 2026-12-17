from pathlib import Path
s=Path('toolcheck.py').read_text()
s=s.replace(' cap=air(v)',' cap=air(v)\n if tag.startswith("Bri"):\n  off=-v[:,0]*.7193398+(v[:,1]-18)*.69465837\n  if cap.any():print("inlet station",off[cap>0].min(),off[cap>0].max(),flush=True)\n  cap=cap*(off<34)')
Path('audit.py').write_text(s)
