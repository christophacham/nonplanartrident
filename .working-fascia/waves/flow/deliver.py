from pathlib import Path
p=Path('publish.py').read_text().replace('Previous straight grooves.zip','Previous mirror waves.zip').replace("Path('../pack')","Path('../curves/pack')").replace('curved.zip','offset.zip').replace('namelist())==6','namelist())==7')
p=p[:p.index('txt=txt[:')] + '''txt=txt.replace("Each shoulder carries three longer versions of the same smooth wave, mirrored across the center.", "The left grooves follow a high, sweeping curve. The right trio rises from a lower point. The staggered ends and the rounded center logo print as part of the housing.").replace("23 h 21 min","23 h 23 min").replace("2.61 mm","3.74 mm")
txt=txt.replace('## Print twice', """## Fan attachment

![Three mounting positions and screw section](Fan%20mounting.png)

With the intake facing you and the outlet up, the screws go through the upper left, lower left and lower right holes. The two fan references and both duct bodies were checked together. The six nominal screw axes align. The fasteners are illustrated here and are absent from the Onshape cooling parts.

The original design calls for three M3 × 40 button heads per fan. Each screw passes through a 2 mm washer stack and a 32.2 mm fan boss into a flush M3 heat-set insert in the print. The project specifies 5.7 mm-long inserts in Ø4.10 mm pilot holes, 6.1 mm deep including the entry chamfer. The nominal projection of 5.8 mm leaves 0.3 mm before the bottom of the hole. The printed back skin at each hole is only 0.5 mm thick. Check the screw projection with your physical fan and washers before tightening.

The 5 mm OD × 4 mm Voron inserts used on the deck are a different size. Confirm the insert supplier's recommended bore and test the fit before using them here. This styling revision keeps the existing fan pockets intact.

## Print twice""")
''' +p[p.index("(pack/'Read me.md')"):]
p=p[:p.index('note=orig.replace')]+'''note=orig.replace("for the center logo with three curved grooves on each shoulder.", "for the asymmetric waves and the [fan mounting diagram](Nonplanar%20ducts/Fan%20mounting.png).")
if note!=orig:readme.write_text(note)
'''
exec(p)
