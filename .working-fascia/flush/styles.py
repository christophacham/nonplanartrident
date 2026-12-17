from pathlib import Path
s=Path('look.py').read_text().replace("for n in [9,14]:place('base'+str(n),plastic,.4)","")
s=s.replace(" for obj in obs:"," for obj in obs:")
s=s.replace("obs=[place('keys',plastic,.27),place(k+'body',plastic,.29),place(k+'red',red,.13),place(k+'back',grill,.16)]","obs=[place('grille',plastic,.0),place('liner',grill,.0),place(k+'body',plastic,.29),place(k+'red',red,.13),place(k+'back',grill,.16)]")
s=s.replace(" if k=='ref':"," obs.extend([place(('base' if k in ['ref','old'] else 'foot')+str(n),plastic,.26) for n in [9,14]])\n if k=='ref':")
s=s.replace("for k in sys.argv",'''def zoom(name):
 render(name+'zoom',(-.42,-1,.15),(-1.53,-.15,.50),1.36,(sz,int(sz*.87)))
def sweep(name):
 render(name+'sweep',(-.9,-1,.32),(-.33,.15,.6),4.85,(sz,int(sz*.46)))
for k in sys.argv''')
Path('studio.py').write_text(s)
