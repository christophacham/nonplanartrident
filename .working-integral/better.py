from pathlib import Path
s=Path('refine.py').read_text()
if "'Z':" not in s:
 s=s.replace('def prof(k,t=0):',"""options.update({
'Z':(19.95,13.70,3.42,16.80,-6.54,-5.97,-5.10,56,0),
'O':(19.68,13.65,3.5,16.85,-6.40,-5.91,-5.02,52,0),
'Q':(19.85,13.80,3.38,16.80,-6.50,-5.99,-5.23,55,0)})
def prof(k,t=0):""")
Path('refine.py').write_text(s)
