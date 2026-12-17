from check import *
pool=pi()
pool.update({'front':tr.load(Path.home()/'Downloads'/'R2 51C front with Pi ties.stl'),'frame':tr.load('frame.stl'),'case54':tr.load('../outputs/R2 250/54 RS25 enclosure.stl'),'RS25':bay()['2775 Power supply']})
for scene in sys.argv[1:]:
 print(scene)
 wires,ties=collect(scene)
 for k,v in wires.items():
  print(k)
  filtered(v,{**{n:m for n,m in wires.items() if n<k}},3)
