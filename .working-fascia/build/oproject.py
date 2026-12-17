import zipfile
from pathlib import Path
with zipfile.ZipFile('openplate/studio.3mf') as z,zipfile.ZipFile('openpack/H2S - curved front.3mf','w',zipfile.ZIP_DEFLATED) as dest:
 for item in z.namelist():
  assert not item.endswith('.gcode')
  dest.writestr(item,z.read(item))
 for size in ['','_small']:
  name='plate_1'+size+'.png'
  dest.write(Path('openplate')/name,'Metadata/'+name)
