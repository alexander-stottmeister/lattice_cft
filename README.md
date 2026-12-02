# Conformal field theory from lattice fermions — a critical re-reading and a revised manuscript

This repository holds an adversarial re-examination of the published article

> T. J. Osborne and A. Stottmeister, *Conformal Field Theory from Lattice Fermions*,
> Communications in Mathematical Physics **398** (2023) 219–289,
> [doi:10.1007/s00220-022-04521-8](https://doi.org/10.1007/s00220-022-04521-8),
> [arXiv:2107.13834](https://arxiv.org/abs/2107.13834), published open access under CC BY 4.0,

together with a revised version of that article, and a separate note on one comparison the
article makes in its introduction.

**Three theorems of the published article hold only in a corrected form, and the revision states
and proves that form.** Theorem C of the published article is ill-posed for its own examples; version
5.2 of the revision proves it, with a rate, for smooth smearing functions along the momentum-cutoff
route and states what survives of the published form. Theorem A holds for the modified, chirally
compressed Koo–Saleur approximants that its proof uses, not for the approximants the article defines,
not for the full two-component approximants and not along the wavelet route; version 5.2 states it so
and proves that the others fail on the vacuum (the unmodified compressions move it by a bounded amount,
the full approximants and the wavelet transport diverge). Theorem 5.1 fails for the lattice current the
article defines and holds for a truncated one. Theorem B holds for unitary dynamics.
[`docs/reference/status.md`](docs/reference/status.md) lists every correction, of the published
article and of the revision, and what remains open.

### Read it here

| | |
|---|---|
| **The revision**, version 5.2 | [`docs/pdf/free_fermion_cft_v5.pdf`](docs/pdf/free_fermion_cft_v5.pdf) |
| **The audit** that prompted it, with a note and an addendum of November 2026, 11 pp | [`docs/pdf/critical-reread.pdf`](docs/pdf/critical-reread.pdf) |
| **The Zini–Wang note** | [`docs/pdf/zini-wang-comparison.pdf`](docs/pdf/zini-wang-comparison.pdf) |
| **Reference**: status, notation, definitions, every numbered statement | [`docs/reference/`](docs/reference/) |
| **Interactive companion**, a widget per result | [`docs/index.html`](docs/index.html), served from `docs/` |

The interactive page computes most of what it shows in your browser from the same Daubechies
filters the paper uses (a readout marked "recorded" comes from the numpy scripts), and its last
section checks that computation against the values produced with numpy. It is published with
GitHub Pages from `docs/`; to serve it locally, run `python3 -m http.server` from `docs/`.

## What this is: an AI-assisted, experimental open-science project

This repository is an **experiment in open science, and the work in it is AI-assisted.** The
re-reading, the revision and the note were produced by the author working with Anthropic's Claude
as an interactive assistant, over three days in July 2026, and the working record — the list of
findings, the itemised changelog, the improvement plan and the numerical scripts behind every
number quoted — is published alongside the result rather than discarded. Corrections found by an
AI-assisted review in October 2026 are part of version 5.2. The corrections of November 2026 were
derived and cross-audited by AI agents under the author's supervision and have not been verified by a
human reader; [`docs/reference/status.md`](docs/reference/status.md) lists them, and the index of
results records who has checked each statement.

**Human verification is ongoing.** Nothing in this repository has been refereed. Read every
statement here as a claim under active verification, not as a settled result, and check anything
you intend to rely on against the cited sources yourself. Direction, mathematical judgement and
final responsibility are the author's.

**Both authors have agreed to publication.** T. J. Osborne, co-author of the published article,
has agreed to this material being made public in this form. The revision names no reviser: it is
a revision of a paper by both of its authors, not a new work by a third party, and the changes it
makes are itemised in `CHANGES-v4-to-v5.md` and `CHANGES-v5-to-v5.2.md` rather than attributed on
its title page.

## Relation to the published article — please read before citing

`free_fermion_cft_v5.tex` is **not the version of record** and must not be cited in its place.
The chain of versions is:

| version | what it is | public |
|---|---|---|
| arXiv v3, 24 Nov 2022 | last arXiv version, 72 pp; it adds to the version of record a Section 4.2.2 and a paragraph on a modification of the Koo–Saleur approximants, so its equation numbers from (163) on are higher by 4 or 5 | yes, CC BY 4.0 |
| CMP **398** (2023) 219–289 | version of record, 71 pp | yes, CC BY 4.0 |
| `free_fermion_cft_v4.tex` | the authors' own later draft, 72 pp as compiled here | **no** — first published in this repository |
| `free_fermion_cft_v5.tex` | the revision made here, version 5.2 | this repository |

The middle step matters and is not documented anywhere else, so it is recorded here.
`free_fermion_cft_v4.tex` is a post-publication draft that was never released. It differs from
the arXiv v3 source in four places of content:

1. two typographical corrections in the second-quantisation formulas, `a†Aa → a†Ga` and
   `½Ψ*AΨ → ½Ψ*GΨ`;
2. the rescaled scaling function is **(anti)periodized**, `s^(ε_N) → s^(ε_N)_±` carrying a factor
   `(±1)^m`, with the scaling equation restated over all of `ℤ` and an added sentence explaining
   that in momentum space the (anti)periodization is the restriction of `ŝ` to `Γ_{N,±}`;
3. one rewritten sentence in the definition of the local one-particle spaces.

The version of record reads "2L-periodized" at point 2; the draft reads "2L-(anti)periodized".
One further difference against arXiv v3 is not the authors' but ours: the date `\today` was
replaced by the fixed date `21 June 2024`, that of the build this draft was taken from, so that the
file compiles reproducibly. Nothing else in it was touched.
The changelog `CHANGES-v4-to-v5.md` documents only the step from this draft to the revision, so
a reader comparing the revision against the published article will meet these four differences
in addition to everything the changelog lists. A `latexdiff` of the draft against the revision
does not show them either; the recipe for producing one is under **Building** below.

## What the results look like

Six figures, each regenerated from the filters by `tools/make_figures.py`. They are the six
claims it is hardest to believe from the prose alone.

**The step that is false.** Orthonormality forces the transform of the scaling function to vanish
to order K at every non-zero multiple of 2π. The published proof bounded a *quotient* of two of
its values by uniform continuity; put the denominator on a zero and no such bound exists.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/shat-zeros.dark.svg">
  <img alt="The transform of the scaling function, showing zeros of order K at every multiple of two pi, deeper for larger K" src="docs/figures/shat-zeros.light.svg">
</picture>

**What "sufficiently regular" costs.** The regularity hypotheses of the revision, σ_K > 1, 3/2, 2,
5/2 and 3, hold from Daubechies orders 3, 4, 5, 7 and 9 respectively and not for a smaller order;
Appendix B of the revision proves this for every order K, with scripts in exact arithmetic. The
advertised rate is at δ = 2, which needs K ≥ 9, not the K ≥ 2 of folklore; the squares mark the
smallest order that supplies each threshold drawn.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/regularity-ladder.dark.svg">
  <img alt="Sobolev and pointwise exponents against Daubechies order, with the threshold lines and the minimal order for each" src="docs/figures/regularity-ladder.light.svg">
</picture>

**The sharp rate.** On the momentum-cutoff route the difference of approximant and generator is an
explicit multiplier, so its operator norm is a supremum one can evaluate. The rate is min{δ,2},
and the cap at 2 is real.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/momentum-cutoff-rates.dark.svg">
  <img alt="Operator norm against scale on a logarithmic axis, five values of delta, slopes matching the minimum of delta and two" src="docs/figures/momentum-cutoff-rates.light.svg">
</picture>

**Re-centring.** Daubechies scaling functions are markedly asymmetric: the centre of mass sits at
79 to 89 per cent of the way along the support. Comparing against it rather than against the lattice
site removes a first-order error term. For the smeared generators it gains a full order from K = 11 on
and less for K ≤ 8; Remark 4.24 and Theorem 4.25 of the revision give the bounds, and K = 9, 10 are
open.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/scaling-function-support.dark.svg">
  <img alt="Three Daubechies scaling functions with their supports and centres of mass marked, mass concentrated to the right" src="docs/figures/scaling-function-support.light.svg">
</picture>

**What the simulation bound certifies.** For the chiral time evolution along the momentum cutoff,
Proposition 6.3 bounds the error of a lattice correlation function by a ground-state term and a
dynamics term. The ground-state term is of first order on the full two-component algebra and of second
order on a chiral subalgebra. The dynamics term is of second order, grows linearly in the time and with
the observation scale M, and is the larger term for chiral observables beyond a time of order 2^−M. The
qubit counts the bound yields are sufficient, not proven minimal, and the certified correlators can
also be computed classically.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/simulation-budget.dark.svg">
  <img alt="The three terms of the certified error bound of Proposition 6.3 against the number of refinement steps, at M = 3, T = 1, d_A = d_B = 1, in the Neveu–Schwarz sector: the ground-state term, of first order on the full algebra and of second order on a chiral subalgebra, and the dynamics term of second order, the larger one for these chiral observables" src="docs/figures/simulation-budget.light.svg">
</picture>

**What the connecting unitaries really require.** Not purity, but constancy of the GNS
multiplicity. It is constant at every finite step and collapses only in the limit, and only along
the momentum-cutoff route: to zero in the Neveu–Schwarz sector shown here, to one in the Ramond
sector.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/multiplicity.dark.svg">
  <img alt="Multiplicity against renormalization step, constant for both chiral routes at finite steps and collapsing to zero at infinity for the momentum cutoff" src="docs/figures/multiplicity.light.svg">
</picture>

## Contents

| file | what it is |
|---|---|
| `critical-reread.tex` | 11 pp. The audit of 29 July 2026, the eight findings with numerical evidence for each, as last revised on 22 September 2026; a note of 1 December 2026 says which of its statements did not hold, and an addendum lists the findings of November 2026 against the published article in the journal's numbering, with the arXiv v3 numbers beside them. |
| `free_fermion_cft_v5.tex` | The revision, version 5.2. Carries a note on its title page saying what it is. |
| `free_fermion_cft_v4.tex` | the unreleased draft the revision starts from. |
| `CHANGES-v4-to-v5.md` | every change from the draft to version 5, itemised, with a v4↔v5 numbering table. |
| `CHANGES-v5-to-v5.2.md` | the changes from version 5 of 22 September 2026 to version 5.2: the corrections of October and of November 2026. |
| `IMPROVEMENT-PLAN.md` | the fourteen improvements made after the July findings, in three tiers, all carried out; several of the statements they added were wrong as made and are corrected in version 5.2 (`CHANGES-v5-to-v5.2.md`). |
| `zini-wang-comparison.tex` | 11 pp, 31 July 2026, revised 1 December 2026. A note making §1.2's comparison with the low-energy scaling limit of Zini and Wang precise. |
| `numerics/` | the `numpy` scripts behind every number quoted in the documents; `os_check20.py` and `os_check21.py` certify the regularity thresholds in exact arithmetic. |
| `sync_docs.py` | regenerates the parts of the two Markdown files, and `mainrefs.tex`, that carry statement numbers. |
| `docs/` | the site root: the interactive page, the reference folder, the figures, the three PDFs, and the JSON they are built from. |
| `docs/reference/` | status, notation, definitions, and a generated index of every numbered statement, with its status and who has checked it. |
| `tools/` | the generators and the checks: filters, the SVG plotter, the figures, the reference index, the reproducible PDF build, and two scripts that verify the browser against the Python. |

### The eight findings

Statement numbers below are those of the **published** article; equation numbers are those of
arXiv v3 (in the version of record (204)–(210) are (199)–(205), and (213) is (208)).

| # | where | what | severity |
|---|---|---|---|
| 1 | Lemma 4.5 | the dominating function is obtained by bounding a quotient of `ŝ` by continuity; `ŝ` has zeros of order `K` at `2πℤ∖{0}`, so no such bound exists | gap, repairable |
| 2 | (204)–(210) | consequently `Error²(δ,L,k,N) = +∞` for every `k ≠ 0` in the Ramond sector, and the advertised rate is established only for `k = 0` | not established |
| 3 | "sufficiently regular" | three distinct thresholds, none stated: `σ_K > 1`, `σ_K > 3/2`, `σ_K > 1+δ`. The advertised `δ = 2` rate needs `K ≥ 9`, not `K ≥ 2` | hypothesis gap |
| 4 | Remark 4.14 | the Hardy projections do not preserve the wavelet core, so the claim does not follow from Lemma 4.5 | gap, repairable; **November 2026: the claim is false along the wavelet route, and the repair fails** |
| 5 | Definition 4.2 | the one-particle generator is off by `L/π` against (165)/(167); read literally, (170) gives `c = (L/π)²` | normalisation |
| 6 | Theorem 6.3 | the two decisive ingredients are asserted, not proved; one is an `N`-uniform energy bound, a theorem in its own right | rigor debt; **November 2026: the statement is ill-posed for its own examples** |
| 7 | Theorem 4.16 | the preamble's locality claim is not established: that algebra is transported by the momentum-cutoff maps | overstatement |
| 8 | (25), Lemma 3.7, (204)/(205), (213) | typographical and constant errors | cosmetic |

§§1–7 of `CHANGES-v4-to-v5.md` say how version 5 answered each finding, and `CHANGES-v5-to-v5.2.md`
how version 5.2 corrected what did not hold. The repairs of Findings 1, 2 and 5 hold, and the
thresholds of Finding 3 are right and now proved. The repairs of Findings 4 and 6 did not hold: the
claim of Remark 4.14 is false along the wavelet route, which version 5.2 proves, and Theorem 6.3 of the
published article, which version 5 repeated as its Theorem 6.5, is ill-posed for its own examples: version 5.2 proves
this and replaces the theorem by a statement that holds.

## Status and open points

- **The disposition of the revision is not settled.** Whether it becomes a corrigendum, an arXiv
  replacement or a separate follow-up paper has not been decided.
- **Nothing here has been refereed.**
- **2 December 2026:** the status page and the index of results were corrected; the manuscript is unchanged. The status
  page now lists the known defects of version 5.2.
- Open, and said in the text where it arises: Majorana fermions in the Ramond sector along the
  momentum cutoff; Theorem C for smearing functions only as regular as the scaling function, in its
  exponentiated form at K = 4 and in the Ramond sector, and for three or more insertions below the proved obstruction; the gain of
  re-centring at K = 9, 10; a proved rate for k ≠ 0 in the simulation budget. The status page has the
  list.
- The Zini–Wang note settles the comparison at fixed finite `N` for quasi-free states, in both
  sectors. Its §8
  lists five things it does not settle, among them the passage `N → ∞`, which needs quasi-equivalence
  rather than a multiplicity count.
- An earlier version of `critical-reread.tex` offered a one-line repair of the analytic-vector
  claim in Finding 6. That repair was itself wrong, for the reason now given in the text; the
  correct route is Nelson's commutator theorem, and it is what the revision uses.

## Building

Everything is regenerable, and the committed output is byte-reproducible from a clean checkout.
Python, `numpy` and a TeX installation are the only requirements; `node` is needed only for the
two checks that exercise the browser code.

**The documents.** Three are tracked as PDFs under `docs/pdf/`, a deliberate exception to the
policy that keeps build output out of git, so that the links above resolve and a clone is
self-contained. Rebuild them with

```sh
sh tools/build_pdfs.sh          # fixes SOURCE_DATE_EPOCH; output is byte-identical to what is committed
```

or compile any one by hand, twice, for cross-references:

```sh
mkdir -p build
pdflatex -output-directory=build free_fermion_cft_v5.tex
python3 sync_docs.py            # after any recompile of the revision
```

`sync_docs.py` reads `build/free_fermion_cft_v5.aux`, so the revision must be compiled first. It
regenerates `mainrefs.tex`, which the Zini–Wang note inputs, and the parts of the two Markdown
records that quote statement numbers. Every source carries a fixed date rather than `\today`,
which is the other half of reproducibility.

**The marked-up comparison** of the draft against the revision is generated, not tracked:

```sh
latexdiff free_fermion_cft_v4.tex free_fermion_cft_v5.tex > diff_v4_v5.tex
pdflatex -output-directory=build diff_v4_v5.tex            # twice
```

It carries one unresolved cross-reference, to an equation label the revision deletes. That is an
artifact of `latexdiff`, which strips labels out of deleted text while still typesetting the text
itself; both sources compile with no undefined references.

**The figures, data and reference index.** In this order, because each reads what the last wrote:

```sh
python3 tools/make_data.py       # docs/data/filters.json and recorded.json
python3 tools/make_figures.py    # the six figures, as twelve SVGs (two themes each)
python3 tools/build_reference.py # docs/reference/results.md, from the compiled .aux
```

`build_reference.py` marks which statements are new in the revision by comparing the two
auxiliary files, so compile `free_fermion_cft_v4.tex` as well if you want that column. The status of
each statement and who has checked it are kept by hand in the script and dated there.

**The site.** No build step and no third-party script. Serve it and open the page:

```sh
cd docs && python3 -m http.server
```

**The checks.** The numerical scripts need `numpy` and nothing else:

```sh
python3 numerics/os_check4.py      # Daubechies filters and Sobolev exponents, K = 2..12
python3 tools/dbfilters.py         # the filter self-test
node tools/check_js.mjs            # the browser kernels against the numpy values
node tools/check_widgets.mjs       # every widget across its entire control range
```

The filters are constructed from scratch by spectral factorisation; orthonormality holds to better
than `6·10⁻¹⁵` and the measured Sobolev exponents reproduce the literature values to three or four
digits. The regularity thresholds the revision uses do not rest on these floating-point values:
Appendix B of the revision proves them for every order K, with certificates in exact arithmetic
(`numerics/os_check20.py`, `numerics/os_check21.py`). The self-test also pins the two conventions
that are easy to get wrong, which are set out in
[`docs/reference/notation.md`](docs/reference/notation.md).

## Licence

- **Documents** (`*.tex`, `*.md`): [CC BY 4.0](LICENSE), the licence of the article they revise.
  The published article is © the authors, 2022, CC BY 4.0; this revision is a derivative work, and
  the modifications are indicated on the title page of the revision and itemised in
  `CHANGES-v4-to-v5.md` and `CHANGES-v5-to-v5.2.md`, as that licence requires.
- **Code** (`numerics/`, `sync_docs.py`): [MIT](LICENSE-CODE).

No third-party copyrighted material is contained in this repository or in its history.

## Citing

Cite the published article for the results it contains, and check its entry in
[`docs/reference/status.md`](docs/reference/status.md) first. If you refer to something that exists
only here — a finding, a rate, the multiplicity criterion — cite this repository by URL and commit,
and say that it has not been refereed. `CITATION.cff` carries the metadata.
