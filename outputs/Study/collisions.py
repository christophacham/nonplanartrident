from pathlib import Path
import clearance as cl
out=Path('sweep').absolute();out.mkdir(exist_ok=True)
cl.HERE=out
cl.test()
