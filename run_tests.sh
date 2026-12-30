#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O2 -o compute compute.c
gcc -O2 -o verify2 verify2.c
nice -n 10 ./compute 1000000 20000000 data/f_1e6.regen.txt
cmp data/f_1e6.txt data/f_1e6.regen.txt && echo "regen identical"
nice -n 10 ./verify2 data/f_1e6.txt 1000000 20000000
python3 verify.py data/f_1e6.txt
sha256sum -c SHA256SUMS
echo "ALL TESTS PASS"
