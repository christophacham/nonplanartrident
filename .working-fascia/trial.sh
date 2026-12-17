set -e
python plate.py "$@"
cd "$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 --export-3mf tested.3mf "$PWD/front.3mf" > slice.log 2>&1 || { tail -30 slice.log; exit 1; }
tail -12 slice.log
