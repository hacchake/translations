# 下読みの区切りごとの記録。使い方: bash src/susumu.sh 済んだコマ "メモ" [地]
set -e
export PYTHONUTF8=1
cd ~/Desktop/translations/unyo-hijiki
py -3.12 -X utf8 src/shinchoku.py "$1" "$2" "${3:-天}" </dev/null
cd .. && git add unyo-hijiki 2>/dev/null
git commit -qm "雲陽秘事記: ${3:-天}の巻$1コマまでの下読みを保存（作業中）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" </dev/null
git log --oneline -1
cd "C:/Users/sisho/AppData/Local/Temp/claude/s/085122042923/scratchpad/ledger-clone"
git pull -q --rebase </dev/null
py -3.12 -X utf8 ../tools/ledger.py ledger/works.csv unyo-hijiki "note+=${3:-天}$1コマまで仮読み済み、次は$(($1+1))コマから" </dev/null >/dev/null
bash ../tools/push_ledger.sh "台帳: unyo-hijiki ${3:-天}$1コマまで (Claude Code Claude Opus 5.6)" </dev/null | tail -1
