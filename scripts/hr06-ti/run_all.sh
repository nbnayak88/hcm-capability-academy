#!/bin/sh
# Re-runnable pipeline for the OmniGrid Talent Intelligence case (run from the repo root).
set -e
SK=$(ls -d /root/.claude/skills/synced/*/sla-bootcamp/scripts | head -1)
C=HR06-ALM6-Architecting-Continuous-Learning-Mobility/10-HR06-UT-utilities/05-Ultimate/bootcamp/omnigrid-talent-intelligence
python3 scripts/hr06-ti/build_ti_case.py
git ls-tree -r --name-only HEAD > /tmp/tree.txt; find $C -type f >> /tmp/tree.txt
python3 $SK/case_standard.py . --site https://nbnayak88.github.io/hcm-capability-academy/ --tree /tmp/tree.txt $C/index.html
python3 scripts/hr06-ti/order_elim5.py $C/index.html
