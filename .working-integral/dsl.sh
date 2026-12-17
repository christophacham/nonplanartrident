#!/bin/bash
for r in 'Side2 shellE side2' 'Side3 shellE side3' 'Arch crown cap' 'Arch2 crown cap2' 'Arch3 crown cap3' 'Arch4 crown cap4'; do set -- $r;bash slice.sh $r >try$1.log 2>&1;done
