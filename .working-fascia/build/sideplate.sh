set -e
python -u writeplate.py "$1" "$2"
bash ../runBambu.sh "fplate$1"
head -9 "fplate$1/plate_1.gcode"
grep -E 'warning_message|return_code' "fplate$1/result.json"
