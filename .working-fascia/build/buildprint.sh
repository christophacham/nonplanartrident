set -e
python prepare_print.py testbed -35
bash ../runBambu.sh testbed > bambu.log 2>&1 || tail -8 bambu.log
cat testbed/result.json|head -c 480
