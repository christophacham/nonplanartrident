#!/usr/bin/env python3
"""Print a local camera configuration with optional H.264 channels for browsers."""
import argparse
import commission

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('map',nargs='?',default='ports.txt')
p.add_argument('--h264',choices=['none','software','vaapi'],default='none')
args=p.parse_args()
try: rows=commission.read_map(args.map)
except (ValueError,OSError) as exc: p.error(str(exc))
if set(rows) != set('CEF'): p.error('Use the three frame stations C, E and F')
commission.gen(rows)
if args.h264!='none':
    extra='#hardware=vaapi' if args.h264=='vaapi' else ''
    for n in (key.lower() for key in rows):
        print(f'  cam_{n}_web: "ffmpeg:cam_{n}#video=h264{extra}"')
