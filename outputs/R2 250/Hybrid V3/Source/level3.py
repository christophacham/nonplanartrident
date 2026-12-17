from export3 import *
# The previous Onshape export is normalized -65 in cache.py. Restore the exact level pose.
def level():
    ref=[]
    for i in retained:
        group='V37 retained '+str(i+1)
        color=dark if i in (157,158,164,33) else '67838d' if i in (29,76) else 'b5c1c8'
        ref.append((group,saved(i),color,'common'))
    for k in range(3):
        for n,g,c,m in positioned(k,np.eye(3),np.zeros(3),np.zeros(3)):
            ref.append(('V3 '+labels[k]+' '+n,g,c,m))
    ref=[(n,g.translate((0,0,65)),c,m)for n,g,c,m in ref]
    assert len(ref)==264
    exportstep('V3 level +65 - local assembly',ref)
if __name__=='__main__':level()
