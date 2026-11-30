# Status

As of 30 November 2026. What stands, what is known to be wrong and what is being repaired, in two
texts: the published article (Commun. Math. Phys. 398 (2023) 219–289, the *version of record*) and
the revision in this repository (`free_fermion_cft_v5.tex`: version 5 of 22 September 2026 with the
corrections found in October 2026 applied). Nothing here has been refereed. The assessments of
November 2026 on this page were derived and cross-audited by AI agents under the author's supervision
and have not been verified by a human reader.

Until 30 November 2026 this page and the README said that the theorems of the published article
stand, that no theorem statement had been changed, that all eight findings of the July audit were
repaired and that Theorem C was unconditional. None of this holds.

## What stands

Each item was read to the end, and found correct, by at least one AI agent other than the session that
wrote it. Numbers are those of the revision.

- The scaling limit of the lattice vacua (Lemma 3.18, Corollary 3.19): complex fermions, both sectors,
  both renormalization groups, no regularity hypothesis.
- One-particle convergence: on the momentum-cutoff route with the sharp rate min{δ,2} (Lemma 4.15); on
  the wavelet route through the uniform majorant (Lemma 3.14, Corollary 3.15, Lemma 4.7, Remark 4.8),
  which repairs Findings 1 and 2 of the July audit. Lemma 4.12. Minor defects in constants only.
- Theorem A (Theorem 4.16) for the chirally compressed, boundary-truncated approximants of eq. (231),
  transported by the momentum-cutoff renormalization group: complex fermion (c = 1), Neveu–Schwarz
  sector, and Ramond sector on the cyclic subspace with the unshifted L₀; no regularity hypothesis. Its
  rate (238) needs one repaired proof step, with the same constant.
- Theorem B (Theorem 6.1) for unitary groups: real and imaginary parts, real smeared generators,
  truncated currents; both renormalization groups (the wavelet one from K = 3); complex fermions in the
  Neveu–Schwarz sector and, on the cyclic subspace, in the Ramond sector. The revision's only rate for it is Proposition 6.3, at k = 0.
- Proposition 6.3 as corrected in October 2026.
- The central charge is 1 (resp. ½) for every circumference L (Definition 4.3, Remark 4.4); this is the
  repair of the July audit's Finding 5.
- Corollary 4.18 and Corollary 4.20 at k = 0, once the step of Lemma 4.17 listed below is repaired.
- The regularity thresholds: σ_K exceeds 1, 3/2, 2, 5/2 and 3 from K = 3, 4, 5, 7 and 9 respectively and
  not for a smaller order, and σ₂ = 1, σ₃ = 3 − log₂ 3. The revision reads these off a measured table; a
  proof by exact arithmetic, covering the orders K ≤ 16, has been found and is being added.
- The Zini–Wang note in the Neveu–Schwarz sector. In this model its multiplicity criterion is met only
  in trivial cases.

## Wrong in the published article

Numbers and pages are those of the version of record. Its equation numbers from (159) on are lower
than those of arXiv v3 by 4 or 5, because arXiv v3 has a Section 4.2.2 that the journal version lacks.

- **Theorem C** (Theorem 6.3, p. 283) is ill-posed as stated. It fixes the scaling function and then
  asserts convergence for every number n of insertions. For the article's own examples (one-site
  insertions at both ends, constant ones between) the continuum side is +∞ once n is large (n = 3 at
  K = 4; some n for every K), and the lattice side grows without bound. What holds: n = 2, as a form,
  for K ≥ 4; the exponentiated form, conditional on a cited self-adjointness result whose hypothesis
  has not been checked for K = 4 to 6.
- **Theorem A** (Theorem 4.11, p. 268) is false as printed. It names the approximants of Definition 4.1
  (p. 252); for these, the error on the vacuum does not tend to zero, for one sign of k, when |k| ≥ 2
  (Neveu–Schwarz) or |k| ≥ 1 (Ramond). The proof uses modified operators, eq. (193) on p. 267, and the
  text never says that the approximants are modified (arXiv v3 does). For the modified chiral
  compressions it holds (above).
- The sentence on p. 260 that the remaining components of the approximants converge to zero is false in
  the positive-energy representations: at k = 0 the chirality-mixing block of the full approximant
  displaces the vacuum by a norm of order ε_N^(−3/2). It holds at the one-particle level and in the Fock representation.
- **Remark 4.14** (p. 269): along the wavelet renormalization group the pair blocks diverge, already at
  k = 0, so the remark's claim for the Möbius generators is false. The July audit's repair of it (its
  Finding 4) fails too.
- **Theorem 5.1** (p. 279) fails at the vacuum for the lattice current of eqs. (217)–(218): for one sign
  of k the error has norm (|k|L/π)^(1/2) at every N. It holds for a truncated current (in the revision:
  Lemma 5.1, Theorem 5.2).
- **Proposition 3.10(2)** (p. 248): C-compatibility fails in the Ramond sector at the boundary momentum,
  so the statements about Majorana fermions (c = ½) in the Ramond sector along the momentum cutoff are
  open.
- **Eq. (7)** (p. 230): the printed order of the creation operators gives the wrong sign when n ≡ 2 or 3
  (mod 4); nothing downstream depends on it.
- The July audit (`critical-reread.pdf`): the revision's repairs of its Findings 1, 2 and 5 hold, and
  the thresholds of its Finding 3 are right; the repairs it proposed for Findings 4 and 6 do not hold;
  its equation and page numbers are those of arXiv v3.

## Wrong in this version of the revision

- **Theorem 6.5** (Theorem C) is not "unconditional": the completion of its proof iterates a first-order
  bound and asserts a domain statement that fails for the theorem's own examples; the statement is
  ill-posed, as above.
- **Proposition 6.6** is false at K = 3 (proved for M = 2; numerically also for M = 0, 1); its proof uses
  Lemma 4.23, which needs 3/2-regularity. It holds from K = 4 in outline.
- **Lemma 4.17**: one step uses a form bound as a norm bound, and the displayed inequality fails for
  large |k|; the conclusion survives by another argument.
- **Lemma 4.19(i)**: the constant cannot be independent of p, so the rate of Corollary 4.20 for k ≠ 0 is
  not proved.
- The **rates of Theorems 4.9, 4.16 and 4.25** are extended from Slater vectors "by linearity and
  density", which is not valid. For Theorem 4.16 a repair with the same constant is known; for 4.9 and
  4.25 none has been checked.
- **Remark 4.24** and the last clause of **Theorem 4.25**: the re-centred smeared rate min{δ,2} fails at
  K = 7 and 8.
- **Lemma 4.23**: the proofs as written need a pointwise decay exponent above 2, which fails at K = 4; a
  repair keeps the hypotheses.
- **Remark 4.13**: the sharper constant it asserts is false, and its condition needs K ≥ 17.
- **Remark 6.4(4)** is wrong for the k = 0 budget, where re-centring changes nothing.
- **Theorem 5.2**: the rate (294) fails at the vacuum; the convergence (293) survives for K ≥ 2 (proof
  outlined).
- **Majorana fermions in the Ramond sector along the momentum cutoff**: five further sentences and a
  clause of Lemma 3.18 still assert what Proposition 3.17(2) no longer supports.
- The sentence opening Section 4.2.4 and Remark 4.22 repeat the published p. 260 sentence and Remark
  4.14, and are wrong for the same reasons. Theorems A and 4.16 do not say that they hold only for the
  approximants (231): for the unmodified approximants, the full approximant and any unfiltered wavelet
  transport they fail.
- **Remark 3.13**: both tables are biased in the third decimal, and three "ρ (measured)" values exceed a
  proved bound; no threshold moves.
- Corrected in October 2026 and applied in this version: Proposition 6.3 (as printed on 22 September it
  was false in the Ramond sector for positive chirality and M ≤ 1, and in the Neveu–Schwarz sector at
  L = 8π), Remarks 4.35 and
  6.4(3), Proposition 3.17(2), eq. (7). The budget widget on the interactive page still shows the old
  count; do not use it.
- About sixty further minor defects (constants, notation, misprints) are known and are not listed
  here.

## Earlier claims of this repository that were wrong

- "The theorems of the published article stand. No counterexample to any of them was found."
- "No theorem statement has been changed": 12 of the 27 statements that the authors' draft and this
  version share have changed, among them Theorems 4.9, 4.16, 4.25 and 5.2; Theorems A, B, C, 6.1 and 6.5
  are verbatim.
- "All eight findings are repaired", "Finding 4: gap, repairable", "Theorem C … now unconditional".
- "Four thresholds, needing orders 3, 4, 7 and 9": see *What stands*; some conditions are not stated
  where they are used (Remark 4.13, Proposition 6.6).
- "Not the K ≥ 6 printed": Theorem 4.25 has printed K ≥ 7 since 22 September 2026.
- "With re-centring … the wavelet group's locality comes for free."
- "It is not yet published": the interactive page is published from `docs/`.

## Being repaired

A version 5.2 of the revision is in preparation; none of it is in this version. Each repair is a new
claim and is audited independently before it enters, and a repair that does not survive its audit is
replaced by a weaker statement. The plan: restate Theorem C for smooth smearing functions on the
momentum-cutoff route and keep what holds for wavelet smearing (n = 2; the exponentiated form); state
Theorem A for the compressions (231), with proofs that the full approximant and the unfiltered wavelet
transport diverge; repair the energy-bound chain (Lemmas 4.17 and 4.19, Proposition 6.6), the rates in
Fock space, the smeared chain (Remarks 4.13 and 4.24, Lemma 4.23, Theorem 4.25), Theorem 5.2's rate and
Remark 6.4(4); prove the regularity thresholds; and restrict the Majorana Ramond statements to what is
proved.

## Open

- Theorem C for three or more insertions of wavelet-smeared fields at a fixed order K.
- Majorana fermions in the Ramond sector along the momentum cutoff.
- A proved rate for k ≠ 0 in the simulation budget.
- How the revision will be published (a correction to the journal, an arXiv version, a separate paper)
  is not decided.
