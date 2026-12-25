#!/bin/bash
# IRSA drops long transfers, so the 1.6 GB Planck 2013 dust model is fetched as 193 ranges of 8 MiB.
set -u
cd "$(dirname "$0")/../data/planck13" && mkdir -p parts
export F=HFI_CompMap_ThermalDustModel_2048_R1.20.fits
export U=https://irsa.ipac.caltech.edu/data/Planck/release_1/all-sky-maps/maps/$F
export SIZE=1610625600 CHUNK=8388608
get() {
  a=$(( $1 * CHUNK )); e=$(( a + CHUNK - 1 )); [ $e -ge $SIZE ] && e=$(( SIZE - 1 ))
  for t in 1 2 3 4 5 6; do
    [ "$(wc -c < parts/$1 2>/dev/null | tr -d ' ')" = $(( e - a + 1 )) ] && return 0
    curl -sf --max-time 120 -r $a-$e -o parts/$1 "$U" || sleep $t
  done
  [ "$(wc -c < parts/$1 | tr -d ' ')" = $(( e - a + 1 )) ] || { echo "part $1 failed"; return 1; }
}
export -f get
seq "$1" "$2" | xargs -P 8 -I{} /bin/bash -c 'get {}'
echo "parts present: $(ls parts | wc -l)"
