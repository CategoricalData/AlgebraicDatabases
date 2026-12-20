# Proposed revision of "Algebraic Databases"

This folder holds a proposed revision of the LaTeX source of *Algebraic Databases* by Patrick Schultz,
David I. Spivak, Christina Vasilakopoulou and Ryan Wisnesky
([arXiv:1602.03501](https://arxiv.org/abs/1602.03501)). It corrects the errata listed in
[../ERRATA.md](../ERRATA.md). The base is arXiv version 3: every change is a change to the v3 source.

The text of the paper is the authors' work. It is not covered by this repository's licence.

## Files

| Path | What it is |
|---|---|
| `paper/` | the revised LaTeX source (main file `CatData.tex`, one subfile per section) |
| `out/main.diff` | the whole revision, as a unified diff against the arXiv v3 source (6 files) |
| `out/revised-main.pdf` | the revised paper, compiled |
| `out/latexdiff.pdf` | the revised paper with the changes marked (red = removed, blue = added) |
| `out/change-index.md` | index of the changes, by page of `latexdiff.pdf`, with the paper item for each |
| `tools/build.sh` | compiles a copy of a source folder to a PDF |
| `tools/diffpdf.sh` | builds a latexdiff PDF of two source folders |
| `tools/diffpost.py` | used by `diffpdf.sh`: fixes latexdiff markup that would not compile |

## Rebuilding

You need `pdflatex` (TeX Live 2025 was used; `build.sh` works around a clash between newer
`newpxmath` and `mathrsfs`), `patch`, Python 3 and, for the marked-up PDF, latexdiff (1.4.0 was
used). Run from this folder:

```
tools/build.sh paper revised-main.pdf                      # the revised paper

mkdir v3 && cp -r paper v3/ && (cd v3 && patch -R -p1 < ../out/main.diff)
                                                            # v3/paper is now the arXiv v3 source
LATEXDIFF=/path/to/latexdiff-so tools/diffpdf.sh v3/paper paper latexdiff.pdf
```

`LATEXDIFF` can be left unset if `latexdiff-so` or `latexdiff` is on your `PATH`. You can also get the
v3 source from arXiv directly and compare it with `v3/paper`.
