# cmp.sh 章 始 終 : 原文を節ごとに1行で表示
sed 's/gaēθanąm astuuaitinąm/G/;s/āat̰ mraot̰ ahurō mazdå/AM/' $(printf "text_vd%02d.txt" $1) | tr '\n' ' ' | sed 's/\[/\n[/g' | awk -F'[][]' -v a=$2 -v b=$3 '$2>=a&&$2<=b' | sed 's/dātarə [⟨]*G[⟩]* aṣāum/DT/;s/⟨vahištəm astī.*aṣəm⟩/⟨AV⟩/'
