set -eu
cd ../flush
sed "s/obs=\[place('sweep'.*/obs=[place('..\\/build\\/main',plastic,.15),place('..\\/build\\/accent',red,.12)]/" showcase.py > actual.py
NS=${NS:-5} SZ=${SZ:-930} VIEWS="${VIEWS:-view joint face}" /tmp/np-skirt-flush-render/bin/python actual.py actual > actual.log 2>&1
