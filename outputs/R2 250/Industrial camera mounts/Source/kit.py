"""Export the four Onshape station files from the mounted camera assemblies."""
from fixtures import *
def export_stations(folder):
 for k, label in zip('CEFG',('rear left','front left','front right','right cooler')):
  target=folder/('72'+k+' IMX415 - '+label+'.step')
  (folder/(k+' mounted.step')).replace(target)
  solids=cq.importers.importStep(str(target)).solids().vals()
  assert len(solids)==36 and all(g.isValid() for g in solids), target
  print(target.name, len(solids), 'valid bodies', flush=True)
