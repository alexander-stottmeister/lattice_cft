"""Generate docs/reference/results.md and docs/data/results.json from the compiled aux.

Numbers and page references are read from build/free_fermion_cft_v5.aux; nothing here
hardcodes a statement number, which is the discipline sync_docs.py already applies to the
two Markdown records and the reason the hand-written parts of those drifted before. Where a
one-line description has to name another statement or an equation, it does so by label, as
{{label}}, and the number is substituted from the same aux. Statements of Sections 3 to 6 and
of the appendices (numbered A.1, B.2, ...) are indexed; an appendix is titled from its label
app:... in the aux.

The "new in v5" column is derived, not asserted: if build/free_fermion_cft_v4.aux is also
present it is the set difference of the labels.  Produce it with

    pdflatex -output-directory=build free_fermion_cft_v4.tex      (twice)

    python3 tools/build_reference.py

The status word and the "checked by" entry of each statement are hand-kept below, in CURATED,
and they are the part of this index that can drift: they record what is known about each
statement of the version named in STATUS_OF, and docs/reference/status.md says why. A numbered
statement with no CURATED row is still listed, marked "unindexed", and named in a warning.
"""
import subprocess
import json
import os
import re
import sys
import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md2html import md_to_html, page as html_page  # noqa: E402  ('page' is a loop variable below)

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(HERE, "build")
REF = os.path.join(HERE, "docs", "reference")
DATA = os.path.join(HERE, "docs", "data")
PDF = "../pdf/free_fermion_cft_v5.pdf"

# What CURATED describes: a fixed string, not the clock.
STATUS_OF = "version 5.2"

# label -> (one-line statement, status, widget anchor on the interactive page or "", checked by)
#
# status (what is known about the statement as the revision prints it):
#   proved       the revision's proof is complete, as far as it has been read
#   partial      proved only for what the description names
#   numerical    the evidence is a computation
#   definition, convention   nothing is claimed
#
# checked by: for a statement written or revised in version 5.2, the specialty of the AI agent that wrote it
# (mp mathematical physics, cqft constructive QFT, aqft algebraic QFT, qi quantum information), then the
# specialties of the AI agents that audited it, then whether the final verifier has read it; for a statement
# unchanged since version 5, the number of independent readings by AI agents in November 2026, or "none on
# record". "human" is entered only when the author records a reading by a person.
# Statements re-derived on 1 December 2026 by AI readers that wrote none of the text, listed by label: those of the
# body in VERIFIED, those of Appendices A to E in VERIFIED_APPENDIX. A statement is shown as verified only if it is
# listed here; nothing is recognised by its number. The sixteen statements whose text was corrected after their
# verifier had read it (fourteen of them have a row below) are not listed: their rows in CURATED say what was read.
VERIFIED = {'cor:viraesac', 'lem:duhamel', 'cor:KSconvbogc', 'hyp:energybound',
            'rem:corapproxvir', 'thm:A',
            'rem:moeberror', 'lem:U1cur1pconv', 'thm:U1cursmearedconv', 'rem:U1curvsvira', 'prop:momrg',
            'lem:stateconv', 'rem:zeromode', 'rem:normalisation', 'lem:convergence', 'cor:convergence',
            'def:regularity', 'rem:regularityvalues', 'lem:unifmaj', 'cor:unifmaj', 'thm:KSconv',
            'rem:duhamel1psmeared', 'lem:KSconvsmeared', 'thm:KSconvsmeared',
            'thm:KSreconstruction',
            'thm:corapprox', 'thm:B', 'cor:corapprox', 'prop:corapproxrate', 'rem:simulationbudget', 'rem:stateapprox',
            'rem:timeerror', 'rem:conformalerror'}
VERIFIED_APPENDIX = {'lem:fockrel', 'lem:waveletrate', 'lem:shiftsums', 'lem:kdependence', 'lem:smearedlower',
                     'lem:PKfacts', 'lem:shatbasic', 'lem:shatdecay', 'prop:cycle', 'thm:rhoexact', 'lem:transfer',
                     'thm:regthresholds',
                     'lem:en-shift', 'lem:en-first', 'lem:en-higher', 'lem:en-sampling', 'lem:en-weights',
                     'prop:en-smeared', 'lem:en-esa', 'lem:en-growth', 'rem:en-sharp',
                     'lem:D-alias', 'thm:D-smooth', 'rem:D-sharp', 'thm:D-unitary', 'prop:D-wavelet',
                     'prop:D-obstruction',
                     'lem:pairvacuum', 'lem:daubfilter', 'prop:fullmixing', 'prop:waveletpairs', 'prop:unmodified',
                     'rem:pairscope', 'lem:currentpairs'}

CURATED = {
 "def:convseq": ("Convergent sequences of observables between scales", "definition", "", ""),
 "def:waveletrg": ("The wavelet renormalization group, built from a Daubechies scaling function", "definition", "shat", ""),
 "prop:waveletrg": ("It is an inductive system; item (4) is the asymptotic compatibility that re-centring would break", "proved", "", "1 reading (item 2)"),
 "def:waveletrgcur": ("The same maps for currents, quadratic in the fermions", "definition", "", ""),
 "rem:recentring": ("Re-centring by the centre of mass, offered as a comparison convention and deliberately not built in", "convention", "", ""),
 "def:antiloc": ("Local one-particle spaces, discarding the last 2K-1 sites of an interval", "definition", "", ""),
 "prop:antilocal": ("The wavelet group preserves localisation", "proved", "", "none on record"),
 "rem:localisationradius": ("A strict one-sided light cone of width eps_N(2K-1), and the linear trade-off of locality against regularity", "proved", "", "none on record"),
 "lem:convergence": ("Decay of the finite products of the low-pass symbol, with explicit constants", "proved", "", "mp; audit: mp; verifier pending"),
 "cor:convergence": ("What that decay gives inside the Brillouin zone, and only there", "proved", "", "mp; audit: mp; verifier pending"),
 "lem:decay": ("Pointwise decay of the transform of the scaling function", "proved", "shat", "mp; audit: mp; verifier pending"),
 "def:regularity": ("rho-regular means sigma_K > rho: the hypothesis the published version left as 'sufficiently regular'", "definition", "ladder", ""),
 "rem:regularityvalues": ("The values of sigma_K and rho_K, exact for K = 2, 3, and which K supply the thresholds the text uses (proved in Appendix {{app:regularity}})", "proved", "ladder", "mp; audit: mp; verifier pending"),
 "lem:unifmaj": ("The uniform majorant: the two decays interlock across the Brillouin zone", "proved", "majorant", "mp; audit: mp; verifier pending"),
 "cor:unifmaj": ("The majorant in the form the dominated-convergence argument needs", "proved", "majorant", "mp; audit: mp; verifier pending"),
 "def:momrg": ("The momentum-cutoff renormalization group", "definition", "", ""),
 "prop:momrg": ("It is an inductive system, commutes with charge conjugation in the Neveu-Schwarz sector only, and the Hardy projections leave its core invariant", "proved", "", "aqft; audit: aqft, qi; verifier pending"),
 "lem:stateconv": ("The lattice vacua converge with no regularity hypothesis: complex fermions in both sectors; Majorana fermions along the wavelet group, and along the momentum cutoff in Neveu-Schwarz", "proved", "alias", "aqft; audit: aqft, qi; verifier pending (the verifier did not re-derive Steps 1 to 4 in full)"),
 "cor:stateconv": ("The scaling limit of the lattice vacua, with the rate", "proved", "alias", "aqft; audit: aqft, qi; independent verifier; correction re-read"),
 "rem:zeromode": ("The massless Ramond zero mode, where the limit is convention-dependent", "proved", "", "aqft; audit: aqft, qi; verifier pending"),
 "rem:stateconv": ("One argument covers both renormalization groups", "proved", "", "1 reading"),
 "rem:staterate": ("Where the rate comes from, and why a supremum over the aliasing class would not be small", "proved", "alias", "1 reading"),
 "def:KSapprox": ("The Koo-Saleur approximants; Theorems {{thm:A}} and {{thm:KSconvc}} concern the chiral compressions with the boundary modification ({{eq:latvirachi1pmommod}})", "definition", "", ""),
 "rem:modalgebra": ("The modified approximants' finite-scale algebra: the discrepancy vanishes for same-sign modes", "proved", "discrepancy", "none on record"),
 "def:vir": ("The one-particle Virasoro generators, renormalised: the published definition was off by L/pi", "definition", "", ""),
 "rem:normalisation": ("The central charge is 1 (resp. 1/2) for every L under this normalisation", "proved", "", "aqft; audit: aqft, qi; verifier pending"),
 "cor:viraesa": ("Analytic vectors, with radius 1/abs(k) uniform in the basis vector", "proved", "radius", "none on record"),
 "rem:impcond": ("The Majorana implementability condition", "proved", "", "none on record"),
 "lem:KSconv": ("Wavelet route, one particle: convergence on the whole domain, not just a core", "proved", "rates", "mp; audit: mp; verifier pending"),
 "rem:KSconvrate": ("The sharp rate in the Sobolev scale, with a matching lower bound at the Brillouin-zone edge", "proved", "rates", "mp; audit: mp; independent verifier; correction re-read"),
 "thm:KSconv": ("Convergence of the approximants in the Fock representation (c = 0), with a rate (by Lemma {{lem:fockrel}})", "proved", "rates", "mp; audit: mp; verifier pending"),
 "cor:KSconvbog": ("The one-particle Bogoliubov transformations, made quantitative", "proved", "duhamel", "aqft; audit: aqft; independent verifier; correction re-read"),
 "rem:KSunitaryconv": ("The estimate for multinomials in the creation and annihilation operators", "proved", "", "none on record"),
 "lem:duhamel1p": ("One-particle energy growth and Duhamel: linear in t at k = 0, exponential otherwise", "proved", "duhamel", "mp; audit: mp; verifier pending"),
 "rem:duhamel1psmeared": ("The same for smeared generators, with the order of the constant and the condition on K stated", "proved", "duhamel", "mp; audit: mp; verifier pending"),
 "cor:KSderivationconv": ("The derivations, with no t-dependence at all", "proved", "duhamel", "aqft; audit: aqft; verifier pending"),
 "lem:KSconvc": ("Momentum-cutoff route, one particle: the sharp rate, with no regularity of the scaling function", "proved", "rates", "mp; audit: mp; independent verifier; correction re-read"),
 "thm:KSconvc": ("Convergence in the positive-energy representations, Theorem {{thm:A}}: the boundary-truncated chiral compressions ({{eq:latvirachi1pmommod}}) along the momentum cutoff, with a rate; complex fermions in both sectors (the Ramond rate for the truncation symmetric in both indices), Majorana in Neveu-Schwarz (the rate on product vectors only). The unmodified compressions displace the vacuum; the full approximants and the wavelet transport diverge (Appendix {{app:pairblocks}})", "proved", "rates", "aqft, mp; audit: cqft, aqft, mp; independent verifier; correction re-read (its Majorana estimate read, not re-derived)"),
 "lem:energybound1k": ("The energy bound at fixed mode, with a constant of order <k>^(3/2), needing no regularity; complex fermions, both sectors", "proved", "", "cqft; audit: cqft, aqft; independent verifier; correction re-read"),
 "cor:viraesac": ("Essential self-adjointness on every core for the conformal Hamiltonian", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:duhamel": ("Energy growth and Duhamel in Fock space, with a constant depending on the order p", "proved", "duhamel", "cqft; audit: cqft, aqft; verifier pending"),
 "cor:KSunitariesc": ("The unitary groups, with a rate for every mode (given the rate of Theorem {{thm:KSconvc}})", "proved", "duhamel", "cqft; audit: cqft, aqft; independent verifier; correction re-read"),
 "cor:KSconvbogc": ("The Bogoliubov transformations on the momentum-cutoff route", "proved", "duhamel", "cqft; audit: cqft, aqft; verifier pending"),
 "rem:moeberror": ("The Moebius generators: their pair blocks vanish along the momentum cutoff and diverge along the wavelet renormalization group", "proved", "", "aqft; audit: cqft, aqft; verifier pending"),
 "lem:KSconvsmeared": ("The smeared approximants: uniform bound, domain and rate", "proved", "rates", "mp; audit: mp, cqft; verifier pending"),
 "rem:smearphase": ("The smearing error is a pure phase; re-centring gains a full order from K = 11 on and less at K = 7, 8; K = 9, 10 open", "partial", "phase", "mp; audit: mp; independent verifier; correction re-read"),
 "thm:KSconvsmeared": ("Convergence of the smeared approximants, with a rate; its rate needs K >= 7", "proved", "phase", "mp; audit: mp; verifier pending"),
 "cor:KSconvsmeared": ("The smeared unitaries: proved for K >= 9; for 5 <= K <= 8 conditional on a cited self-adjointness result; open for K = 4", "partial", "", "cqft; audit: cqft, aqft, qi; independent verifier; correction re-read"),
 "rem:KSconvsmeared": ("Lifting the restriction to basic sequences", "proved", "jackson", "none on record"),
 "lem:loopjackson": ("A Jackson estimate for the loop renormalization group; the aliasing term is of order K - m", "proved", "jackson", "mp; audit: mp; independent verifier; correction re-read"),
 "thm:KSreconstruction": ("Reconstruction for every smooth loop, not only basic sequences, with its thresholds on K", "proved", "jackson", "mp; audit: mp; verifier pending"),
 "rem:reconstructionrate": ("The two-scale rate", "proved", "jackson", "mp; audit: mp; verifier pending"),
 "cor:KSconvbogsmeared": ("The smeared Bogoliubov transformations along the momentum cutoff, for K >= 5 (hypothesis and proof added on 1 December 2026)", "proved", "duhamel", "supervising session; audit: verifier (1 Dec 2026)"),
 "rem:errorrates": ("The rate at nonzero mode is not an artefact of the estimate", "numerical", "rates", "mp; audit: mp; verifier pending"),
 "rem:noquotient": ("Why the supremum must be taken with care: the step Finding 1 shows to be false", "proved", "shat", "none on record"),
 "rem:stateapprox": ("Simulating the theory: what the scale and the resolution mean in qubits", "proved", "budget", "qi; no audit; verifier pending"),
 "rem:timeerror": ("The error of the time evolution, linear in abs(t) at zero mode", "proved", "duhamel", "qi; no audit; verifier pending"),
 "rem:conformalerror": ("The error for nonzero modes, on analytic vectors", "proved", "radius", "qi; no audit; verifier pending"),
 "lem:U1cur1pconv": ("The truncated current is exact on the bulk and its off-diagonal blocks vanish identically", "proved", "current", "1 reading; independent verifier"),
 "thm:U1cursmearedconv": ("Convergence of the smeared U(1) current in the Neveu-Schwarz sector along the momentum cutoff: the truncated current, Daubechies order K >= 2, with a proved rate; the cyclic current of the published version fails at the vacuum", "proved", "current", "aqft; audit: mp, aqft; verifier pending"),
 "rem:U1curvsvira": ("Four ways the current is better behaved than the Virasoro generators", "proved", "current", "aqft; audit: mp, aqft; verifier pending"),
 "thm:corapprox": ("Convergence of the fermion correlation functions under unitary groups, Theorem {{thm:B}}: Koo-Saleur approximants along both routes, smeared ones along the momentum cutoff, current modes in Neveu-Schwarz along the momentum cutoff", "proved", "budget", "qi; no audit; verifier pending"),
 "cor:corapprox": ("The same for a wider class of observables", "proved", "", "qi; no audit; verifier pending"),
 "prop:corapproxrate": ("The explicit error bound for the chiral time evolution along the momentum cutoff", "proved", "budget", "qi; audit: mp; verifier pending"),
 "rem:simulationbudget": ("The error budget: what Proposition {{prop:corapproxrate}} certifies, a sufficient register size, and what is open", "proved", "budget", "qi; audit: mp; verifier pending"),
 "thm:corapproxvir": ("Convergence of the Virasoro correlation functions, Theorem {{thm:C}}: proved for smooth smearing along the momentum cutoff (both sectors, every n, rate eps_N^2; exponentiated form). For Daubechies smearing, Neveu-Schwarz only: exponentiated form for K >= 9 (5 <= K <= 8 conditional), n = 2 for K >= 4; for n >= 3 the published form is ill-posed (Appendix {{app:theoremC}})", "partial", "budget", "cqft; audit: cqft, aqft, qi; independent verifier; correction re-read"),
 "hyp:energybound": ("The scale-uniform energy bound for smeared approximants, under 3/2-regularity (K >= 4), every M", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "rem:corapproxvir": ("Mixed correlation functions with exponentiated Virasoro insertions; polynomial insertions are not treated", "proved", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "lem:fockrel": ("Relative bounds for second quantisation: the number-preserving part by dGamma(A), the pair parts by Hilbert-Schmidt norms", "proved", "", "mp; audit: mp; verifier pending (not the self-dual sentences of (b), (c))"),
 "lem:waveletrate": ("One-particle rate on the wavelet route, with no Sobolev hypothesis", "proved", "rates", "mp; audit: mp; verifier pending (not the clause on r and iota)"),
 "lem:shiftsums": ("Sums of weighted shifts", "proved", "", "mp; audit: mp; verifier pending"),
 "lem:kdependence": ("Explicit dependence of the constants on the mode k", "proved", "", "mp; audit: mp; verifier pending"),
 "lem:smearedlower": ("Lower bounds for the smeared error, which limit what re-centring gains", "proved", "phase", "mp; audit: mp; verifier pending"),
 "lem:PKfacts": ("Facts about the Daubechies polynomial P_K", "proved", "", "mp; audit: mp; verifier pending"),
 "lem:shatbasic": ("Basic bounds on the transform of the scaling function, and where it vanishes", "proved", "shat", "mp; audit: mp; verifier pending"),
 "lem:shatdecay": ("Pointwise decay of the transform from finite products of the low-pass symbol", "proved", "shat", "mp; audit: mp; verifier pending"),
 "prop:cycle": ("The cycle {2pi/3, 4pi/3} bounds the Sobolev exponent from above", "proved", "ladder", "mp; audit: mp; verifier pending"),
 "thm:rhoexact": ("The pointwise exponent in closed form, for every K", "proved", "ladder", "mp; audit: mp; verifier pending"),
 "lem:transfer": ("The transfer operator and its action", "proved", "ladder", "mp; audit: mp; verifier pending"),
 "prop:transferbounds": ("Transfer-operator bounds: the certificates", "proved", "ladder", "mp; audit: mp; independent verifier; correction re-read"),
 "thm:regthresholds": ("The regularity thresholds for every K, and sigma_2 = 1, sigma_3 = 3 - log_2 3", "proved", "ladder", "mp; audit: mp; verifier pending"),
 "rem:regcertificates": ("How the certificates are computed, in exact arithmetic (numerics/os_check20.py, os_check21.py)", "proved", "ladder", "mp; audit: mp; independent verifier; correction re-read (an imprecision found, see the status page)"),
 "def:en-shift": ("Weighted shifts", "definition", "", ""),
 "lem:en-shift": ("One-particle constants of the shifts, and the exact energy shift", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:en-first": ("First-order energy bounds", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:en-higher": ("Higher-order energy bounds", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:en-sampling": ("Sampled Sobolev sums", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:en-weights": ("The smearing weights along both renormalization groups", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "prop:en-smeared": ("Scale-uniform energy bounds of every order for smeared approximants", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:en-esa": ("Essential self-adjointness, on every core for the energy, of smeared generators with symmetric coefficients and the summability the lemma states", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:en-growth": ("Energy growth along the flow, with the regularisation written out", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "rem:en-sharp": ("Sharpness: among others, the failure of the uniform bound at K = 3", "proved", "", "cqft; audit: cqft, aqft; verifier pending"),
 "lem:D-alias": ("Aliasing and tails of smooth smearing functions on the lattice", "proved", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "lem:D-generror": ("The generator error on vectors of finite energy", "proved", "", "cqft; audit: cqft, aqft, qi; independent verifier; correction re-read"),
 "thm:D-smooth": ("Polynomial correlation functions, smooth smearing: convergence at the rate eps_N^2", "proved", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "rem:D-sharp": ("The exponent 2 is attained", "proved", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "thm:D-unitary": ("Exponentiated correlation functions, smooth smearing", "proved", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "prop:D-wavelet": ("What survives for wavelet-smeared functions (Neveu-Schwarz; the exponentiated form for K >= 9, conditional for 5 <= K <= 8; n = 2 for K >= 4)", "partial", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "prop:D-obstruction": ("The continuum side is infinite for n >= 3 once n >= 2 rho_c(K) - 1 (Neveu-Schwarz)", "proved", "", "cqft; audit: cqft, aqft, qi; verifier pending"),
 "lem:pairvacuum": ("How a pair block displaces the vacuum", "proved", "", "aqft; audit: mp, aqft; verifier pending"),
 "lem:daubfilter": ("Facts about the Daubechies filter used below", "proved", "", "aqft; audit: mp, aqft; verifier pending"),
 "prop:fullmixing": ("The full two-component approximant: its chirality-mixing part diverges on the vacuum", "proved", "", "aqft; audit: mp, aqft; verifier pending"),
 "prop:waveletpairs": ("The wavelet transport: the pair blocks diverge, already at k = 0, for every K", "proved", "", "aqft; audit: mp, aqft; verifier pending"),
 "prop:unmodified": ("Unmodified approximants and cyclic currents: the vacuum is displaced by a bounded, non-vanishing amount", "proved", "", "aqft; audit: mp, aqft; verifier pending"),
 "rem:pairscope": ("What the three propositions above exclude, and what they do not", "proved", "", "aqft; audit: mp, aqft; verifier pending"),
 "lem:currentpairs": ("Smeared currents: pair and diagonal estimates", "proved", "current", "aqft; audit: mp, aqft; verifier pending"),
}

KIND = {"def": "Definition", "prop": "Proposition", "rem": "Remark", "lem": "Lemma",
        "cor": "Corollary", "thm": "Theorem", "hyp": "Proposition"}
SECTIONS = {3: "Scaling limits of lattice fermions", 4: "Approximation of conformal symmetries",
            5: "Approximation of Wess-Zumino-Witten currents", 6: "Approximation of correlation functions"}
NUMBER = re.compile(r"^(\d+|[A-Z])\.(\d+)$")


def groups(s, i):
    """The top-level brace groups of the balanced group that starts at s[i] == '{'."""
    out, depth, start = [], 0, None
    for j in range(i, len(s)):
        c = s[j]
        if c == "{":
            depth += 1
            if depth == 2:
                start = j + 1
        elif c == "}":
            depth -= 1
            if depth == 1:
                out.append(s[start:j])
            elif depth == 0:
                return out
    return out


def read_aux(path, everything=False):
    out = {}
    if not os.path.exists(path):
        return out
    t = open(path, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r"\\newlabel\{([^}]+)\}(?=\{)", t):
        g = groups(t, m.end())
        if len(g) < 2:
            continue
        lab, num, page, title = m.group(1), g[0], g[1], (g[2] if len(g) > 2 else "")
        if everything:
            if not lab.endswith("@cref"):
                out[lab] = (num, page, title)
            continue
        if lab.split(":")[0] not in KIND:
            continue
        if NUMBER.match(num):
            out[lab] = (num, page, title)
    return out


def substitute(text, numbers):
    """Replace {{label}} by the printed number from the aux; an unknown label stops the build."""
    def one(m):
        lab = m.group(1)
        if lab not in numbers:
            sys.exit("build_reference.py: unknown label %r in a description" % lab)
        return numbers[lab][0]
    return re.sub(r"\{\{([^}]+)\}\}", one, text)


def plain(title):
    """The optional title of a statement or an appendix as the aux records it, without TeX markup."""
    s = re.sub(r"\\color\s*\{[^}]*\}", "", title)
    for mac, txt in (("pi", "pi"), ("pm", "±"), ("infty", "∞"), ("sigma", "sigma"), ("rho", "rho"),
                     ("delta", "delta"), ("varepsilon", "eps"), ("epsilon", "eps"), ("ell", "l")):
        s = re.sub(r"\\%s(?![A-Za-z])\s*" % mac, txt, s)
    s = re.sub(r"\\[A-Za-z]+\s*", "", s)
    s = s.replace("$", "").replace("{", "").replace("}", "").replace("|", "/").replace("_", "").replace("^", "")
    return re.sub(r"\s+", " ", s).strip()


def section_key(num):
    head = NUMBER.match(num).group(1)
    return (0, int(head), "") if head.isdigit() else (1, 0, head)


def source_date():
    """The date of the source this index is generated from, never today's date.

    SOURCE_DATE_EPOCH first, for the same reason the PDF build honours it; then the last commit
    that touched the manuscript, which is stable across machines and days; and if neither is
    available, fail rather than silently substituting the clock and making the output
    irreproducible again.
    """
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.datetime.fromtimestamp(int(epoch), datetime.timezone.utc).date().isoformat()
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", "free_fermion_cft_v5.tex"],
                             cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                             capture_output=True, text=True)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    except OSError:
        pass
    sys.exit("build_reference.py: no SOURCE_DATE_EPOCH and no git date for the manuscript; "
             "refusing to stamp today's date into files that must regenerate identically")


def main():
    v5 = read_aux(os.path.join(BUILD, "free_fermion_cft_v5.aux"))
    v4 = read_aux(os.path.join(BUILD, "free_fermion_cft_v4.aux"))
    if not v5:
        sys.exit("build/free_fermion_cft_v5.aux is missing; compile the revision first")
    numbers = read_aux(os.path.join(BUILD, "free_fermion_cft_v5.aux"), everything=True)
    appendix_titles = {v[0]: plain(v[2]) for k, v in numbers.items()
                       if k.startswith("app:") and re.match(r"^[A-Z]$", v[0])}
    v5 = {k: v for k, v in v5.items() if section_key(v[0])[0] == 1 or section_key(v[0])[1] in SECTIONS}
    unknown = sorted(VERIFIED_APPENDIX - set(v5))
    if unknown:
        sys.exit("build_reference.py: VERIFIED_APPENDIX names labels that are no statements of the aux: %s"
                 % ", ".join(unknown))
    missing = sorted(set(v5) - set(CURATED))
    extra = sorted(set(CURATED) - set(v5))
    if missing or extra:
        print("  WARNING: curated table out of step with the aux")
        for m in missing:
            print("    in the aux but not curated (listed as unindexed): %s (%s)" % (m, v5[m][0]))
        for e in extra:
            print("    curated but not in the aux: %s" % e)

    os.makedirs(REF, exist_ok=True)
    os.makedirs(DATA, exist_ok=True)
    rows = []
    for lab, (num, page, title) in sorted(v5.items(), key=lambda kv: (section_key(kv[1][0]), int(kv[1][0].split(".")[1]))):
        if lab in CURATED:
            desc, status, widget, checked = CURATED[lab]
            if lab in VERIFIED or lab in VERIFIED_APPENDIX:
                checked = checked.replace("verifier pending", "independent verifier")
            desc = substitute(desc, numbers)
        else:
            desc, status, widget, checked = (plain(title), "unindexed", "", "")
        rows.append(dict(label=lab, number=num, page=int(page), section=num.split(".")[0],
                         kind=KIND[lab.split(":")[0]], statement=desc, status=status,
                         checked_by=checked, widget=widget, new_in_v5=(bool(v4) and lab not in v4)))

    # NOT the clock. This line is baked into three committed files, so a build date makes them
    # regenerate differently every day and the audit's byte-identity check can only pass on the
    # day they were committed -- which is exactly what happened: twenty-one review passes ran on
    # 2026-09-23 and every one of them saw step 8 green, and it has failed every day since.
    # What the line is for is telling a reader which version of the manuscript this index
    # reflects, so take the date from the manuscript, the way tools/build_pdfs.sh takes its
    # timestamps from a fixed epoch rather than from now.
    stamp = source_date()
    L = ["# Results index", "",
         "One row per numbered statement of the revision. Generated by `tools/build_reference.py`",
         "from `build/free_fermion_cft_v5.aux`, the manuscript as last committed on %s;" % stamp,
         "**do not edit by hand**, the numbers come",
         "from the compiled document and change when it is recompiled.", ""]
    if v4:
        n_new = sum(1 for r in rows if r["new_in_v5"])
        L += ["The **new** column marks the %d statements that do not appear in `free_fermion_cft_v4.tex`," % n_new,
              "derived by comparing the two auxiliary files rather than asserted.", ""]
    else:
        L += ["> `build/free_fermion_cft_v4.aux` was not present, so the *new in v5* column is omitted.",
              "> Compile the draft with `pdflatex -output-directory=build free_fermion_cft_v4.tex` to get it.", ""]
    L += ["The **status** and **checked by** columns are kept by hand in the generator and describe",
          "%s; [status.md](status.md) gives the reasons. Status words:" % STATUS_OF,
          "**proved**: the revision's proof is complete, as far as it has been read;",
          "**partial**: proved only for what the row names;",
          "**numerical**: the evidence is a computation; **definition** and **convention**: nothing is claimed;",
          "**unindexed**: a statement whose row has not been written yet.", "",
          "**Checked by**, for a statement written or revised in %s: the specialty of the AI agent" % STATUS_OF,
          "that wrote it (*mp* mathematical physics, *cqft* constructive QFT, *aqft* algebraic QFT, *qi* quantum",
          "information), then the specialties of the AI agents that audited it, then *independent verifier* if a",
          "further AI reader that wrote none of the text re-derived it on 1 December 2026, and *verifier pending*",
          "if not; a parenthesis names what that reader did not re-derive."
          " *Independent verifier; correction re-read*: a small correction was applied to the statement or its proof"
          " on 1 December 2026 after that reading, and a further AI reader checked the corrected passage on"
          " 2 December 2026.",
          "For a statement unchanged since version 5: the number of independent readings by AI",
          "agents in November 2026, or *none on record*. *human* is entered only when the author records a",
          "reading by a person. The last column links to the widget on the interactive page that lets you vary",
          "the parameters.", ""]
    seen = []
    for r in rows:
        if r["section"] not in seen:
            seen.append(r["section"])
    for sec in seen:
        srows = [r for r in rows if r["section"] == sec]
        if sec.isdigit():
            L += ["## Section %s. %s" % (sec, SECTIONS[int(sec)]), ""]
        else:
            L += ["## Appendix %s. %s" % (sec, appendix_titles.get(sec, "")), ""]
        head = "| statement | page | what it says | status | checked by |" + (" new |" if v4 else "") + " explore |"
        L += [head, "|---|---|---|---|---|" + ("---|" if v4 else "") + "---|"]
        for r in srows:
            link = "[p. %d](%s#page=%d)" % (r["page"], PDF, r["page"])
            w = "[%s](../index.html#%s)" % (r["widget"], r["widget"]) if r["widget"] else ""
            row = "| **%s %s** | %s | %s | %s | %s |" % (r["kind"], r["number"], link, r["statement"], r["status"],
                                                      r["checked_by"])
            if v4:
                row += " %s |" % ("yes" if r["new_in_v5"] else "")
            L += [row + " %s |" % w]
        L += [""]
    open(os.path.join(REF, "results.md"), "w").write("\n".join(L) + "\n")
    with open(os.path.join(DATA, "results.json"), "w") as f:
        # "manuscript_date", not "generated": the value is the date of the source this index
        # reflects, and calling it the generation date said the file was made on a day it
        # was not. Nothing reads the field, so the rename costs nothing and the old name
        # was the last place the clock's meaning survived.
        json.dump({"manuscript_date": stamp, "status_of": STATUS_OF, "rows": rows}, f, indent=1)
    print("  results.md: %d statements, %d sections, %d new in v5, %d unindexed"
          % (len(rows), len(seen), sum(1 for r in rows if r["new_in_v5"]),
             sum(1 for r in rows if r["status"] == "unindexed")))
    print("  results.json written")

    # Render the reference pages to HTML. GitHub renders the Markdown when browsing the
    # repository, but the site sets .nojekyll, so Pages serves files verbatim: without this
    # docs/reference/ has no index and results.md is served as plain text.
    titles = {"README": "Reference", "status": "Status", "notation": "Notation and conventions",
              "definitions": "Definitions", "results": "Results index"}
    rendered, missing = 0, []
    for stem, title in titles.items():
        src = os.path.join(REF, stem + ".md")
        if not os.path.exists(src):
            missing.append(stem + ".md")
            continue
        body = md_to_html(open(src, encoding="utf-8").read())
        out = "index.html" if stem == "README" else stem + ".html"
        with open(os.path.join(REF, out), "w", encoding="utf-8") as f:
            f.write(html_page(title + " \u2014 lattice CFT", body))
        rendered += 1
    # Report what was rendered, not how many pages are expected: printing len(titles) said
    # five however many sources were actually present, so a page that had gone missing was
    # reported as rendered. A missing source is named rather than passed over in silence.
    print("  %d of %d reference pages rendered to HTML" % (rendered, len(titles)))
    if missing:
        print("  NOT rendered, source absent: %s" % ", ".join(sorted(missing)))


if __name__ == "__main__":
    main()
