set -e
python fresh78.py >v78/genlog 2>&1 || { cat v78/genlog; exit 1; }
python issues78.py >v78/issues 2>&1 &
python check78.py >v78/chk 2>&1 &
python look78.py >v78/look 2>&1 &
wait
cat v78/issues;grep -E 'Cover 3|NC76|wire|^mesh|^low|volume [1-9]' v78/chk
