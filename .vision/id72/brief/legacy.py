import json,urllib.request as u
repo='https://api.github.com/repos/VoronDesign/Voron-Trident/'
rel=json.load(u.urlopen(repo+'releases',timeout=15))
for r in rel[:6]: print(r['tag_name'], [a['name']for a in r['assets']][:7])
tree=json.load(u.urlopen(repo+'git/trees/'+rel[1]['tag_name']+'?recursive=1',timeout=16));print([a['path'] for a in tree['tree'] if a['path'].lower().endswith(('.step','.zip','.stp','.f3d'))][:20])
