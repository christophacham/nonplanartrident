set -eu
bash build.sh >build.log 2>&1
python trial.py >coupon.log 2>&1
python -u installed.py > verify.log 2>&1 &
PIDA=$!
python -u check.py > checks.log 2>&1 &
PIDB=$!
bash slice.sh > slicestatus.log 2>&1 && python testslice.py && mkdir -p validation/test && flatpak run --filesystem="$PWD" com.bambulab.BambuStudio --orient 0 --arrange 0 --slice 1 --outputdir "$PWD/validation/test" "$PWD/Test/Twin 12032 - fit and bridge checks.3mf" > testslice.log 2>&1
wait $PIDA && wait $PIDB
echo done
