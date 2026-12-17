set -e
python fresh78.py >v78/genlog 2>&1
python check78.py >v78/chk 2>&1 &
python issues78.py >v78/issues 2>&1 &
python access78.py >v78/acc 2>&1 &
python render78.py >v78/rlog 2>&1 &
python webtest78.py >v78/ui 2>&1 &
wait
python release78.py >v78/rellog3 2>&1
bash run78.sh Faceplate >v78/faceslice3 2>&1 &
bash run78.sh Sample >v78/testslice3 2>&1 &
python fab78.py >v78/dxflog
python pack78.py >v78/pklog 2>&1
wait
