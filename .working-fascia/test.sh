set -e
python -u model.py > results
python -u checks2.py all.brep > newfits &
python -u tight.py > tightlog &
python render.py
wait
