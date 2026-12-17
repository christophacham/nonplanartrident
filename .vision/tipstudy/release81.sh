set -e
python emit81.py >v81/buildlog 2>&1
bash run81.sh Sample >v81/samplelog 2>&1 &
bash run81.sh Faceplate >v81/platelog 2>&1 &
python check81.py >v81/qa 2>&1 &
wait
