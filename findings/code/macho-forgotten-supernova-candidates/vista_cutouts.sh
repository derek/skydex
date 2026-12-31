#!/bin/bash
# get.sh name ra dec : deepest VMC Y,J,Ks cut-outs from the ESO archive
n=$1;ra=$2;de=$3
[ -s $n.csv ] || curl -s -m 90 "https://archive.eso.org/tap_obs/sync" --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" --data-urlencode "QUERY=SELECT dp_id,filter,t_exptime,abmaglim FROM ivoa.ObsCore WHERE dataproduct_type='image' AND CONTAINS(POINT('',$ra,$de),s_region)=1 AND obs_collection='VMC' ORDER BY abmaglim DESC" > $n.csv
for b in Y J Ks; do for id in $(grep ",$b," $n.csv | head -2 | cut -d, -f1); do
 [ -s ${n}_$b.fits ] && break
 curl -s -m 80 -o ${n}_$b.tmp "https://dataportal.eso.org/dataPortal/soda/sync?ID=$id&CIRCLE=$ra%20$de%200.007"; head -c 6 ${n}_$b.tmp | grep -q SIMPLE && mv ${n}_$b.tmp ${n}_$b.fits
done; done; ls -la ${n}_*.fits | awk '{print $5,$9}'
