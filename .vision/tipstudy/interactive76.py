from views76 import *
src=Path('viewdata.py').read_text().replace('from show74 import *','')
src=src.replace("Path('orbit/data64')","Path('v76/data')").replace('if n.startswith(\'EZON\'):shift=list(-D*17)',"if n.startswith('EZON'):shift=list(-D*15)")
src=src.replace('fixed|air|fan|assembly','fixed|air|fan|body').replace('not in assembly','not in body').replace('if n in assembly','if n in body')
exec(src)
s=Path('view75.py').read_text().split("page=Path('orbit/page.html')")[1]
s="page=Path('orbit/page.html')"+s
s=s.replace('75 / DownDraft camera preview','76 / Snap-fit nozzle camera').replace('DownDraft &nbsp; 75 · Concept','DownDraft &nbsp; 76').replace('Integrated nozzle camera','One-piece camera cover').replace('Sliding keeper','Camera housing').replace('Lead\').replace(\'#998441\',\'#28313a','USB lead\').replace(\'#998441\',\'#0ab6bb')
s=s.replace('Preview only · Camera dimensions and wiring estimated','Centred CAD routing · Camera dimensions estimated')
s=s.replace("Red cover with integrated camera seat, existing screws and one removable keeper.","Both latch arms are printed into the cover. The standard cover fasteners stay in use.").replace("The flexible leads turn into a side channel. The short breakout shown is a routing concept.","The lead leaves the right channel. NC76 follows the shared loom to the USB handoff above the rear rail.")
s=s.replace("Remove the dark keeper sideways and slide the module out along the bore. Wiring is hidden for clarity.","Lay the lead through the slot and slide in the module. Only the board moves in this view. Check finger flex on a sample.")
s=s.replace('d).multiplyScalar(n==="Keeper"?Math.min(1,amt*3):Math.max(0,(amt-.3333)/.6667))','d).multiplyScalar(amt)').replace("Path('preview75/data')","Path('v76/data')").replace("out/'Rotate the faceplate.html'","out/'Inspect 76.html'")
s=s.replace("p=Path('orbit');pkg", """page=page.replace('>Wire exit</button>','>Wire exit</button><button data-mode=loom>USB run</button>').replace('>Exploded</button>','>Insert camera</button>').replace(" module:[[", " loom:[[105,-168,182],[-73,139,96],385,331,'The teal cable is separate from CAN. NC76 ends above the rear rail at the external host handoff.'],\\n module:[[").replace('m.visible=mode==', 'm.visible=mode=="loom"?(k=="mount"||k=="cover"):mode==').replace("m.position.copy(d)","if(n=='NC76'&&mode=='explode')m.visible=false; m.position.copy(d)").replace('Flex|Lead|Lead','Flex|Lacing|Lead')
p=Path('orbit');pkg""")
exec(s)
