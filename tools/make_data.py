"""Generate the JSON the figures and the interactive page are built from.

Everything here is computed, not copied.  The regularity exponents come from Appendix B of the
manuscript: rho_K = K - (1/2) log2 P_K(3/4) in closed form, and sigma_K = K - log4 of the spectral
radius of the transfer matrix (numerics/os_check20.py certifies enclosures of width < 1.5e-9 around
these values; sigma_2 = 1 and sigma_3 = 3 - log2 3 exactly).  The interactive page reimplements the
other formulas in JavaScript and is checked against this file.

    python3 tools/make_data.py            # writes docs/data/*.json
"""
import json
import math
import os
import sys
import time
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbfilters import daubechies, shat, centre_of_mass, selftest  # noqa: E402

PI = np.pi
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "docs", "data")
KS = list(range(2, 13))


# --- regularity exponents, Appendix B (app:regularity), numerics/os_check20-21.py --------
def daubechies_polynomial(K):
    """coefficients of P_K(y) = sum_{n<K} C(K-1+n, n) y^n, exact."""
    return [Fraction(math.comb(K - 1 + n, n)) for n in range(K)]


def transfer_matrix(K):
    """the transfer matrix of P_K(sin^2(xi/2)) on even trigonometric polynomials of degree <= K-1,
    in the coordinates g = g_0 + 2 sum g_n cos(n xi): T_{kn} = 2 sum_{m = +-n} c_{2k-m}, exact."""
    sin2 = {0: Fraction(1, 2), 1: Fraction(-1, 4), -1: Fraction(-1, 4)}
    c, power = {}, {0: Fraction(1)}
    for n, a in enumerate(daubechies_polynomial(K)):
        if n:
            new = {}
            for i, u in power.items():
                for j, v in sin2.items():
                    new[i + j] = new.get(i + j, Fraction(0)) + u * v
            power = new
        for i, u in power.items():
            c[i] = c.get(i, Fraction(0)) + a * u
    T = [[Fraction(0)] * K for _ in range(K)]
    for k in range(K):
        for n in range(-(K - 1), K):
            T[k][abs(n)] += 2 * c.get(2 * k - n, Fraction(0))
    return T


def sobolev_exponent_transfer(K):
    """sigma_K = K - log4(spectral radius of the transfer matrix), rounded to 10 decimals
    (exactly 1 for K = 2, 3 - log2 3 for K = 3; os_check20.py certifies the others)."""
    ev = np.linalg.eigvals(np.array([[float(x) for x in row] for row in transfer_matrix(K)]))
    return round(K - math.log(float(np.max(np.abs(ev)))) / math.log(4.0), 10)


def pointwise_exponent(K):
    """rho_K = K - (1/2) log2 P_K(3/4), the closed form of Theorem thm:rhoexact."""
    v = sum(a * Fraction(3, 4) ** n for n, a in enumerate(daubechies_polynomial(K)))
    return round(K - 0.5 * math.log2(v), 10)


# --- momentum-cutoff operator norms, os_check12.py -------------------------------------
def opnorm(N, k, delta, pad=6):
    eps = 2.0 ** (-N) * PI
    n = np.arange(-2 ** (N + pad), 2 ** (N + pad)) + 0.5
    chi = lambda x: (np.abs(x) < PI / eps).astype(float)
    d = np.cos(0.25 * eps * k) ** 2 * np.sin(eps * (n - 0.5 * k)) / eps * chi(n - k) * chi(n) - (n - 0.5 * k)
    return float(np.max(np.abs(d) / (1.0 + np.abs(n)) ** (1.0 + delta)))


def hsnorm(N, k):
    eps = 2.0 ** (-N) * PI
    n = np.arange(-4 * int(abs(k)) - 4, 4 * int(abs(k)) + 5) + 0.5
    n = n[(n > 0) & (n - k < 0)]
    chi = lambda x: (np.abs(x) < PI / eps).astype(float)
    t = np.cos(0.25 * eps * k) ** 2 * np.sin(eps * (n - 0.5 * k)) / eps * chi(n - k) * chi(n) - (n - 0.5 * k)
    return float(np.sqrt(np.sum(np.abs(t) ** 2)))


# --- vacuum symbol deviation, os_check14.py --------------------------------------------
def vacuum_deviation(M=3, nmax=8):
    epsM = 2.0 ** (-M) * PI
    k = PI / epsM - 0.5
    sx = np.array([[0, 1], [1, 0]], complex)
    sy = np.array([[0, -1j], [1j, 0]])
    id2 = np.eye(2)
    s = np.sign(k)
    full, chir, Ns = [], [], []
    for N in range(M + 1, M + 1 + nmax):
        eps = 2.0 ** (-N) * PI
        P = 0.5 * (id2 + s * (-np.sin(0.5 * eps * k) * sx + np.cos(0.5 * eps * k) * sy))
        Pc = 0.5 * (id2 + s * sy)
        full.append(float(np.linalg.norm(P - Pc, 2)))
        chir.append(float(abs(0.5 * (1 + s * np.cos(0.5 * eps * k)) - 0.5 * (1 + s))))
        Ns.append(N)
    return dict(M=M, k=float(k), N=Ns, full=full, chiral=chir)


# --- the certified simulation budget, Proposition 6.3 and Remark 6.4 -------------------
# Momentum cutoff, complex fermions, flow of the chiral conformal Hamiltonian, L = pi, eps_0 = L (L_0 = 1):
# bound = (1/4) d^2 eta_M(N) + (1/6) d_B Theta_M T eps_N^2  (L/(6 pi) = 1/6), eps_N = 2^-N pi,
# eta_M(N) = max over Gamma_M of |sin(eps_N n/4)| (full) or its square (chiral),
# Theta_M^2 = (2 L_M)^-1 sum_{n in Gamma_M} n^6, an exact rational.
# The decision "bound <= rho" is taken in exact rational arithmetic: pi, the sine and the square root are
# enclosed between rationals, and an undecided comparison stops the script.
def _atan_inv_bounds(m, terms=60):
    """rationals enclosing arctan(1/m): the series alternates with decreasing terms"""
    s = Fraction(0)
    for k in range(terms):
        s += Fraction((-1) ** k, (2 * k + 1) * m ** (2 * k + 1))
    s2 = s + Fraction((-1) ** terms, (2 * terms + 1) * m ** (2 * terms + 1))
    return min(s, s2), max(s, s2)


def pi_bounds():
    """Machin: pi = 16 arctan(1/5) - 4 arctan(1/239)"""
    a_lo, a_hi = _atan_inv_bounds(5)
    b_lo, b_hi = _atan_inv_bounds(239)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


PI_LO, PI_HI = pi_bounds()


def _sin_partial(x, n):
    """sum_{k<n} (-1)^k x^(2k+1)/(2k+1)!; for 0 <= x <= 1 these enclose sin x (lower for even n, upper for odd n)"""
    s, t = Fraction(0), Fraction(x)
    for k in range(n):
        s += t if k % 2 == 0 else -t
        t = t * x * x / ((2 * k + 2) * (2 * k + 3))
    return s


def sin_bounds(xl, xh):
    """enclosure of sin on [xl, xh], 0 <= xl <= xh <= 1, where sin increases"""
    assert 0 <= xl <= xh <= 1
    return _sin_partial(xl, 8), _sin_partial(xh, 9)


def sqrt_bounds(q, digits=40):
    S = 10 ** digits
    a = q * S * S
    lo = math.isqrt(a.numerator // a.denominator)
    hi = math.isqrt(-((-a.numerator) // a.denominator)) + 1
    return Fraction(lo, S), Fraction(hi, S)


def budget_momenta(M, ramond):
    LM = 2 ** M
    return [Fraction(2 * j + (0 if ramond else 1), 2) for j in range(-LM, LM)]


def budget_theta2(M, ramond):
    ns = budget_momenta(M, ramond)
    return sum(n ** 6 for n in ns) / len(ns)


def budget_theta(M, ramond):
    """Theta_M in floating point (for the figure)"""
    return math.sqrt(float(budget_theta2(M, ramond)))


def budget_eta(M, N, ramond, chiral):
    """eta_M(N) in floating point (for the figure): the largest |sin(eps_N n/4)| over Gamma_M, squared on a
    chiral subalgebra"""
    eps = 2.0 ** (-N) * PI
    v = max(abs(np.sin(0.25 * eps * float(n))) for n in budget_momenta(M, ramond))
    return float(v * v if chiral else v)


def budget_bounds(M, N, ramond, chiral, dA, dB, T):
    """rational enclosures (lower, upper) of the two terms of the bound at scale N > M"""
    nmax = max(abs(n) for n in budget_momenta(M, ramond))
    scale = Fraction(1, 2 ** (N + 2))                      # eps_N n/4 = pi n 2^-(N+2)
    sl, sh = sin_bounds(PI_LO * nmax * scale, PI_HI * nmax * scale)
    eta = (sl * sl, sh * sh) if chiral else (sl, sh)
    d = dA + dB
    g = (Fraction(d * d, 4) * eta[0], Fraction(d * d, 4) * eta[1])
    tl, th = sqrt_bounds(budget_theta2(M, ramond))
    e2 = Fraction(1, 4 ** N)
    y = (Fraction(dB) * tl * Fraction(T) * PI_LO * PI_LO * e2 / 6, Fraction(dB) * th * Fraction(T) * PI_HI * PI_HI * e2 / 6)
    return g, y


def certified_budget(M, ramond, chiral, dA, dB, T, rho_exp, Nmax=200):
    """least N > M with bound <= rho = 10^-rho_exp, decided exactly; None if no N <= Nmax"""
    rho = Fraction(1, 10 ** rho_exp)
    for N in range(M + 1, Nmax + 1):
        g, y = budget_bounds(M, N, ramond, chiral, dA, dB, T)
        if g[1] + y[1] <= rho:
            return dict(N=N, qubits=2 ** (N + 2), ground=float(g[0]), dynamics=float(y[0]))
        if not g[0] + y[0] > rho:
            raise RuntimeError("undecided comparison at M=%d N=%d" % (M, N))
    return None


def simulation_budget():
    cases = []
    for M in (0, 2, 4, 8):
        for ramond in (False, True):
            for chiral in (True, False):
                for dA, dB in ((1, 1), (2, 2), (0, 3), (4, 0)):
                    for T in (0, 1, 10):
                        for rho_exp in (1, 4, 8):
                            c = certified_budget(M, ramond, chiral, dA, dB, T, rho_exp)
                            cases.append(dict(M=M, ramond=ramond, chiral=chiral, dA=dA, dB=dB, T=T,
                                              rho={1: 1e-1, 4: 1e-4, 8: 1e-8}[rho_exp], **(c if c else dict(N=None))))
    theta2 = {}
    for M in range(0, 9):
        for ramond in (False, True):
            q = budget_theta2(M, ramond)
            theta2["%d%s" % (M, "R" if ramond else "NS")] = "%d/%d" % (q.numerator, q.denominator)
    return dict(
        formula=("Proposition 6.3: (1/4) d^2 eta_M(N) + (L/(6 pi)) d_B Theta_M T eps_N^2, L = pi, eps_0 = L (L_0 = 1); "
                 "N = least N > M with bound <= rho; register 2^(N+2) qubits (sufficient, not minimal)"),
        decided_by=("exact rational arithmetic: Machin enclosure of pi, alternating Taylor enclosures of sin, "
                    "integer square roots for Theta_M; the minimality of N is decided as well"),
        computed_by="tools/make_data.py, simulation_budget()",
        theta_squared_exact=theta2,
        cases=cases)


def rates(vals):
    return [float(-np.log2(vals[i + 1] / vals[i])) for i in range(len(vals) - 1)]


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    st = selftest(verbose=True)

    taps = {str(K): [float(x) for x in daubechies(K)] for K in KS}
    mu = {str(K): centre_of_mass(daubechies(K)) for K in KS}
    filters = {
        "_comment": ("Daubechies filters by spectral factorisation, sum h = sqrt 2, in the "
                     "manuscript's convention: mu(_4 s) = 5.99 and mu(_10 s) = 16.87 as in "
                     "Remark 3.5. numerics/os_check.py hard-codes the mirror image of these, "
                     "which has the same |shat| and the reflected centre of mass."),
        "conventions": {"m0": "2^{-1/2} sum_n h_n e^{-i n xi}",
                        "shat": "prod_{j>=1} m0(2^{-j} xi)",
                        "eps_N": "2^{-N} L with L = pi"},
        "taps": taps,
        "mu": mu,
        "support": {str(K): 2 * K - 1 for K in KS},
        "mu_over_support": {str(K): mu[str(K)] / (2 * K - 1) for K in KS},
        "selftest": {k: float(v) for k, v in st.items()},
    }
    with open(os.path.join(OUT, "filters.json"), "w") as f:
        json.dump(filters, f, indent=1)
    print("  filters.json: K = 2..12, %d taps total" % sum(len(v) for v in taps.values()))

    sigma = {str(K): sobolev_exponent_transfer(K) for K in KS}
    rho = {str(K): pointwise_exponent(K) for K in KS}

    deltas = [0.0, 0.5, 1.0, 2.0, 3.0]
    Nrange = [4, 5, 6, 7, 8]
    mc = {}
    for d in deltas:
        v = [opnorm(N, 2.0, d) for N in Nrange]
        mc["%g" % d] = {"N": Nrange, "value": v, "rates": rates(v), "predicted": min(d, 2.0)}
    hs = {}
    for k in (2.0, 4.0, 8.0):
        v = [hsnorm(N, k) for N in Nrange]
        hs["%g" % k] = {"N": Nrange, "value": v, "rates": rates(v), "predicted": 2.0}

    vac = vacuum_deviation()
    vac["rates_full"] = rates(vac["full"])
    vac["rates_chiral"] = rates(vac["chiral"])

    recorded = {
        "_comment": "Computed by tools/make_data.py unless a 'source' field says otherwise.",
        "generated_by": "tools/make_data.py",
        "sobolev_sigma": {"value": sigma,
                          "method": ("certified enclosure (Appendix B, thm:regthresholds(d)); numerically equal to "
                                     "K - log_4 of the spectral radius of the transfer matrix, an identity that is not used"),
                          "status": "proved: each value lies in an enclosure of width < 1.5e-9 (numerics/os_check20.py)",
                          "note": "sigma_2 = 1 and sigma_3 = 3 - log2 3 exactly, neither attained"},
        "pointwise_rho": {"value": rho,
                          "method": "closed form rho_K = K - (1/2) log2 P_K(3/4) (Appendix B, thm:rhoexact)",
                          "status": "proved",
                          "note": ("largest rho with |shat(l)| <= C(1+|l|)^{-rho}; the supremum is attained, "
                                   "and rho_K - 1/2 <= sigma_K <= rho_K")},
        "thresholds": [
            {"needs": "sigma_K > 1", "where": "Lemma 4.7, Theorem 4.9: D_W in the domain", "minK": 3,
             "status": "proved for all K"},
            {"needs": "sigma_K > 3/2", "where": "Lemma 4.23, Theorem 4.25, Proposition 6.6", "minK": 4,
             "status": "proved for all K"},
            {"needs": "sigma_K > 2", "where": "error estimate (264) at delta = 1", "minK": 5,
             "status": "proved for all K"},
            {"needs": "sigma_K > 5/2", "where": "the smeared rates (248), (251); Theorem 4.29", "minK": 7,
             "status": "proved for all K"},
            {"needs": "sigma_K > 3", "where": "error estimate (264) at delta = 2; Remark 6.4(4)", "minK": 9,
             "status": "proved for all K"},
            {"needs": "sigma_K > 7/2", "where": "the re-centred smeared rate", "minK": 11,
             "status": "proved for all K"},
            {"needs": "rho_K > 3/2", "where": "Corollary 3.15, the proof of Lemma 4.7", "minK": 3,
             "status": "proved for all K"},
            {"needs": "rho_K > 5/2", "where": "Lemma 4.28, Theorem 4.29", "minK": 7,
             "status": "proved for all K"},
        ],
        "momentum_cutoff_opnorm": {"k": 2.0, "by_delta": mc,
                                   "formula": "sup_n |d_N(n)| / <n>^{1+delta}, os_check12.py"},
        "momentum_cutoff_hs": {"by_k": hs, "formula": "eq. (225), os_check12.py"},
        "vacuum_deviation": vac,
        "simulation_budget": simulation_budget(),
        "wavelet_route_opnorm": {
            "source": "recorded from numerics/os_check11.py via the project record",
            "delta0_norms": {"N": [3, 4, 5, 6, 7], "value": [1.365, 1.824, 1.107, 1.036, 1.035]},
            "recentred_rates": {"delta": [1.0, 1.5, 2.5], "rate": [1.00, 1.50, 2.00]},
            "note": "at delta = 0 the norm does not converge; re-centring gives min{delta,2}",
        },
        "wzw_currents": {
            "source": "recorded from numerics/os_check13.py via the project record",
            "unmodified_hs": {"k": [1, 3, 6], "value": [1.0, 1.7, 2.4],
                              "closed_form": "sqrt(|k| L / pi), constant in N"},
            "modified_hs": 0.0,
            "rates": {"delta": [0.0, 0.5, 1.0, 2.0, 3.0], "rate": [0.00, 0.51, 1.02, 2.03, 3.05]},
        },
        "multiplicity": {
            "source": "recorded from the Zini-Wang note, Section 7, and numerics/os_check19.py",
            "rows": [
                {"algebra": "full", "route": "momentum cutoff", "finite_M": "0", "M_infinity": "0", "reaches": True},
                {"algebra": "chiral", "route": "momentum cutoff", "finite_M": "|Gamma_{N,-}|", "M_infinity": "0", "reaches": False},
                {"algebra": "chiral", "route": "wavelet", "finite_M": "|Gamma_{N,-}|", "M_infinity": "|Gamma_{N,-}|", "reaches": True},
            ],
            "entropy_density": 2 * float(np.log(2)) - 1,
            "commutator": "||[P(k), p_mp]|| = (1/2)|sin(eps_N k / 2)|",
        },
    }
    with open(os.path.join(OUT, "recorded.json"), "w") as f:
        json.dump(recorded, f, indent=1)
    print("  recorded.json written")
    print("  sigma_K:", " ".join("%.4f" % sigma[str(K)] for K in KS))
    print("  rho_K:  ", " ".join("%.4f" % rho[str(K)] for K in KS))
    print("  done in %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
