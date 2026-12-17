from assemble import *
init('last');ass=items()
old=json.load(open('run13.json'));now=json.load(open('last.json'))
changed=[k for k,v in old.items() if v!=now[k]]+['HX022','HX458','HX485','HX201','HX405','HX370','HX441','HX415']
print('changed',changed,flush=True)
# exact check of pairs involving edited sweeps as well as all web ties
exec('def verify(ass):\n def limits'+Path('assemble.py').read_text().split(' def limits')[1].split("if __name__")[0].replace('if s.distance(t)',"if name.split()[0] not in changed and n.split()[0] not in changed:continue\n   if s.distance(t)"))
verify(ass)
