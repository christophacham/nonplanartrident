import json,html
from pathlib import Path
def read(f):return json.load(open(f+'.json'))
def data(x):return json.dumps(x,separators=(',',':'))
groups=read('groups');t=read('ties')
s=Path('base.fs').read_text()
for i,(name,rows) in enumerate(groups.items()):
 s+='\nannotation { "Feature Type Name" : "R2 '+name+'" }\nexport const deckCircuit'+str(i)+' = defineFeature(function(context is Context, id is Id, definition is map)\n    precondition\n    {\n        cableOptions(definition);\n    }\n    {\n        const wires = [\n            '+',\n            '.join(map(data,rows))+'\n        ];\n        circuit(context, id, definition, wires);\n    }, {"centers" : false, "edits" : []});\n'
s+=Path('hardware.fs').read_text().replace('TIE_ARRAY',',\n            '.join(map(data,t))).replace('MOCK_ARRAY',',\n            '.join(data([k]+v) for k,v in read('mock').items())).replace('PLUG_ARRAY',',\n            '.join(map(data,read('plugs'))))
Path('63 Cable routes and clips.fs').write_text(s)
Path('source.txt').write_text(s)
print(len(s),'characters',s.count('\n'),'lines')
