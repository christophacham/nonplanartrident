set -e
python sheet.py
pdftoppm -scale-to 1740 -singlefile -png "$ROOT/outputs/DownDraft18/DD18 - Hotend comparison.pdf" tmp/pdfs/proof
