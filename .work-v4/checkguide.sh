mkdir -p tmp/pdfs
"$PY" guide4.py && pdftoppm -scale-to 682 -png "$OUT/4E V4 - hardware and fit guide.pdf" tmp/pdfs/guide && magick montage tmp/pdfs/guide-?.png -tile 3x1 -geometry +1+1 proof-guide.png
