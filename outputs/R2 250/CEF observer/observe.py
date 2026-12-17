#!/usr/bin/env python3
"""Capture short event bundles from local go2rtc. No printer commands or cloud calls."""
import argparse, concurrent.futures, datetime, hashlib, http.client, json
import os, sys, time
from pathlib import Path

VIEWS = {'c': 'rear left', 'e': 'front left', 'f': 'front right'}
QUERY = ('/printer/objects/query?print_stats=state,info,print_duration'
         '&motion_report=live_position,live_velocity,live_extruder_velocity'
         '&extruder=temperature,target&heater_bed=temperature,target'
         '&virtual_sdcard=progress')

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='milliseconds')

def read_local(port, path, is_printer, timeout):
    client = http.client.HTTPConnection('127.0.0.1', port, timeout=timeout)
    try:
        key = os.environ.get('MOONRAKER_API_KEY') if is_printer else None
        client.request('GET', path, headers={'X-Api-Key': key} if key else {})
        response = client.getresponse()
        if response.status != 200:
            raise ValueError('HTTP ' + str(response.status))
        cap = 2**20 if is_printer else 12 * 2**20
        data = response.read(cap + 1)
        if len(data) > cap:
            raise ValueError('Response too large')
        return data
    finally:
        client.close()

def observe(name, args, folder, index):
    start = time.monotonic()
    result = {'requested_utc': now()}
    try:
        if name == 'printer':
            data = read_local(args.moonraker_port, QUERY, True, args.timeout)
            value = json.loads(data)['result']
            if not isinstance(value.get('status'), dict):
                raise ValueError('Missing printer status')
            result['telemetry'] = value
        else:
            result['view'] = VIEWS[name]
            data = read_local(args.go2rtc_port, '/api/frame.jpeg?src=cam_' + name, False, args.timeout)
            if not data.startswith(b'\xff\xd8') or not data.endswith(b'\xff\xd9'):
                raise ValueError('Missing or incomplete JPEG')
            image = folder / f'{index:03d}-{name.upper()}.jpg'
            image.write_bytes(data)
            result.update(file=image.name, sha256=hashlib.sha256(data).hexdigest())
    except (OSError, ValueError, KeyError, TypeError, AttributeError, http.client.HTTPException) as exc:
        result['error'] = str(exc) if isinstance(exc, (OSError,ValueError)) else type(exc).__name__
    result.update(received_utc=now(), elapsed_ms=round(1000*(time.monotonic()-start)))
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--go2rtc-port', type=int, default=1984)
    parser.add_argument('--moonraker-port', type=int, help='Optional local or forwarded port, usually 7125')
    parser.add_argument('--output', type=Path, default=Path('events'))
    parser.add_argument('--count', type=int, default=3, help='Samples per event (1 to 30)')
    parser.add_argument('--interval', type=float, default=2, help='Target time between sample starts, seconds')
    parser.add_argument('--timeout', type=float, default=5)
    args = parser.parse_args()
    if not (1 <= args.count <= 30 and 0.2 <= args.interval <= 600 and 0.1 <= args.timeout <= 30):
        parser.error('Invalid count, interval or timeout')
    for port in (args.go2rtc_port, args.moonraker_port):
        if port is not None and not 1 <= port <= 65535:
            parser.error('Invalid port')
    if args.go2rtc_port == args.moonraker_port:
        parser.error('Use distinct local ports')
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    folder = args.output / stamp
    folder.mkdir(mode=0o700, parents=True)
    report = {'schema':1, 'timestamp_source':'host HTTP request and receipt, not exposure times',
              'synchronized':False, 'moonraker_requested':bool(args.moonraker_port), 'samples':[]}
    names = list(VIEWS) + (['printer'] if args.moonraker_port else [])
    errors = 0
    previous = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(names)) as executor:
        for index in range(args.count):
            start = time.monotonic()
            jobs = {n:executor.submit(observe,n,args,folder,index) for n in names}
            sample = {n:jobs[n].result() for n in names}
            for n,item in sample.items():
                if 'error' in item:
                    print(f"{index} {n}: {item['error']}",file=sys.stderr)
                    errors += 1
                if 'sha256' in item:
                    item['identical_to_previous_success'] = previous.get(n) == item['sha256']
                    previous[n] = item['sha256']
            report['samples'].append(sample)
            if index+1 < args.count:
                time.sleep(max(0, args.interval - (time.monotonic()-start)))
    report['complete'] = errors == 0
    tmp = folder / 'manifest.tmp'
    tmp.write_text(json.dumps(report, indent=2)+'\n')
    tmp.replace(folder / 'manifest.json')
    print(folder / 'manifest.json')
    return int(errors > 0)

if __name__=='__main__':
    sys.exit(main())
