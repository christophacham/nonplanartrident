from common import *
g=cq.importers.importStep(str(next((root/'StealthChanger DownDraft').glob('V4*.step')))).val().Solids()[55]
print(box(g))
g.exportStl('Nebula.stl',tolerance=.015,relative=False)
