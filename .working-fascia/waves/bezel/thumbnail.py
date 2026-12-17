import zipfile,sys
from pathlib import Path
side='Nonplanar'
folder=Path('slice')
src=Path('../../build/flankplates.py').read_text()
src=src[src.index("r=open"):].replace("'flankpack/'+side+' skirt'","'pack/Nonplanar duct - print twice'").replace("'flankpack/H2S - '+side+' skirt.3mf'","'pack/H2S - Nonplanar duct.3mf'").replace('140,-310,660','-120,-240,760').replace('(0,0,3)','(0,0,16)').replace('cam.SetPosition(-120,-240,760)','cam.SetPosition(121,-124,776)')
exec(src.replace('../render.py','../../render.py').replace('121,-124,776','210,-133,776').replace('FocalPoint(0,0,16)','FocalPoint(147.25,116,16)').replace('Scale(202)','Scale(190)'))
