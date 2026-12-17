from pathlib import Path
import subprocess
modules=Path('../layerbench/web/node_modules')
subprocess.run([str(modules/'.bin/rolldown'),'review.js','--minify','--format','iife','--platform','browser','--file','roll.js'],check=True)
dest=Path('../outputs/R2 250/WAGO placement');dest.mkdir(exist_ok=True)
page=Path('page.tpl').read_text().replace('__MESHES__',Path('scene.dat').read_text()).replace('__JS__',Path('roll.js').read_text().replace('</script','<\\/script')).replace('__NOTICES__',(modules/'three/LICENSE').read_text()+'\n'+(modules/'fflate/LICENSE').read_text()+'\n'+Path('../outputs/R2 250/Source/Voron LICENSE').read_text())
(dest/'Inspect mounts.html').write_text(page)
