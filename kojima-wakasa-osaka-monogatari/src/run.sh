# bash run.sh 回
cd "$(dirname "$0")"; n=$1; N=$(grep -hc '^@@' ../part$n/t?.txt | paste -sd+ | bc 2>/dev/null || true)
[ -z "$N" ] && N=$(cat ../part$n/t?.txt | grep -c '^@@')
py -3.12 -X utf8 split.py $n && py -3.12 -X utf8 build.py $n && py -3.12 -X utf8 check_note.py ../kojima-wakasa-osaka-monogatari-note.md $N; py -3.12 -X utf8 selfcheck.py ../kojima-wakasa-osaka-monogatari-note.md
