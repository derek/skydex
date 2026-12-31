#!/bin/bash
# one tile: field tile
cd $CS_WORKDIR/.cache/macho; o=out/F$1.$2; [ -f $o.ok ] && exit 0
for k in 1 2 3; do
 set -o pipefail
 r=$(curl -sfL -m 900 https://macho.nci.org.au/macho_photometry/F_$1/F_$1.$2.gz | python3 igz.py | ./scan2 $1 $2 $o) && { echo $r > $o.ok; exit 0; }
 sleep 5
done
echo $1 $2 >> failed.txt
