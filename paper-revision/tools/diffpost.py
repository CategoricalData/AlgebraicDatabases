#!/usr/bin/env python3
"""Hand fixes to latexdiff output so every change is readable in the diff PDF.
usage: diffpost.py <olddir> <newcleandir> <diffdir>   (each is a paper/ directory)
Each fix is an exact-text replacement; a fix whose text is not found is reported and skipped.
Colour only (no strike/underline) is used inside formulas, where ulem cannot work."""
import sys, re, pathlib
old, new, dif = map(pathlib.Path, sys.argv[1:4])
R = lambda s: r"{\color{red}" + s + "}"
B = lambda s: r"{\color{blue}" + s + "}"

def sub(fname, a, b):
    p = dif / fname; t = p.read_text()
    if a not in t:
        print(f"diffpost: NOT FOUND in {fname}: {a[:60]!r}", file=sys.stderr); return
    p.write_text(t.replace(a, b, 1)); print(f"diffpost: fixed {fname}: {a[:50]!r}", file=sys.stderr)

# Sec. 2.3: one formula per markup box, so lines can break between formulas.
f = "2-equipments.tex"
sub(f, r"\DIFdel{$g\cdot m\in M(c,d')$ and $m\cdot f\in M(c',d)$}",
       r"\DIFdel{$g\cdot m\in M(c,d')$} \DIFdel{and} \DIFdel{$m\cdot f\in M(c',d)$}")
sub(f, r"\DIFadd{$m\cdot g\in M(c,d')$ and $f\cdot m\in M(c',d)$}",
       r"\DIFadd{$m\cdot g\in M(c,d')$} \DIFadd{and} \DIFadd{$f\cdot m\in M(c',d)$}")
sub(f, "\\DIFdel{$(g\\cdot m)\\cdot f=g\\cdot(m\\cdot f)$, $g'\\cdot(g\\cdot m)=(g'\\circ g)\\cdot m$, and $(m\\cdot\nf)\\cdot f'=m\\cdot(f\\circ f')$ }",
       r"\DIFdel{$(g\cdot m)\cdot f=g\cdot(m\cdot f)$,} \DIFdel{$g'\cdot(g\cdot m)=(g'\circ g)\cdot m$,} \DIFdel{and} \DIFdel{$(m\cdot f)\cdot f'=m\cdot(f\circ f')$} ")
sub(f, "\\DIFadd{$f\\cdot(m\\cdot g)=(f\\cdot m)\\cdot g$, $(m\\cdot g)\\cdot g'=m\\cdot(g'\\circ g)$, and $f'\\cdot(f\\cdot\nm)=(f\\circ f')\\cdot m$ }",
       r"\DIFadd{$f\cdot(m\cdot g)=(f\cdot m)\cdot g$,} \DIFadd{$(m\cdot g)\cdot g'=m\cdot(g'\circ g)$,} \DIFadd{and} \DIFadd{$f'\cdot(f\cdot m)=(f\circ f')\cdot m$} ")

# Fig. 2: show the formula once, with the added conjunct in blue.
sub("4-presentations.tex",
    r"\DIFdelbeginFL \DIFdelFL{$\neg((x\times z\leq y\times z)\wedge(0\leq z))\vee(x\leq y)=\top$ }\DIFdelendFL \DIFaddbeginFL \DIFaddFL{$\neg((x\times z\leq y\times z)\wedge(0\leq z)\wedge\neg(z\leq0))\vee(x\leq y)=\top$ }\DIFaddendFL ",
    r"$\neg((x\times z\leq y\times z)\wedge(0\leq z)" + B(r"\wedge\neg(z\leq0)") + r")\vee(x\leq y)=\top$ ")

# Ex. 9.5: show the formula once, e1 in red followed by e2 in blue.
h = "$[\\Mor{emp\\_last}\\coloneq\\mathit{e2}.\\Mor{last},\n  \\Mor{dept\\_name}\\coloneq\\mathit{d1}.\\Mor{name},\n  \\Mor{diff}\\coloneq\\mathit{d1}.\\Mor{sec.sal}-"
sub("9-queries.tex",
    "\\DIFdelbegin \\DIFdel{" + h + "\\mathit{e1}.\\Mor{sal}]$}\\DIFdelend \\DIFaddbegin \\DIFadd{" + h + "\\mathit{e2}.\\Mor{sal}]$}\\DIFaddend ",
    h + R(r"\mathit{e1}") + B(r"\mathit{e2}") + r".\Mor{sal}]$")

# App. B.9: restore the space lost before the cross-reference in removed text.
sub("12-Errata.tex", r"\DIFdel{the formulain \mbox{", r"\DIFdel{the formula in \mbox{")

# Prop. 8.16: the old proof in one red block, then the new proof in one blue block.
def proof(path):
    t = path.read_text(); i = t.index(r"\label{Dataisclosed}")
    a = t.index(r"\begin{proof}", i) + len(r"\begin{proof}"); b = t.index(r"\end{proof}", a)
    return t[a:b]
f = "8-double_cat.tex"
if proof(old / f) != proof(new / f):
    p = dif / f; t = p.read_text()
    i = t.index(r"\label{Dataisclosed}"); a = t.index(r"\begin{proof}", i) + len(r"\begin{proof}"); b = t.index(r"\end{proof}", a)
    oldp = re.sub(r"\\label\{[^}]*\}", "", proof(old / f))
    block = ("\n{\\color{red}\\emph{[Proof in arXiv v3, removed:]}" + oldp + "\\par}\n"
             "{\\color{blue}\\emph{[New proof:]}" + proof(new / f) + "}")
    p.write_text(t[:a] + block + t[b:]); print("diffpost: fixed 8-double_cat.tex: 8.16 proof blocks", file=sys.stderr)
