#!/bin/zsh
# v11 baseline (Dec 9, 2026): entrants' productivity shift z0 free, census age moments targeted (10 free, 12 targets).
# v9_best.json holds the settled Y_z0_age solution from young_v11.py. Reruns everything that depends on the baseline.
# The v10 outputs are kept as *_noage.json. A failed step is logged and the chain goes on.
cd "$(dirname "$0")"
PY=/opt/anaconda3/bin/python3
step() { echo "== $1 $(date)"; shift; "$@" || echo "!! FAILED: $* $(date)"; }
step check    $PY calibrate_v9.py check
step results  $PY results_v9.py
step access   $PY access_price.py 0.0802 0.1 0.15 0.1612
step decomp   $PY welfare_decomp.py
step tests    $PY tests_v9.py
step report   $PY tests_report.py
step jacobian $PY ident_v10.py jacobian
step grid     $PY ident_v10.py grid
step steps    $PY ident_steps.py
step settle   $PY baseline_settle.py
step survival $PY survival_v11.py
step trial    $PY fit_trial.py 4 share_age_0_4,users_size
step recal30  $PY recal_v10.py
step recalres env RESUME=1 $PY recal_v10.py
echo "== ALL FINISHED $(date)"
