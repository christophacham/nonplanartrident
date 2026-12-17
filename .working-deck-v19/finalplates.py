from pathlib import Path
s=Path('deckplates.py').read_text()
s=s.replace("projects={'A':","projects={'C':[(1,-90,170.9,110),(2,0,170,260)],'A':").replace("name={'A':","name={'C':'R2 - Replacement panels 02 and 03','A':").replace("folder=Path('plate'+side)","folder=Path('final'+side)")
exec(s)
