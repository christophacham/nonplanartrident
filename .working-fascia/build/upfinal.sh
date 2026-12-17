set -e
python -u finalliveprint.py
sed "s/Uplate/Zplate/g" layup.py >zplates.py
sed 's/layup.py/zplates.py/g;s/Uplate/Zplate/g' createplate.sh >createZ.sh
for k in Left Right Rear;do bash createZ.sh "$k" >"zlog$k" 2>&1 & done
wait
head -10 zlog*
