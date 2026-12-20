#!/usr/bin/env bash
# Compile a copy of a paper source directory without touching it.
# usage: build.sh <srcdir> <outpdf> [mainfile]
# The arXiv source loads mathrsfs (via tac.cls) and newpxmath; newpxmath >= 1.55
# (TeX Live 2025) refuses to redefine \mathscr. The hook below undefines \mathscr
# just before newpxmath loads, which is what older newpxmath did silently.
# The source itself is not modified.
set -euo pipefail
src=$(realpath "$1"); out=$(realpath -m "$2"); main=${3:-CatData}
b=$(mktemp -d); trap 'rm -rf "$b"' EXIT
cp -r "$src"/. "$b"/
cd "$b"
for i in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error \
    "\AddToHook{package/newpxmath/before}{\let\mathscr\relax}\input{$main}" > build.log 2>&1 \
    || { grep -n -A8 '^!' build.log | head -40 >&2; exit 1; }
done
grep -E "^LaTeX Warning: (Reference|Citation).*undefined|There were undefined" "$main.log" | sort -u >&2 || true
cp "$main.pdf" "$out"
