from pathlib import Path
p=Path('refine.py')
s=p.read_text().replace('def prof(k,t=0):',"""options.update({
'W':(19.96,13.89,3.15,16.50,-6.24,-5.62,-4.99,49,0),
'X':(19.96,13.64,3.25,16.00,-6.36,-5.70,-4.98,55,0),
'Y':(19.92,13.86,3.37,16.3,-6.51,-6.03,-5.4,51,0)})
def prof(k,t=0):""")
if "'W':" not in p.read_text():p.write_text(s)
