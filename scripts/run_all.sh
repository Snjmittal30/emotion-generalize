#!/usr/bin/env bash
# One job = one fusion level on one condition. Finished configurations are skipped.
# usage: run_all.sh JOB...   where JOB is condition:fusion
set -e
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=1
D=data/crema/VideoDemographics.csv
for job in "$@"; do
  cond=${job%:*} fusion=${job#*:}
  case $cond in
    stats_*) F=features/crema.npz T=features/ravdess.npz ;;
    w2v_*)   F=features/crema_w2v.npz T=features/ravdess_w2v.npz ;;
  esac
  case $cond in
    *_speaker) extra="" methods="erm coral dann groupdro mixup wa" ;;
    *_random)  extra="--protocol random" methods="erm" ;;
    *_actor)   extra="--domains actor" methods="erm coral dann groupdro" ;;
    *_cross)   extra="--protocol cross --target $T" methods="erm coral dann groupdro mixup wa" ;;
  esac
  for m in $methods; do
    [ -f results/$cond/${fusion}_$m.json ] && continue
    python3 scripts/run.py --features $F --demographics $D $extra \
      --fusions $fusion --methods $m --out results/$cond
  done
done
echo FINISHED
