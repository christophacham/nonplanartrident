"$PY" report.py && pdftoppm -scale-to 680 -png "$REV/Carrier and fork review.pdf" tmp/pdfs/r && magick montage tmp/pdfs/r-*.png -tile 2x2 -geometry +2+2 -background '#dedede' proof.png
