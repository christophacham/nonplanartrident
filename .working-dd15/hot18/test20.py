from catalog20 import *
q=cq.importers.importStep(str(dest/(title+'.step'))).val()
print('Re-opened',len(q.Solids()),len(q.Shells()),len(q.Compounds()),flush=True)
b=box(q);print('Bounds',b,flush=True)
assert abs(b[0]+238.29)<.02 and abs(b[1]-238.29)<.02 and abs(b[4]+182.18)<.05 and abs(b[5]-339.82)<.03
