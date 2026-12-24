s=$1; p=$(basename $s)
sed -i "s#^\[ \] \(\S*$p\)\.md\$#[x] \1.md → 新版 \1-otona.md#" tools-rewrite/progress.txt
git add tools-rewrite $s-otona.md 2>/dev/null; git commit -qm "$2: 大人向けの新版を作成(旧版は残す)

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" -- $(dirname $s) tools-rewrite 2>/dev/null; git log --oneline -1; grep -c "^\[ \]" tools-rewrite/progress.txt
