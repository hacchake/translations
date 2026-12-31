# ocr.sh pre first last
S=/tmp/claude-0/s/791622158720/scratchpad; cd $S; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
rm -f $1_1??_*; for th in 158 165 172; do for a in $(seq $2 5 $3); do b=$((a+4)); [ $b -gt $3 ] && b=$3; echo "$th $a $b"; done; done | xargs -P4 -L1 sh -c 'TH=$1 OUT='$1'_$1_$2.pkl python3 ocr/comp2.py $(seq $2 $3) >/dev/null 2>&1; python3 ocr/read.py '$1'_$1_$2.pkl > '$1'_$1_$2.pkl.txt' _
for th in 158 165 172; do cat $(ls $1_${th}_*.pkl.txt | sort -t_ -k3 -V) > $1_$th.txt; done; python3 vote.py $1
