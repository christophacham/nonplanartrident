mkdir -p tmp/pdfs
"$PY" guideY.py && pdftoppm -scale-to 588 -png "$OUT/5E Y-frame - cut and layout guide.pdf" tmp/pdfs/g && magick montage tmp/pdfs/g-*.png -tile 3x2 -geometry +2+2 -background '#dedede' guidecheck.png
