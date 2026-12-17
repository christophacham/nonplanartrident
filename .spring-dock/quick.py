from proto import *
orient(post(True),'01 Fixed guide - M3 pilot',Y,-90)
post().exportStep(str(here/'guide.step'))
print('guide valid',post().isValid(),len(post().Solids()))
