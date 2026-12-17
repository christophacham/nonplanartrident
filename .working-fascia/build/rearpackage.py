import zipfile
from pathlib import Path
with zipfile.ZipFile('b06p/studio.3mf') as z,zipfile.ZipFile('rearpack/H2S - curved front.3mf','w',zipfile.ZIP_DEFLATED) as dest:
 for item in z.namelist():
  assert not item.endswith('.gcode')
  dest.writestr(item,z.read(item))
 for size in ['','_small']:
  name='plate_1'+size+'.png'
  dest.write(Path('b06p')/name,'Metadata/'+name)
