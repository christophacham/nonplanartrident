from pathlib import Path
p=Path('slicing.py')
s=p.read_text().replace("if plate=='Fit':jobs", """if plate=='Graphite':jobs=[(0,135,165),(2,199,104)]
elif plate=='Red':jobs=[(1,158,158)]
elif plate=='Fit':jobs""").replace("('Turn','Fine')","('Turn','Fine','Graphite','Red')").replace("('Dock','Detail','Turn','Fine','Solid')","('Dock','Detail','Turn','Fine','Solid','Graphite','Red')").replace("('Fit','Fine','Detail')","('Fit','Fine','Detail','Graphite','Red')").replace(" edit(d)\n"," edit(d)\n if plate=='Red':d['filament_colour'][0]='#CB202B'\n")
p.write_text(s)
