#!/bin/bash
set -e
cd "$(dirname "$0")"
python parts.py
python board.py
python support.py
python route.py
cp parts42.txt parts42old.txt
python mellow.py
python export.py head
python writeback.py
python kit.py
