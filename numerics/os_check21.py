"""
Part 21: the pointwise decay exponent of the Daubechies scaling functions, in closed form.

Appendix B of the manuscript (app:regularity), Theorem thm:rhoexact: for every K >= 1
    rho_K := sup{ rho >= 0 : sup_xi (1+|xi|)^rho |shat(xi)| < infinity }
           = rho_c(K) := K - (1/2) log2 P_K(3/4),
and the supremum is attained.  The upper bound comes from the invariant cycle {2pi/3, 4pi/3} of the
doubling map; the lower bound from the inequality of Cohen and Conze
    P_K(y) P_K(4y(1-y)) <= P_K(3/4)^2   for 3/4 <= y <= 1                                (CC)
(presented in Daubechies, Ten Lectures, Lemma 7.1.8).  The proof of (CC) is analytic except for
finitely many inequalities at K <= 12, which the book checks numerically.  This script decides each of
them in EXACT rational arithmetic, together with the polynomial identities the appendix uses, the
strict monotonicity of rho_c(K), and the pointwise thresholds  rho_K > theta  <=>  K >= K0(theta).

Conventions: P_K(y) = sum_{n<K} C(K-1+n, n) y^n,  |m0(xi)|^2 = cos^{2K}(xi/2) P_K(sin^2(xi/2)).
Every line marked EXACT is decided by integer / Fraction comparison.  Lines marked 'numerical'
(mpmath, 40 digits, or float) are display or corroboration only and enter no proof.

    python3 numerics/os_check21.py          (standard library + mpmath; about 10 s)

MIT License (see LICENSE-CODE).
"""
import sys
from fractions import Fraction as F
from math import comb

import mpmath as mp

mp.mp.dps = 40
KMAX_ID = 60          # range of the exact identity checks


def header():
    print("os_check21 | interpreter", sys.executable, "| Python", sys.version.split()[0],
          "| mpmath", mp.__version__)
    print("=" * 96)


# ---------------------------------------------------------------- polynomials (lists, low -> high)
def P(K):
    return [F(comb(K - 1 + n, n)) for n in range(K)]


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def pscale(a, c):
    return [c * x for x in a]


def pderiv(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


def peval(a, x):
    v = F(0)
    for c in reversed(a):
        v = v * x + c
    return v


def pcompose(a, b):
    """a(b(y))"""
    out, pw = [F(0)], [F(1)]
    for c in a:
        out = padd(out, pscale(pw, c))
        pw = pmul(pw, b)
    return out


def iszero(a):
    return all(x == 0 for x in a)


def monomial(k, c=F(1)):
    return [F(0)] * k + [F(c)]


ONE_MINUS_Y = [F(1), F(-1)]


def PK34(K):
    return peval(P(K), F(3, 4))


def rho_c(K):                       # numerical display
    v = PK34(K)
    return K - mp.log(mp.mpf(v.numerator) / v.denominator, 2) / 2


# ---------------------------------------------------------------- [21.1] identities
def check_identities():
    print("[21.1] EXACT polynomial identities, K = 1..%d" % KMAX_ID)
    ok = {"I1": True, "I2": True, "I3": True, "I4": True, "I5": True, "I6": True}
    for K in range(1, KMAX_ID + 1):
        PKp, PK1 = P(K), P(K + 1)
        # I1: (1-y) P_{K+1}(y) = P_K(y) + C(2K-1,K) y^K (1-2y)
        lhs = pmul(ONE_MINUS_Y, PK1)
        rhs = padd(PKp, pmul(monomial(K, comb(2 * K - 1, K)), [F(1), F(-2)]))
        ok["I1"] &= iszero(padd(lhs, pscale(rhs, -1)))
        # I2: (1-y) P_K'(y) = K [P_K(y) - P_K(1) y^{K-1}]
        lhs = pmul(ONE_MINUS_Y, pderiv(PKp))
        rhs = pscale(padd(PKp, monomial(K - 1, -peval(PKp, F(1)))), F(K))
        ok["I2"] &= iszero(padd(lhs, pscale(rhs, -1)))
        # I3: P_K(1/2) = 2^{K-1},  P_K(1) = C(2K-1, K-1)
        ok["I3"] &= peval(PKp, F(1, 2)) == 2 ** (K - 1) and peval(PKp, F(1)) == comb(2 * K - 1, K - 1)
        # I4: (1-y)^K P_K(y) + y^K P_K(1-y) = 1  (Bezout identity of the Daubechies polynomial)
        omyK = [F(1)]
        for _ in range(K):
            omyK = pmul(omyK, ONE_MINUS_Y)
        bez = padd(pmul(omyK, PKp), pmul(monomial(K), pcompose(PKp, ONE_MINUS_Y)))
        ok["I4"] &= bez[0] == 1 and iszero(bez[1:])
        # I5: P_{K+1}(3/4) = 4 P_K(3/4) - (3/4)^K C(2K,K)  (hence rho_c(K+1) > rho_c(K))
        ok["I5"] &= PK34(K + 1) == 4 * PK34(K) - F(3, 4) ** K * comb(2 * K, K) and PK34(K + 1) < 4 * PK34(K)
        # I6: 3^{K-1}/sqrt(K) <= P_K(3/4) <= 3^{K-1}   (squared form for the lower bound)
        v = PK34(K)
        ok["I6"] &= K * v * v >= F(9) ** (K - 1) and v <= F(3) ** (K - 1)
    names = {"I1": "(1-y)P_{K+1} = P_K + C(2K-1,K) y^K (1-2y)",
             "I2": "(1-y)P_K' = K[P_K - P_K(1) y^{K-1}]",
             "I3": "P_K(1/2) = 2^{K-1}, P_K(1) = C(2K-1,K-1)",
             "I4": "(1-y)^K P_K(y) + y^K P_K(1-y) = 1",
             "I5": "P_{K+1}(3/4) = 4P_K(3/4) - (3/4)^K C(2K,K) < 4P_K(3/4)",
             "I6": "3^{K-1}/sqrt K <= P_K(3/4) <= 3^{K-1}"}
    for k in ok:
        print("   %-3s %-56s %s" % (k, names[k], "holds" if ok[k] else "FAILS"))
    return all(ok.values())


# ---------------------------------------------------------------- [21.2] Cohen-Conze, exact
A_SPLIT = F(853, 1000)              # rational split point just below y0 = (2 + sqrt 2)/4


def f_CC(K, y):
    p = P(K)
    return peval(p, y) * peval(p, 4 * y * (1 - y))


def bb_upper(K, u, v):
    """upper bound of f on [u, v] subset [1/2, 1]: P increasing, 4y(1-y) decreasing there."""
    p = P(K)
    return peval(p, v) * peval(p, 4 * u * (1 - u))


def branch_and_bound(K, lo, hi, target, maxdepth=40):
    stack, boxes = [(lo, hi, 0)], 0
    while stack:
        u, v, d = stack.pop()
        boxes += 1
        if bb_upper(K, u, v) <= target:
            continue
        if d >= maxdepth:
            return False, boxes
        m = (u + v) / 2
        stack += [(u, m, d + 1), (m, v, d + 1)]
    return True, boxes


def check_cohen_conze():
    print("[21.2] EXACT: the inequality (CC) of Cohen and Conze on [5/6, 1] for K <= 12")
    a = A_SPLIT
    pre = [("a = 853/1000 < y0 = (2+sqrt2)/4, i.e. 0 < 4a-2 and (4a-2)^2 < 2", 0 < 4 * a - 2 and (4 * a - 2) ** 2 < 2),
           ("5/6 < a", F(5, 6) < a),
           ("4a(1-a) >= 1/2  (so 4y(1-y) >= 1/2 on [5/6, a])", 4 * a * (1 - a) >= F(1, 2))]
    for txt, b in pre:
        print("   %-66s %s" % (txt, "yes" if b else "NO"))
    allok = all(b for _, b in pre)
    print("   K  step (5): (20/9)^{K-1} P_K(5/6) <= P_K(3/4)^2   step (6): P_K(a)(2a-1)^{-2K} <= P_K(3/4)^2")
    for K in range(1, 13):
        t = PK34(K) ** 2
        s5 = F(20, 9) ** (K - 1) * peval(P(K), F(5, 6))
        ok5 = s5 <= t
        if K >= 5:
            s6 = peval(P(K), a) / (2 * a - 1) ** (2 * K)
            ok6 = s6 <= t
            w6 = "%s  (ratio %s)" % ("holds" if ok6 else "FAILS", mp.nstr(mp.mpf(s6.numerator) / s6.denominator / (mp.mpf(t.numerator) / t.denominator), 6))
        elif K == 1:
            ok6, w6 = True, "K = 1: P_1 = 1, (CC) is the identity 1 <= 1"
        else:
            ok6, nb = branch_and_bound(K, a, F(1), t)
            w6 = "branch and bound on [a,1]: %s (%d boxes)" % ("holds" if ok6 else "FAILS", nb)
        allok &= ok5 and ok6
        print("   %2d %-8s (ratio %s)    %s" % (K, "holds" if ok5 else "FAILS",
              mp.nstr(mp.mpf(s5.numerator) / s5.denominator / (mp.mpf(t.numerator) / t.denominator), 6), w6))
    # step (4), K >= 13:  (5/6)^{K-1} <= 4/(9 sqrt K)  <=>  81 K (5/6)^{2(K-1)} <= 16
    seq = lambda K: 81 * K * F(5, 6) ** (2 * (K - 1))
    ok13 = seq(13) <= 16
    okdec = all(seq(K + 1) < seq(K) for K in range(3, 400))      # also proved: ratio (25/36)(K+1)/K < 1 for K >= 3
    print("   step (4): 81*13*(5/6)^24 <= 16: %s; the sequence 81K(5/6)^{2(K-1)} decreases for K >= 3 "
          "(checked to K = 400; ratio (25/36)(K+1)/K <= 25/27 < 1): %s" % ("yes" if ok13 else "NO", "yes" if okdec else "NO"))
    print("   (at K = 12 step (4) fails: 81*12*(5/6)^22 = %s > 16, which is why K <= 12 is checked above)"
          % mp.nstr(mp.mpf(seq(12).numerator) / seq(12).denominator, 6))
    return allok and ok13 and okdec


def corroborate_cc():
    print("[21.3] numerical corroboration of (CC): max over 4001 points of [3/4,1] of f(y)/P_K(3/4)^2, K = 1..40")
    line = []
    for K in range(1, 41):
        p = [float(c) for c in P(K)]
        t = float(PK34(K)) ** 2
        best = 0.0
        for i in range(4001):
            y = 0.75 + 0.25 * i / 4000
            fy = sum(c * y ** n for n, c in enumerate(p)) * sum(c * (4 * y * (1 - y)) ** n for n, c in enumerate(p))
            best = max(best, fy / t)
        line.append("%d:%.6f" % (K, best))
    for i in range(0, 40, 10):
        print("   " + "  ".join(line[i:i + 10]))


# ---------------------------------------------------------------- [21.4] values and thresholds
def rho_greater(K, theta):
    """EXACT decision of rho_c(K) > theta, theta = p/q rational:  P_K(3/4)^q < 2^{2(Kq - p)}."""
    th = F(theta)
    p, q = th.numerator, th.denominator
    return PK34(K) ** q < F(2) ** (2 * (K * q - p))


def threshold(theta_of_K, name, Kmax=80):
    """least K0 with rho_c(K) > theta(K); verifies rho_c(K) <= theta(K) for all K < K0 (exact)."""
    K0 = None
    for K in range(1, Kmax + 1):
        th = theta_of_K(K)
        if th is None:
            continue
        if rho_greater(K, th):
            K0 = K
            break
    below = all(not rho_greater(K, theta_of_K(K)) for K in range(1, K0) if theta_of_K(K) is not None)
    return K0, below


def values_and_thresholds():
    print("[21.4] rho_K = rho_c(K) = K - (1/2) log2 P_K(3/4): exact P_K(3/4), 12-digit display (numerical)")
    for K in range(1, 41):
        v = PK34(K)
        s = str(v) if K <= 16 else "%d-digit numerator" % len(str(v.numerator))
        print("   K=%2d  P_K(3/4) = %-28s rho_c = %s" % (K, s, mp.nstr(rho_c(K), 12)))
    print("[21.5] EXACT pointwise thresholds rho_K > theta  <=>  K >= K0 (rho_c strictly increasing by [21.1] I5)")
    rows = [("1/2", lambda K: F(1, 2), ""),
            ("1", lambda K: F(1), ""),
            ("3/2", lambda K: F(3, 2), "Cor 3.15, Lemma 4.7 proof, (267)-(268), Thm 6.1 wavelet route, Prop 6.6 proof"),
            ("2", lambda K: F(2), "Lemma 4.23 as printed"),
            ("5/2", lambda K: F(5, 2), "Lemma 4.28 with m = 3/2, Thm 4.29"),
            ("5K/(2K-3)", lambda K: F(5 * K, 2 * K - 3) if 2 * K - 3 > 0 else None, "Thm 4.29 as printed: exists beta with K beta > 3/2"),
            ("5K/(2K-5)", lambda K: F(5 * K, 2 * K - 5) if 2 * K - 5 > 0 else None, "Thm 4.29 as printed, rate: K beta >= 5/2"),
            ("3", lambda K: F(3), "Remark 4.24: necessary for the re-centred rate 2"),
            ("7/2", lambda K: F(7, 2), ""),
            ("4", lambda K: F(4), ""),
            ("9/2", lambda K: F(9, 2), ""),
            ("5", lambda K: F(5), "Remark 4.13 as printed, delta -> 0+"),
            ("6", lambda K: F(6), "Remark 4.13 as printed, delta = 1"),
            ("7", lambda K: F(7), "Remark 4.13 as printed, delta = 2")]
    allok = True
    for name, th, where in rows:
        K0, below = threshold(th, name)
        allok &= below and K0 is not None
        print("   rho_K > %-9s <=>  K >= %2d   (rho_c(%d) = %s, rho_c(%d) = %s; all K < K0 below: %s)  %s"
              % (name, K0, K0, mp.nstr(rho_c(K0), 6), K0 - 1, mp.nstr(rho_c(K0 - 1), 6) if K0 > 1 else "-",
                 "yes" if below else "NO", where))
    # for the decreasing thresholds also confirm monotone direction beyond K0 (exact, to K = 80)
    for name, th in (("5K/(2K-3)", lambda K: F(5 * K, 2 * K - 3)), ("5K/(2K-5)", lambda K: F(5 * K, 2 * K - 5))):
        K0, _ = threshold(lambda K: th(K) if 2 * K - (3 if '3' in name else 5) > 0 else None, name)
        ok = all(rho_greater(K, th(K)) for K in range(K0, 81))
        allok &= ok
        print("   rho_K > %s holds for every K0 <= K <= 80 (exact): %s  (and for all K, since rho_c increases "
              "and the threshold decreases)" % (name, "yes" if ok else "NO"))
    return allok


def rounding_rho():
    """interval arithmetic (outward rounding): the 4-decimal rounding of rho_c(K), K <= 16, is unambiguous."""
    from mpmath import iv
    iv.dps = 30
    print("[21.7] rho_c(K) to four decimals, certified by interval arithmetic (the enclosure rounds uniquely)")
    ok, out = True, []
    for K in range(1, 17):
        v = PK34(K)
        x = K - iv.log(iv.mpf(v.numerator) / iv.mpf(v.denominator)) / (2 * iv.log(2))
        lo, hi = mp.mpf(x._mpi_[0]), mp.mpf(x._mpi_[1])
        a, b = "%.4f" % float(mp.nstr(lo, 25)), "%.4f" % float(mp.nstr(hi, 25))
        ok &= a == b
        out.append("K=%d:%s" % (K, a if a == b else "AMBIGUOUS"))
    print("   " + " ".join(out))
    return ok


def explicit_j():
    print("[21.6] explicit j with K - cK_j > theta, from cK_j <= ((j-1) log2 q + log2 q_1)/j, q^2 = P_K(3/4), "
          "q_1^2 = P_K(1) (numerical display)")
    for K, th in ((3, F(3, 2)), (4, F(3, 2)), (5, F(3, 2)), (7, F(5, 2)), (9, F(3)), (11, F(7, 2))):
        gap = rho_c(K) - mp.mpf(th.numerator) / th.denominator
        lr = mp.log(mp.mpf(comb(2 * K - 1, K)) / (mp.mpf(PK34(K).numerator) / PK34(K).denominator), 2) / 2
        j = int(mp.floor(lr / gap)) + 1
        print("   K=%2d theta=%-4s rho_c - theta = %s, log2(q_1/q) = %s  ->  any j >= %d" %
              (K, th, mp.nstr(gap, 5), mp.nstr(lr, 5), j))


if __name__ == "__main__":
    header()
    a = check_identities()
    b = check_cohen_conze()
    corroborate_cc()
    c = values_and_thresholds()
    c = rounding_rho() and c
    explicit_j()
    print("=" * 96)
    print("EXACT checks:", "ALL PASS" if (a and b and c) else "FAILURE")
    sys.exit(0 if (a and b and c) else 1)
