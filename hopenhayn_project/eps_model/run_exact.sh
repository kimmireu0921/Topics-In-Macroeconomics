#!/bin/zsh
# Rerun everything that depends on the permit price after exact clearing (Dec 3). Fits do not change.
cd "$(dirname "$0")"
PY=/opt/anaconda3/bin/python3
while kill -0 $1 2>/dev/null; do sleep 20; done
echo "== ident $(date)";  $PY ident_v10.py jacobian
echo "== grid $(date)";   $PY ident_v10.py grid
echo "== tests $(date)";  $PY tests_v9.py
while kill -0 $2 2>/dev/null; do sleep 20; done
echo "== refits $(date)"; $PY recal_eval.py 4
echo "== EXACT DONE $(date)"
