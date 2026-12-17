set -e
python plates.py
mkdir -p validation
flatpak run --filesystem="$PWD" com.bambulab.BambuStudio --orient 0 --arrange 0 --slice 1 --outputdir "$PWD/validation" --export-3mf 'trial.3mf' "$PWD/Twin 12032 - H2S.3mf" >slice.log 2>&1
tail -15 slice.log
