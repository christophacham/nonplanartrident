from pathlib import Path
from mo75 import *
s=Path('viewdata.py').read_text().replace('from show74 import *','from mo75 import *').replace("Path('orbit/data64')","Path('preview75/data')").replace("if n.startswith('74-01'):shift=[0,-12,0]","if n=='Keeper':shift=[11,0,0]").replace('list(-D*17)','list(-D*12)')
exec(s)
page=Path('orbit/page.html').read_text().replace('74 / DownDraft nozzle camera','75 / DownDraft camera preview').replace('DownDraft &nbsp; 74','DownDraft &nbsp; 75 · Concept').replace('Nozzle camera and clamp','Integrated nozzle camera').replace('Front clamp','Front').replace('Cover fit','Faceplate').replace('Original cover','Integrated cover').replace('Printed mount','Sliding keeper').replace('Lacing','Lead').replace('#998441','#28313a').replace('Geometry study · Camera details and wire exit are estimates','Preview only · Camera dimensions and wiring estimated')
page=page[:page.index('const views=')]+"""const views={
 lens:[[28,83,-132],[0,-15,12],49,36,'The red faceplate carries the lens directly. The six integrated LEDs face the nozzle.'],
 front:[[29,-122,-32],[0,-20,23],85,62,'The original fixing holes stay accessible. The angled socket grows from the lower edge of the cover.'],
 lip:[[47,93,-54],[0,-19,21],76,66,'Red cover with integrated camera seat, existing screws and one removable keeper.'],
 wire:[[52,105,61],[2,-22,16],36,27,'The flexible leads turn into a side channel. The short breakout shown is a routing concept.'],
 explode:[[36,114,-60],[1,-15,12],52,40,'Remove the dark keeper sideways and slide the module out along the bore. Wiring is hidden for clarity.'],
 module:[[-90,65,-70],[0,-20,13],15,15,'EZON 5 mm module with integrated LED ring. Confirm the barrel profile and working distance on a sample.']
}
"""+page[page.index('function light('):]
page=page.replace('m.visible=mode', 'm.visible=mode').replace('d).multiplyScalar(amt)','d).multiplyScalar(n==="Keeper"?Math.min(1,amt*3):Math.max(0,(amt-.3333)/.6667))')
page=page.replace('Flex|Lead|Lead','Flex|Lacing|Lead')
p=Path('orbit');pkg=p/'package'
html=page.replace('THREE_LIB',(pkg/'build/three.min.js').read_text()).replace('LICENSE_TEXT',(pkg/'LICENSE').read_text()).replace('ORBIT_SOURCE',(pkg/'examples/jsm/controls/OrbitControls.js').read_text().split("from 'three';")[1].split('export {')[0]).replace("CAD_DATA",Path('preview75/data').read_text())
(out/'Rotate the faceplate.html').write_text(html)
