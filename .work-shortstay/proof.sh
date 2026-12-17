mkdir -p tmp/pdfs
"$PY" guide.py && pdftoppm -scale-to 588 -png "$XOUT/5E Y-frame - cut and layout guide.pdf" tmp/pdfs/g && magick montage tmp/pdfs/g-*.png -tile 3x3 -geometry +2+2 -background '#dedede' guidecheck.png
