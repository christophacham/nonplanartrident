set -e
python -u flushprint.py "$1" "$2"
cd "flushplate$1"
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --export-3mf studio.3mf "$PWD/front.3mf" >export.log 2>&1
ls -lh studio.3mf
