from pathlib import Path
src=Path('web/passive.txt').read_text()
assert src==Path('../outputs/R2 250/Crossbow M3 option/Source/39D M3 screw option.fs').read_text()
old=Path('../.spring-dock/mount39/39A Passive cutter cycle.fs').read_text()
extra=old[old.index('// Separate feature'):].replace('Install passive dock','Install M3 dock').replace('mountSpringDock','mountM3Dock').replace('[10,13,1,3,1,2,1]','[10,14,1,3,1,2,1]').replace(' != 31',' != 32').replace('31-part','32-part').replace('original tab 39 import','original tab 39C import').replace('0.25,25.7','-0.75,25.7').replace('mountTravel39','m3Travel39').replace('Pin drop (0 parked, 11 down)','Screw drop (0 parked, 11 down)')
assert 'size(solids) != 32' in extra and '0.75,25.7' in extra
s=src+'\n\n'+extra
Path('install/web/mount.txt').write_text(s)
print(len(src),len(s))
c=Path('../.spring-dock/mount39/check.py').read_text().replace('Spring return Crossbow','Crossbow M3 option').replace('39B Crossbow - installed passive dock','39E Crossbow - installed M3 dock').replace('total==24','total==25')
c=c.replace('sys.path.insert(0,str(source))',"""import shutil
if not (work/'source').exists():shutil.copytree(source,work/'source')
sys.path.insert(0,str(work/'source'))""")
Path('install/check.py').write_text(c)
