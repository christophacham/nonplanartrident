set -e
python -u makeproject.py
mkdir -p slice
(cd slice;flatpak run com.bambulab.BambuStudio --debug 4 --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$PWD/../source.3mf" >run.log 2>&1 || { tail -18 run.log;exit 1; })
head -15 slice/plate_1.gcode;grep -E 'warning_message|return_code' slice/result.json|cut -c1-179
