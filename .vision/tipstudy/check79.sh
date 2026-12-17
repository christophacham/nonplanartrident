set -e
python assemble79.py >v79/build2 2>&1
python check79.py >v79/ck2 2>&1 &
bash run79.sh Sample >v79/sample2 2>&1 &
bash run79.sh Faceplate >v79/plate2 2>&1 &
python access79.py >v79/sweep2 2>&1 &
python tune79.py >v79/clear2 2>&1 &
wait
cat v79/sweep2 v79/clear2
