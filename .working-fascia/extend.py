f='trunk.py'
s=open(f).read().replace(" # Set back",''' # Side screen conceals the turn from the last open hex. Leave the inner tie accessible.
 body=body.fuse(side(-139.4,-137.3,[(7,-576.0),(7,-545),(14,-545),(34,-561),(34,-575.5),(32,-576.6),(12,-576.6)]),side(-138,-102,[(11,-545),(14,-545),(23,-554),(23,-557.4),(13,-547.4),(11,-547.4)])).clean()
 # Set back''')
open(f,'w').write(s)
