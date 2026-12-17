set -e
python -u bb6.py b06black >b06black.log 2>&1
bash testslice.sh b06p b06black >b06p.log 2>&1
head -12 b06p.log; grep -E 'warning_message|return_code' b06p/result.json
