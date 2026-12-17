from info import *
urls['revo2']='https://www.3djake.de/e3d/revo-voron-1'
urls['revo3']='https://www.3djake.com/e3d/revo-voron-1'
urls['revo4']='https://www.3djake.uk/e3d/revo-voron-1'
urls['revo5']='https://www.3djake.com/e3d/revo-voron'
with c.ThreadPoolExecutor(4) as t:list(t.map(get,['revo2','revo3','revo4','revo5']))
