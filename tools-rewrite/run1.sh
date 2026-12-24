py -3.12 -X utf8 tools-rewrite/thin.py $1
s=$2
py -3.12 -X utf8 tools-rewrite/ra.py apply $s.md $1 | grep -v '年 \[\]' | cut -c1-900
C=$(find $(dirname $s) -name selfcheck.py | head -1); py -3.12 -X utf8 $C $s-otona.md | tail -n +2 | cut -c1-1500; py -3.12 -X utf8 tools-rewrite/len.py $s-otona.md
