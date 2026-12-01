# Changes from version 5 to version 5.2 of the revision

`free_fermion_cft_v5.tex` keeps its file name; its title-page note says which version it is. Version 5 is
the text of 22 September 2026, whose changes from the authors' draft are itemised in
`CHANGES-v4-to-v5.md`. Version 5.2 adds the corrections of October 2026 (Part I) and of November 2026
(Part II). Part III lists what changed outside the manuscript.

**Numbering.** No printed number of version 5 changes in version 5.2: every theorem, lemma,
proposition, corollary, definition, remark and equation keeps its number, so a citation of version 5
finds the same item in version 5.2. New material that needs a number is in the appendices, whose
equations are numbered (A.1), (B.1), and so on.

**Provenance.** The corrections of October 2026 were found by an AI-assisted review. The corrections of
November 2026 were derived and cross-audited by AI agents under the author's supervision and have not
been verified by a human reader. `docs/reference/status.md` says what each statement now claims, and
`docs/reference/results.md` records who has checked it.

## Part I. Corrections of October 2026

Line numbers are those of version 5.

- **§1.2, the paragraph on the Zini–Wang comparison and its footnote** (l. 537): the multiplicity
  collapses in the limit to 0 in the Neveu–Schwarz sector and to 1 in the Ramond sector; the footnote
  gave the Ramond count and said that the closed forms of the companion note were for the
  Neveu–Schwarz sector (in version 5.2 the note treats both sectors and the footnote says so).
- **Eq. (7)** (l. 623): the creation operators are written in reverse order, so that the determinant
  carries the right sign for every n.
- **§2.3** (l. 843): the fermions are two-component, "s = 2".
- **Eq. (67)** (l. 978): a misprint in the test function corrected.
- **§2.7** (l. 1095): the lattice vacuum is said to be a qubit product state in the Neveu–Schwarz sector,
  and in the Ramond sector for λ_N > 0.
- **Proposition 3.17(2)** (l. 1521): compatibility with charge conjugation holds in the Neveu–Schwarz
  sector; in the Ramond sector it fails on the plane wave of the boundary momentum −π/ε_N, whose
  conjugate momentum lies outside Γ_{N,+}.
- **Lemma 3.18, proof, Step 3** (l. 1653): the sign (−1)^(n(n−1)/2) of the determinants made explicit.
- **Eq. (154)** (l. 1785): the anti-chiral unitary is exp(i L̄^(N)(X)).
- **Eqs. (157), (179)** (l. 1806, 1950): notation of the lattice spacing made uniform.
- **Eqs. (161), (162)** (l. 1831, 1835): the off-diagonal entries of the one-particle operators carry the
  factor i/2, with the sign fixed.
- **Remark 4.34** (l. 3022): the summary of the qubit count rewritten to match Remark 6.4(3).
- **Remark 4.35** (l. 3031–3039): |t| in place of t; the error of the time evolution summed over both
  Hardy blocks, that is over all momenta of Γ_{M,±}; an explicit bound for general initial vectors.
- **Eq. (274)** (l. 3088, 3090): the phases of the lower-left entries corrected.
- **§5** (l. 3263, 3275): the basis {t^μ} of u(D) has D² elements; the Hilbert–Schmidt norm is related to
  the trace form, since the Killing form of u(D) vanishes on its centre.
- **§6.1** (l. 3297, 3444): the Majorana analogues of Theorems 6.1 and 6.5 along the momentum cutoff were
  restricted to the Neveu–Schwarz sector (in version 5.2 Theorem 6.5 is stated for complex fermions only;
  Part II).
- **Proposition 6.3** (l. 3391–3422): restated and reproved. Monomials in the full two-component algebra
  or in a chiral subalgebra; ground-state constant d²/4 with d = d_A + d_B; dynamics constant
  (L/6π) d_B Θ_M |t| ε_N², with Θ_M summed over all momenta of Γ_{M,±} with the weight 1/(2L_M); η_M(N)
  defined on the chiral subalgebra through the diagonal entry; the Ramond equality case and the
  Majorana fields in the Neveu–Schwarz sector stated. As printed in version 5 the proposition was false
  in the Ramond sector for positive chirality and M ≤ 1, and in the Neveu–Schwarz sector at L = 8π.
- **Remark 6.4** (l. 3423–3441): the accuracy is called ϱ; item (1) explicit; item (3) gives
  K_M(T) and #qubits ≤ 2^(M+3) (K_M(T)/ϱ)^(1/2); the conditions on K belong to the wavelet route of item
  (4); a new item (6) says which lattice dynamics Proposition 6.3 covers.

## Part II. Corrections of November 2026

Each correction replaces a statement or a proof whose defect is described in `docs/reference/status.md`.
A repair that did not survive its independent audit was replaced by the weaker statement that is proved,
and the text says in place what remains open.

### Appendices (new)

- **Appendix A, Relative bounds for second quantisation.** Lemma A.1: the Fock-space norm of dΓ(H) bounded
  by that of dΓ(A), the number-preserving and the pair parts separately, in the Fock and in the
  positive-energy representations. Lemmas A.2 to A.5: the one-particle rate on the wavelet route without a
  Sobolev hypothesis, sums of weighted shifts, the explicit dependence on the mode k, and lower bounds for the
  smeared error.
- **Appendix B, Regularity of the Daubechies scaling functions.** The polynomial P_K, bounds on the transform
  of the scaling function, the pointwise exponent in closed form for every K (Theorem B.5), transfer-operator
  certificates, and Theorem B.8: every regularity threshold the text uses, for every order K, with
  σ₂ = 1 and σ₃ = 3 − log₂ 3 exactly. The scripts `numerics/os_check20.py` and `numerics/os_check21.py`
  decide every inequality in exact arithmetic (Remark B.9).
- **Appendix C, Energy bounds for the Virasoro generators and their approximants.** Weighted shifts,
  first- and higher-order energy bounds, sampled Sobolev sums, the smearing weights along both
  renormalization groups, scale-uniform energy bounds of every order for smeared approximants, essential
  self-adjointness, energy growth along the flow, and sharpness (Remark C.10, including the failure of the
  uniform bound at K = 3). Complex fermions, both sectors.
- **Appendix D, Correlation functions of smeared Koo–Saleur approximants.** Aliasing and tails, the generator
  error on vectors of finite energy, the polynomial (Theorem D.3) and exponentiated (Theorem D.5) correlation
  functions for smooth smearing at the rate ε_N² (the exponent 2 is attained, Remark D.4), what survives for
  wavelet smearing in the Neveu–Schwarz sector (Proposition D.6), and the obstruction to the published
  formulation in the Neveu–Schwarz sector for n ≥ 3 (Proposition D.7).
- **Appendix E, Pair blocks in the positive-energy representations.** How a pair block displaces the vacuum;
  the full two-component approximant (Proposition E.3) and the transport by the wavelet renormalization group
  (Proposition E.4, every order K) diverge on the vacuum; the compressions without the boundary modification
  and the cyclic current displace it by a bounded, non-vanishing amount (Proposition E.5); what these exclude
  and what they do not (Remark E.6); estimates for the smeared currents (Lemma E.7).

### Statements and proofs in the body

- **Section 1.** The title-page note and the abstract are rewritten for version 5.2. The introduction's prose
  now says which approximants converge, in which sectors and for which algebras, describes Theorem C in its
  two settings, points to the appendices for the proofs, and drops the claim that Theorem C carries over to
  the currents.
- **Theorem A and Theorem 4.16** are stated for the chiral compressions with the boundary modification
  (231) along the momentum cutoff: complex fermions in the Neveu–Schwarz sector and, on the GNS space of the
  mixed limit state with the unshifted L₀, in the Ramond sector; Majorana fermions in the Neveu–Schwarz
  sector. The rate (238) is proved with Lemma A.1. The theorems say that without the boundary modification,
  for the full approximants and for the wavelet transport the convergence fails already on the vacuum
  (Appendix E). Section 4.2.2 says what is modified and why; the sentence opening Section 4.2.4 and
  Remark 4.22 are restricted to what holds. Corollaries 4.10, 4.14 and 4.21: scope in the positive-energy
  representations.
- **Theorems 4.9 and 4.25**: the rates in Fock space proved with Lemma A.1 in place of the step "by
  linearity and density"; Theorem 4.9 for every δ > 0 and every K ≥ 2. Remark 4.8 and Lemma A.2: the
  wavelet-route rate min{δ, 1}, with min{δ, 2} at k = 0 and under re-centring.
- **Remark 4.13, Lemma 4.23, Remark 4.24, Theorem 4.25**: the true order of the constant and the condition
  on K stated; the proofs of Lemma 4.23 rewritten under its own hypotheses (with Lemma C.5); the re-centred
  smeared rate stated as far as it is proved: a full order from K = 11 on, at most ρ_c(K) − 1 < 2 for
  K = 7, 8, and open for K = 9, 10 (Lemma A.5). The proof of Theorem 4.25 covers the Neveu–Schwarz sector.
- **Lemma 4.28, Theorem 4.29, Remark 4.30**: the thresholds on K proved (K ≥ 7), the aliasing term of order
  K − m. Lemma 4.12 (a domain step), Lemma 4.15 (misprints), Lemma 4.7 and Remark 4.32 (hypotheses and
  the threshold sentence) corrected; the sentence after (263) qualified; in (265) and the sentence before
  it, the constant and the prefactor corrected.
- **Lemma 4.17, Corollary 4.18, Lemma 4.19, Corollaries 4.20 and 4.21**: the energy bound at a fixed mode
  with explicit constants of order ⟨k⟩^(3/2); essential self-adjointness proved directly; the growth
  constant grows with the order p; the rate of Corollary 4.20 for every mode, from the rate of Theorem 4.16.
  Complex fermions.
- **Corollary 4.26**: proved for K ≥ 9; for 5 ≤ K ≤ 8 conditional on the cited essential-self-adjointness
  result; open for K = 4.
- **Proposition 6.6**: stated under 3/2-regularity, that is for K ≥ 4, for every M; false for K = 3
  (Remark C.10).
- **Theorem C and Theorem 6.5**, complex fermions: (i) polynomial correlation functions for smooth smearing
  along the momentum cutoff, both sectors, every n, rate ε_N²; (ii) the exponentiated form for smooth real
  smearing; (iii) for smearing with a Daubechies scaling function of fixed order, in the Neveu–Schwarz sector:
  the exponentiated form for K ≥ 9, for 5 ≤ K ≤ 8 conditionally on a cited result, the two-point function for
  K ≥ 4, and the obstruction for n ≥ 3 (Proposition D.7); the Ramond case of (iii) is named as open;
  (iv) the identities at a fixed scale. Remark 6.7: mixed correlation functions with exponentiated Virasoro
  insertions.
- **Theorem 5.2 and Remark 5.3**: the proof of (293) covers the pair terms, for Daubechies order K ≥ 2;
  (294) is replaced by the rate that is proved; the paragraph after (291) and Proposition E.5 on the cyclic
  current of the published version.
- **Theorem B, Theorem 6.1, Corollary 6.2**: stated for the unitary groups of the chiral Koo–Saleur
  approximants along both routes, of the smeared approximants along the momentum cutoff, and of the current
  modes in the Neveu–Schwarz sector along the momentum cutoff; Ramond on the cyclic subspace.
  Proposition 6.3: the Ramond constant of the zero mode stated. Remark 6.4 rewritten: what is certified, a
  sufficient register size, item (4) corrected for the k = 0 budget, and item (5) withdrawn (a budget for the
  currents is open). Remarks 4.34 to 4.36 adjusted.
- **Definition 3.12, Remark 3.13, Lemmas 3.9, 3.11, 3.14, Corollaries 3.10, 3.15**: the pointwise exponent
  ρ_K defined, exact values and corrected tables, only the thresholds the repaired text uses, constants made
  explicit (Lemma 3.9, Corollary 3.10), Lemma 3.11 restated in the form of the source it quotes, every
  regularity hypothesis quoted from Appendix B; the normalisation of the scaling function in Section 3.1
  is ∫ s = 1, not ‖s‖_{L¹} = 1; which spectral factor of the Daubechies
  filter the text uses is said where the scaling function is introduced.
- **Majorana fermions and the Ramond sector**: Proposition 3.17, Lemma 3.18's self-dual clause, Corollary
  3.19, Remark 3.20, Definition 3.6 and Remark 4.4 restricted to what is proved; what remains open for
  Majorana fermions in the Ramond sector along the momentum cutoff is said after Proposition 3.17.

### Smaller corrections not listed above

- **Section 1.2**: the extension property of the connecting unitaries is said to require a coherent choice,
  which is not addressed here; the comparison with other multi-scale constructions reworded; a misprint
  corrected.
- **Eq. (8)**: the Pfaffian specified. **Section 2.4** (a footnote) and **Section 2.6**: statements on Majorana
  fermions restricted where the zero mode or the boundary momentum enters; a formula at the boundary momentum
  rewritten.
- **Section 4.2.3**: the description of the Ramond representation reworded. **Lemma 4.7, proof**: a
  normalisation constant corrected.

### Corrections after the independent verification of 1 December 2026

Seven further AI readers, which wrote none of the text, re-derived the appendices and the statements changed
above by routes of their own. They found no theorem, lemma, proposition or corollary that fails. They found two
false sentences in the prose (in the introduction and in Remark 3.5) and a number of imprecise ones; these were
corrected as follows.

- **Introduction and Theorem C**: the compressions without the boundary modification fail for one sign of the
  mode number (for (L/π)k ≥ 2 in the Neveu–Schwarz sector, for (L/π)k ≥ 1 in the Ramond sector); the obstruction
  is stated for one-site insertions on a lattice with L_M ≥ 2, as Proposition D.7 proves it; the constant, the
  algebra and the vector of Theorem C are named precisely; Theorem 6.5(iv) refers to the vacuum correlation
  functions.
- **Remark 3.5**: re-centring gains one order for the single modes, not throughout. **Corollary 3.19**:
  λ_N = 0 is assumed in the massless Ramond case. **The paragraph after Proposition 3.17**: an example that is
  not isometric removed.
- **Section 4.1, the sentence before Corollary 4.10, the footnote to (231), a footnote in Section 1.2**: the
  scope of the statements on the self-dual algebra, on the truncations and on the multiplicity made exact.
- **Lemma 4.15 to Corollary 4.20**: the Hilbert–Schmidt constant of Theorem 4.16 is now written C′_k, to keep it
  apart from the energy constant C_k of Lemma 4.17; Corollary 4.20 names the truncation it uses in the Ramond
  sector; a sentence of Section 4.2.2 on the rate for the compressions without the boundary modification
  corrected; misprints.
- **Remarks 4.8 and 4.24, Lemma 4.28, Corollary 4.26**: the parameters of the quoted numbers stated; an upper
  bound at K = 9, 10 that was not proved removed; the dependence of a constant on L stated; notation.
- **Appendices B, C, D**: a shell estimate restricted to m ≥ 1; the list of certificates in Remark B.9; one
  sentence added on essential self-adjointness on every core of the doubled Fock space; an inequality between
  two constants stated.

An eighth reader then re-derived Theorem 6.1, Corollary 6.2, Proposition 6.3 and Remarks 4.34 to 4.36 and 6.4, which
the seven had not covered, after version 5.2 had first been published on 1 December 2026. It found one gap and
five imprecise places, corrected the same day:

- **Corollary 4.31** had no proof and assumed a "sufficiently regular" scaling function. It is now stated for
  K ≥ 5 along the momentum cutoff, with a proof; **Theorem 6.1(ii)** and **Theorem B**, which rest on it, name
  that hypothesis.
- **Theorem 6.1**: the uniformity in t is argued; the Majorana analogue is restricted to the families (i) and
  (ii). **Theorem B**: total degree, M < N and the chirality of the current clause stated. **Remarks 4.35, 4.36,
  6.4**: a lower bound attributed to the generator error, a bound that is not small said to be so, the lattice
  state named.

## Part III. Outside the manuscript

- `docs/reference/status.md` rewritten: what version 5.2 proves, what is wrong in the published article,
  what was wrong in version 5, and what is open.
- `docs/reference/results.md` (generated by `tools/build_reference.py`): status words for version 5.2, a
  column *checked by*, and the statements of the appendices.
- `critical-reread.tex`: a note of 1 December 2026 on which of its statements did not hold, and an
  addendum with the findings of November 2026 against the published article, in the journal's
  numbering with the arXiv v3 numbers beside them. The July text, as last revised on 22 September 2026, is unchanged apart from layout.
- `README.md`, `CITATION.cff`, the reference pages and the prose of the interactive page corrected;
  `CHANGES-v4-to-v5.md` and `IMPROVEMENT-PLAN.md` kept as the record of 22 September 2026, with a note at
  the top; `guide/GUIDE-PLAN.md` on hold.
- `zini-wang-comparison.tex`: its scope stated and the Ramond sector added (closed forms in both sectors).
- The interactive page: the simulation-budget readout and figure show what Proposition 6.3 certifies; the
  recorded exponents (`docs/data/recorded.json`, `tools/make_data.py`) are the exact values and certified
  enclosures of Appendix B, so the regularity ladder gives the proved thresholds.
