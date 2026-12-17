from pathlib import Path
src=Path('check.py').read_text().replace('delta*[0,1,0],0,0','delta*[0,1,0],0,delta')
src=src.replace("if __name__=='__main__':","""if __name__=='__main__':""")
Path('review.py').write_text(src)
