set -eu
cd ../flush
sed "s/obs=\[place('sweep'.*/obs=[place('..\\/build\\/finemain',plastic,0),place('..\\/build\\/accent',red,.12)]/" showcase.py > hi.py
sed -i '/^ data=ob.data;data.materials.append(m)/a\ if "finemain" in name:\n  b.ops.object.shade_smooth_by_angle(angle=.52)' hi.py
NS=${NS:-10} SZ=${SZ:-1520} VIEWS="${VIEWS:-view joint face}" /tmp/np-skirt-flush-render/bin/python hi.py built > hires.log 2>&1
