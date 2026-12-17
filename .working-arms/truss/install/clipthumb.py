from pathlib import Path
import zipfile
folder=Path('clip')
s=Path('../../../.working-fascia/build/flankplates.py').read_text()
s=s[s.index('r=open'):].replace('../render.py','../../../.working-fascia/render.py')
s=s[:s.index("show('flankpack")]+"""show('Rear cable clip - four-wall lift',(.245,.27,.296),.14)
"""+s[s.index('cam=ren.GetActiveCamera()'):]
s=s.replace("'flankpack/H2S - '+side+' skirt.3mf'","'H2S - rear cable clip.3mf'").replace('140,-310,660','205,-390,705').replace('(0,0,3)','(9.9,10.2,6)').replace('Scale(202)','Scale(16.5)')
exec(s)
