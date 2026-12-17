from pathlib import Path
p=Path('../Dual/Build notes.md').read_text()
p=p.replace('V30','V31').replace('35b9d5a7355ade25050fc1be','e3fcb2b550a788ff537de075').replace('830d6cd287e59cd85c702506','d92d8f0d6d461e6ec3d0d715').replace('V29 with SIBOOR','V30 before rebalancing').replace('49bd78f03b1c32ef5bcf6a16','35b9d5a7355ade25050fc1be')
p=p.replace('103 g and 3 h 51 min','109 g and 4 h 06 min').replace('296.6 ×','300 ×').replace('357.3 g and 12 h 45 min per side, approximately 715 g and 25 h 31 min','385.5 g and 14 h 21 min per side, approximately 771 g and 28 h 43 min').replace('print height 37 mm','print heights 20.8 and 37.2 mm').replace('290.7 mm','294.1 mm').replace('9.4 mm','6.0 mm')
p=p.replace('## Print and inspect','''## What changed

The V31 top is 300 mm above the rail. This puts the slot center 0.2 mm below the estimated nozzle tip in the model. The inner bend starts farther back inside the duct, leaving 14.5 mm of straight passage before the air exits. Wider entrances feed the longer paths. The fan, foot and exterior depth are unchanged.

![Direct comparison](Flow/V30%20vs%20V31.png)

In the 60 Pa internal simulation the weakest slot improved from 0.785 to 0.825 L/s. Total flow fell by 6.7%. The main gains were leveling the exit and distributing air more evenly. Check the actual jet height at the print plane using one complete housing before making the second. The test pieces check fit and bridging only. The front of the plate still has no directly opposing outlet for 38.8 mm.

## Print and inspect''')
p=p.replace('Twin 12032 - H2S.3mf','V31 Twin 12032 - H2S.3mf')
p=p.replace('The arm','The arm')
Path('Build notes.md').write_text(p)
