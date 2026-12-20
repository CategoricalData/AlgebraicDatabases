# Errata found in "Algebraic Databases"

These are places where the paper (Schultz, Spivak, Vasilakopoulou, Wisnesky, arXiv:1602.03501v3)
says something that is false or inconsistent as printed. We found them by trying to prove the printed
statements in Lean. Item numbers are the paper's.

For each real error the Lean library holds three things, not a silent correction:

1. the statement **as printed**, stated faithfully (a definition of type `Prop`, since it is false);
2. a **proof that it fails**, with a counterexample;
3. a **repaired statement**, proved, with the smallest change that makes it true.

How the names work is explained at the end of [ENCODING.md](ENCODING.md). Names below are the short
forms of the Lean declarations; use the search of your editor, or `scripts/verify/rows.tsv`, to find
them.

There are three kinds:

- **Mathematical error:** the printed claim is false.
- **Typo:** a symbol or word that contradicts the paper's own formulas. We formalise the consistent
  reading.
- **Wording / judgement call:** the printed sentence is false in the generality we read it, but a
  narrower reading, which the authors very likely meant, is true. Only 8.36 is of this kind.

These findings were sent to the authors in December 2026, and their review of them is reflected
below (the second repair of 4.17 came from that review). A proposed revision of the paper text, as a
diff against arXiv v3, is in [paper-revision/](paper-revision/). It proposes a correction for each
item in sections B, C and D (4.24 needs none of its own: it follows from the Fig. 2 fix). The three items in section A are left as the paper has them: the paper's own Errata
appendix (Appendix B) already covers them, and the revision does not fold them into the main text.

---

## A. Already acknowledged in the paper's Appendix B

These three the authors list themselves. We confirm them in Lean, and supply the repair they
sketch (B.3 describes two ways to repair; we prove the first).

### 4.21 (b): the functor from presentations to theories is not faithful (B.1, B.2)

**Printed.** Remark 4.21 says that the functor `Cxt` from algebraic presentations to algebraic
theories is fully faithful, hence an equivalence.
**Counterexample.** Take the presentation `P` with one sort `p` and one unary symbol `f`, and
`Q` with one sort `q`, one unary symbol `g` and the equation `g(x) = x`. The two maps sending `f` to
`g(x)` and to `x` are different morphisms `P → Q`, but give the same map of theories.
**Repair.** Identify morphisms that are provably equal (a quotient by a congruence). The quotient
is equivalent to the category of theories. Because our `ATheory` has morphisms that preserve finite
products only up to isomorphism, the equivalence is proved with strict morphisms, matching what the
paper means (morphisms on a free monoid of sorts sending base sorts to base sorts).
**Lean.** literal: `R4_21b_paper_claim`; refutation: `R4_21b_paper_claim_false`; repair:
`RB_3_strict_equivalence`, `RB_3_strict_equiv_nonempty`. The appendix example itself is `EB3.errataB3`.

### 4.34: presentations of algebras are not equivalent to the category of algebras (B.1, B.3)

**Printed.** Remark 4.34 says the category of algebra presentations (Def 4.32, with the morphisms of
that definition) is equivalent to `𝒯`-Alg via `κ[Γ]/E'`.
**Counterexample.** One unary function symbol, no equations, with one-variable contexts: the
substitutions `[x := y]` and `[x := f(y)]` are different morphisms of presentations but induce the
same map of algebras once `f(y) = y` is imposed.
**Repair.** The comparison functor is full and essentially surjective. Morphisms up to provable
equality form a quotient category, and that is equivalent to `𝒯`-Alg. A canonical presentation of
any algebra is also proved.
**Lean.** literal: `R4_34_literal`; refutation: `R4_34_literal_false`, `R4_34_not_faithful`; repair:
`R4_34_quot_equivalence` (with `R4_34_toAlg_full`, `R4_34_toAlg_essSurj`, `R4_34_canonical_iso`).
The appendix example itself: `EB3.errataB3` (statement B.3).

### 8.16: the formula for the right closure of bimodules (B.9)

**Printed.** Section 8.16 says the horizontal bicategory is right closed, with `N ▷ P := Γ_N ∘ P`.
Appendix B.9 already says the formula is incorrect.
**Counterexample.** Take a typeside with one type `★` and no operations, a schema with one entity
`e` and one attribute `e → ★`, `N` the bimodule that is constant at the representable `y(★)`, and
`P` the unit bimodule. A bimodule must agree with the representables `y_S` on types. But at the
type `★` and the entity `e`, `Γ_N ∘ P` has an element (the identity of `y(★)`), while `y_S(★)` is
empty at `e`. So `Γ_N ∘ P` is not a bimodule, not even up to isomorphism.
**Repair.** Take `Γ_N ∘ P` on entities and `P` on types (the formula of A.4). With it,
postcomposition with `N` has a right adjoint, as claimed.
**Lean.** refutation: `P8_16_erratum` (formula: `P8_16_formula`); repair: `P8_16`,
`rightClosure`, `rightClosure_adjoint`. B.9's non-equivalence remark: `P8_16_nonequiv`.

---

## B. New: mathematical errors we found

### Fig. 2 (the typeside): inconsistent as printed

**Printed.** The fifth axiom of the preordered-ring part reads
`x, y, z : Int ⊢ not((x*z ≤ y*z) and (0 ≤ z)) or (x ≤ y) = T`.
**Counterexample.** Put `z = 0`. Then the premise `x*0 ≤ y*0 and 0 ≤ 0` is true for all `x, y`, so
`x ≤ y = T` for all `x, y`. In particular `1 ≤ 0 = T`, and by the other axioms `1 ≤ 0 = F`, so
`T = F`.
**Repair.** Add the side condition `not(z ≤ 0)` (that is, `0 < z`). The corrected theory is satisfied
by the standard model.
**Lean.** literal: `cancelAx`, `TypeEqs`; refutation: `TypeEqs_inconsistent`; repair: `cancelAxStrict`,
`TypeEqs_strict_paper`, `stdInterp_sat_strict_paper`.
All later examples that use this typeside (5.8(c), 6.3, 7.9, 9.x) use the repair.

### 4.24: the ground terms of `Bool` collapse

**Printed.** Example 4.24 says the ground terms of the typeside are exactly `Bool = {T, F}`, the
strings, and the integers.
**Counterexample.** This is a consequence of the Fig. 2 error: with the printed equations, `T = F`,
so the homs into `Bool` form a one-element set.
**Repair.** Use the repaired Fig. 2. Then the ground terms are in bijection with `Bool`, with
`List (Fin 52)`, and with `Int`. (Strings and integers also work literally.)
**Lean.** literal: `E4_24_bool_literal` (and `_str_literal`, `_int_literal`); repair: `E4_24_bool_paper`,
`E4_24_str_paper`, `E4_24_int_paper`.

### 4.17: the rules 3a, 3b do not generate the relation of Definition 4.16

**Printed.** Remark 4.17 says the substitution rule (3) in Definition 4.16 is equivalent to the pair
of rules 3a (weaken by one variable `x : s`) and 3b (substitute one variable by a term `u` in a
separate context `Γ`). Two repairs are needed, one for each rule.

**Part 1: rule 3b (found in this project).**
**Counterexample.** The printed rules 1, 2, 3a, 3b never contract or duplicate variables, so they
cannot derive what rule 3 derives along a map that identifies two variables: with two binary symbols
`g, h` and the equation `x, y ⊢ g(x, y) = h(x, y)`, rule 3 gives `x ⊢ g(x, x) = h(x, x)`, and the
printed rules do not. Hence the two relations differ.
**Repair.** State 3b with the term `u` over the remaining context `(Θ, Ψ)`, with the conclusion in
`(Θ, Ψ)`. For finite contexts (lists of sorts, the setting of the main development, see
ENCODING.md), a relation is closed under rule 3 if and only if it is closed under 3a and the
repaired 3b.
**Lean.** literal: `PrintedIff`, `LiteralClosed`, `LiteralEquiv`; refutation:
`literal_subst_closed_iff_false`; repair: `subst_closed_iff`, `literal_of_repaired`.

**Part 2: rule 3a (pointed out in the authors' review, December 2026).**
**Problem.** Definition 4.6 allows infinite contexts, and Part 1 covers finite ones only. One-variable
weakening, even together with the repaired 3b, only derives equations in finite contexts (apart
from the trivial `t = t`), while rule 3 also derives them in infinite contexts.
**Counterexample.** One sort, two constants `c, d`, the equation `⊢ c = d`, and a context with
infinitely many variables. Rule 3 derives `c = d` there; rules 1, 2, one-variable 3a and the
repaired 3b do not, even with renaming along bijections added. (This pair, the one-variable 3a with
the repaired 3b, is the pair of Part 1's repair. The pair exactly as printed in arXiv v3 already
fails for the reason in Part 1.)
**Repair (proposed in the authors' review).** New 3a: if `(Θ, Ψ) ⊢ t = t'` then
`(Θ, Δ, Ψ) ⊢ t = t'` for any context `Δ`. With the new 3a and the repaired 3b, the remark holds for
all contexts, finite or infinite.
**What exactly is proved.** For arbitrary contexts the Lean result is about generated relations:
the least equivalence relation closed under rules 1, 2, 3 is equal to the least one closed under
1, 2, new 3a and repaired 3b. It does not claim that an arbitrary relation is closed under one set
of rules if and only if it is closed under the other (that is the form of Part 1, for finite
contexts). The new 3a is stated as renaming along any sort-preserving map that is injective at each
sort; inserting `Δ` in the middle is a special case (`genAB_weaken_mid`). The repaired 3b is
stated for one extra variable at the end; the `(Θ, x : s, Ψ)` form is `genAB_subst_mid`.
**Lean** (file `R4_17_general.lean`). refutation of the one-variable 3a: `genOld_ne_gen3` (with
`genOld_le_gen3`: the weaker rules derive nothing beyond rule 3); repair: `gen3_iff_genAB`.
`gen3_iff_iProvable` and `gen3_toI_iff_provable` show that the relation of rules 1, 2, 3 is the
provability relation used elsewhere in the library (`IProvable`, and on finite contexts `Provable`).

### 4.19: a presentation misses the unit law

**Printed.** The presentation of monoid actions (page with Example 4.19) lists the associativity
law of the action, but not the unit law `α(η, p) = p`.
**Counterexample.** Let the monoid be trivial, the sort `Bool`, and `α` constantly `false`. It
satisfies every printed equation, but `α(η, true) = false ≠ true`, so it is not a monoid action.
**Repair.** Add the unit equation.
**Lean.** literal: `E4_19_paper_claim`; refutation: `E4_19_counterexample`, `E4_19_paper_claim_false`;
repair: `monActEqsFixed`, `E4_19_repaired`.

### 6.15: the canonical presentation of an instance

**Printed.** Remark 6.15 presents any instance `I` by one-variable equations `x.f = I(f)(x)`.
The remark says the presented instance is isomorphic to `I`, via the map that sends each generator
`x` to `x`.
**Counterexample.** If the typeside has an operation with more than one argument, this can fail. Take
`plus : Int × Int → Int` on the integers: the one-variable equations never identify
`plus(a, b)`, for generators `a, b`, with a generator, so the canonical map is not an isomorphism.
What the Lean refutes is exactly this: there need not be an isomorphism that fixes the generators.
**Repair.** Also add, for every arrow `f` of `Type` with any number of arguments (including none,
that is, constants), the equations `f(x⃗) = I(f)(x⃗)`, as in Remark 4.34. Then there is an
isomorphism to `I` that fixes the generators.
**Lean.** literal: `R6_15_canonicalPres` (unamended), refutation: `R6_15_literal_false`;
repair: `R6_15_canonicalPres_paper`, `R6_15_canonical_iso_paper`.

### 6.18: "exactly two transforms"

**Printed.** Example 6.18 says there are exactly two transformations `I' ⇒ I`, namely
`[e' := e]` and `[e' := e.wrk.sec]`.
**Counterexample.** The substitution `[e' := e]` is not a valid transformation, and there is exactly
one transformation `I' ⇒ I`. In the opposite direction, `I ⇒ I'`, there are exactly two, which is
probably what was meant.
**Repair.** Say "exactly one" in the printed direction, or reverse the direction.
**Lean.** refutation: `E6_18_paper_claim_false`; repairs: `E6_18_paper_transforms`,
`E6_18_paper_range`, `E6_18_paper_reverse`.

### 6.4 and 6.5: the instance `J̄`

**Printed.** Example 6.4 defines `J̄` as `J` with the employee `e7` removed.
**Counterexample.** In `J`, the manager of `e6` is `e7`. After removing `e7`, `mgr(e6)` is undefined,
so `J̄` is not an instance.
**Repair.** Choose a new manager for `e6`. The only choices that satisfy the equations of Example 5.8
are `e4` and `e6`. Example 6.5 (`J̄` is ground, `J` is not) is proved for each valid choice.
**Lean.** `Jbar_literal_illdefined`, `validRepair_iff`, and the statements in the 6.4 and 6.5 rows.

### 8.35 (right-hand case): the span form

**Printed.** Corollary 8.35 says that the right adjoints between instance categories over a typeside
are exactly the functors of the form `Π_G ∘ Δ_F`, given by a span of schema maps, and that this
inclusion is an equivalence.
**Counterexample.** Take the typeside with one type and no operations other than those of finite
products (a skeleton of `FinSet^op`), a schema `S` with no entities and a schema `R` with one entity
`r`. Every functor of span form gives a subsingleton at `r`, but a functor of the form `Δ ∘ Π`
along a cospan gives two rows. The paper's own proof (via 8.34) produces a cospan, not a span.
**Repair.** The right adjoints are the functors `Δ_G ∘ Π_F` (first `Π_F`, then `Δ_G`) over a cospan
`S → X ← R`, and this inclusion is proved to be an equivalence. The left-hand case (8.35(L)) is true
as printed.
**Lean.** literal: `C8_35_right_paper`, refutation: `C8_35_right_paper_false_fp` (also
`C8_35_right_paper_false_nofp`, over a typeside without finite products); repair: `C8_35_right`.

### 9.5(b) and 9.9: worked tables

Three slips in the worked examples. They are corrected in the formalised tables.

- 9.5(b): the sentence after the worked table computes `d1.sec.sal − e1.sal` where `e2.sal` is
  meant. The table itself is right, and it is what the Lean proves.
- 9.9: the direction of `N(f)` is reversed (it goes from `I` to `I'` in the formalisation).
- 9.9: `dept_name := e.wrk.name` contradicts the paper's own table, which shows the department name
  `d.name`.

**Lean.** `E9_5_paper_table`, `E9_9_paper_table`, `E9_9_paper_uber`.

---

## C. Wording / judgement call

### 8.36: parametric right adjoints

**Printed.** Remark 8.36 says (the paper says "one can show") that every parametric right adjoint
from `R`-instances to `S`-instances is isomorphic to `Σ_dopf ∘ Δ ∘ Π`. Its first sentence, that
right adjoints are of the form `Δ ∘ Π`, has the same issue and is covered by Corollary 8.35
(`C8_35_right`) once restricted as below.
**Counterexample.** Over a typeside with two non-isomorphic algebras (the Lean uses the two-element
chain), take `R` and `S` with no entities. A constant functor is a parametric right adjoint, but
`Σ`, `Δ` and `Π` all keep the type algebra, so a constant functor is not of that form.
**Repair.** Require the functor to commute, up to isomorphism, with the forgetful functors to the
type algebras: `H ⋙ restrictAlg S ≅ restrictAlg R`, as in Corollary 8.35. With that the statement
is proved: `H ≅ Π_F ⋙ Δ_G ⋙ Σ_D` for some schemas `X`, `A` and schema maps `F : R → X`,
`G : A → X`, `D : A → S` with `D` a discrete opfibration. "Parametric right adjoint" is taken to
mean that every slice functor `R-Inst/I → S-Inst/H(I)` is a right adjoint. The proposed revision
restricts both sentences of the remark to functors over the type algebras in this way.
**Why this is a wording judgement.** The paper works throughout over a fixed typeside, so a functor
that ignores the type algebras is outside "our setting". The authors most likely meant the typed
reading. We cannot decide that for them, so we mark the row as a judgement call, not an error.
**Lean.** literal: `R8_36_paper`; refutation: `R8_36_refutation`, `R8_36_paper_refuted` (general
form: `R8_36_counterexample_of_alg`); repair: `R8_36_paper_typed`.

---

## D. Typos

| Item | Printed | Intended |
|---|---|---|
| 2.5 | "right action of 𝒟 on M, left action on N" | the opposite, as in the coequaliser maps and the paper's own convention in Section 2.3 |
| 2.9 | "left adjoint" | right adjoint (the displayed bijection gives a right adjoint) |
| 2.11 | the text types the proarrows as `M : A ⇸ B`, `N : C ⇸ D` for frames `f : A → B`, `g : C → D` | the figure and formula (8) need `M : A ⇸ C` and `N : B ⇸ D`; we use these |
| 7.7 | the printed claim that this instance has a larger Type-algebra than `I` | `J` (the instance of Example 6.3) |
| 8.25(b) | `Γ_N(I) ≅ J ▷ N` | `N ▷ I` (`J` is not bound; `▷` needs a shared codomain) |

**Lean.** 2.5: `S2_5`; 2.9: `RightClosed`, `LeftClosed`; 8.25(b): `S8_25`, `gamma_iso_rightClosure`;
7.7: the Example 7.7 rows.

---

## E. Looked wrong, is true

- In Section 4.46, the claim that the collage of a presented profunctor is a full subcategory looked
  suspicious, because the presentation might equate sorts across the two sides. It is true: the
  presentation has no constants of the second side's sorts, so equations only relate terms of the
  first side. Proved by induction on derivations (`ProfPresentation.prof`, row 4.46).

## F. Not errata: encoding differences

Two statements fail only because our Lean setting is more general than the paper's. They are not
paper errors. They are listed in [ENCODING.md](ENCODING.md):
4.14 (the adjunction fails for non-strict morphisms; the paper's theories are strict, and the strict
statement is proved) and 4.43 (the adjunction restricts only for the canonical adjoint).

The Lean names above were checked against the source, except those in the 6.4 and 6.5 entry
and the abbreviated ones in section D, which name the group of declarations of that item.
