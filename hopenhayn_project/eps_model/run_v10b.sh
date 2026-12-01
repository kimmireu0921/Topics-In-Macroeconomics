#!/bin/zsh
# v10 baseline (Dec 1): alpha 0.67, gamma 4.221, rho_s held at 0.8975, plant-age share untargeted.
# Re-fit from the v9 solution, then everything that depends on it.
cd "$(dirname "$0")"
PY=/opt/anaconda3/bin/python3
set -e
echo "== calib $(date)";   $PY calibrate_v9.py calib 40 120
echo "== check $(date)";   $PY calibrate_v9.py check
echo "== results $(date)"; $PY results_v9.py
echo "== ident $(date)";   $PY ident_v10.py jacobian
echo "== grid $(date)";    $PY ident_v10.py grid
echo "== recal $(date)";   $PY recal_v10.py
echo "== tests $(date)";   $PY tests_v9.py
echo "== ALL FINISHED $(date)"
