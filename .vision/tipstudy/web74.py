from pathlib import Path
root=Path('../../outputs/R2 250/74 Nozzle camera')
p=Path('orbit');pkg=p/'package'
html=(p/'page.html').read_text().replace('THREE_LIB',(pkg/'build/three.min.js').read_text()).replace('LICENSE_TEXT',(pkg/'LICENSE').read_text()).replace('ORBIT_SOURCE',(pkg/'examples/jsm/controls/OrbitControls.js').read_text().split("from 'three';")[1].split('export {')[0]).replace("CAD_DATA",(p/'data64').read_text())
(root/'Inspect mount.html').write_text(html)
