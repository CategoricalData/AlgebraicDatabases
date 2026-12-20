#!/usr/bin/env bash
# Build a latexdiff PDF of the paper source, one subfile at a time.
# usage: diffpdf.sh <old> <new> <outpdf>
#   <old>, <new>: two directories holding the paper source (CatData.tex and its subfiles),
#                 or two git revisions of this repository (their paper/ directory is used).
# latexdiff: set LATEXDIFF to the latexdiff-so (or latexdiff) script; by default the one on PATH.
# Version 1.4.0 was used for out/latexdiff.pdf.
set -euo pipefail
R=$(cd "$(dirname "$0")/.." && pwd)
LD=${LATEXDIFF:-$(command -v latexdiff-so || command -v latexdiff || true)}
[ -n "$LD" ] || { echo "latexdiff not found; set LATEXDIFF" >&2; exit 1; }
old=$1; new=$2; out=$(realpath -m "$3")
w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
mkdir -p "$w/old/paper" "$w/new/paper"
if [ -d "$old" ] && [ -d "$new" ]; then
  cp -r "$old"/. "$w/old/paper/"
  cp -r "$new"/. "$w/new/paper/"
  changed=$(cd "$w" && diff -rq old/paper new/paper | awk '/^Files /{print $4}' | sed 's#^new/##' | grep '\.tex$' || true)
else
  rm -r "$w/old/paper" "$w/new/paper"
  git -C "$R" archive "$old" paper | tar -x -C "$w/old"
  git -C "$R" archive "$new" paper | tar -x -C "$w/new"
  changed=$(git -C "$R" diff --name-only "$old" "$new" -- paper | grep '\.tex$' || true)
fi
cp -r "$w/new" "$w/newclean"
for f in $changed; do
  b=${f#paper/}
  perl "$LD" --type=UNDERLINE --math-markup=whole --append-mboxsafecmd=cref,Cref "$w/old/paper/$b" "$w/new/paper/$b" > "$w/new/paper/$b.diff"
  mv "$w/new/paper/$b.diff" "$w/new/paper/$b"
  echo "diffed $b" >&2
done
python3 -I "$R/tools/diffpost.py" "$w/old/paper" "$w/newclean/paper" "$w/new/paper"
# Subfile preambles are dropped by \subfile, so put the DIF macros in the main preamble.
perl "$LD" --type=UNDERLINE --show-preamble | grep -E '^\\' > "$w/difpre.tex"
# Let lines holding unbreakable markup boxes stretch instead of running off the page.
echo '\emergencystretch=4em' >> "$w/difpre.tex"
python3 -I -c 'import sys; p,f=sys.argv[1:3]; t=open(f).read(); open(f,"w").write(t.replace("\\begin{document}", open(p).read()+"\\begin{document}",1))' "$w/difpre.tex" "$w/new/paper/CatData.tex"
"$R/tools/build.sh" "$w/new/paper" "$out"
