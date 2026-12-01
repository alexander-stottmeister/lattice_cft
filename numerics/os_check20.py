"""
Part 20: the Sobolev exponents sigma_K of the Daubechies scaling functions, certified.

Appendix B of the manuscript (app:regularity).  With Pw(xi) := P_K(sin^2(xi/2)) = sum_n c_n e^{i n xi}
the transfer operator  (T f)(xi) = Pw(xi/2) f(xi/2) + Pw(xi/2 + pi) f(xi/2 + pi)  maps the even
trigonometric polynomials of degree <= K-1 into themselves; in the coordinates (g_0, ..., g_{K-1}) of
g(xi) = g_0 + 2 sum_{n>=1} g_n cos(n xi) its matrix has the rational entries
    T_{kn} = 2 sum_{m = +-n} c_{2k-m}.
Proposition prop:transferbounds of the appendix turns three kinds of exact data into statements about
sigma_K = sup{sigma : s in H^sigma}:
  (a) ||T^{n0}||_1 < 4^{n0 (K - theta)}  (induced l^1 norm of the Fourier coefficients)   =>  sigma_K > theta;
  (b) g >= g_min > 0 and T g <= r g pointwise                                            =>  sigma_K >= K - log4 r;
  (c) g >= 0, g != 0 and T g >= mu g pointwise                                           =>  s not in H^{K - log4 mu}.
Together with the closed form rho_K = rho_c(K) of Part 21 and rho_c(K) - 1/2 <= sigma_K <= rho_c(K)
this decides every Sobolev threshold the manuscript uses, for ALL K >= 1:
  [20.1] exact transfer data for K = 1, 2, 3: sigma_1 = 1/2, sigma_2 = 1, sigma_3 = 3 - log2 3 (none attained);
  [20.2] the conjugation identity T_0(s_K g) = 4^{-K} s_K T g (exact, as Laurent polynomials);
  [20.3] the threshold decisions sigma_K > theta <=> K >= K0(theta), certificates of kind (a) in the gap band;
  [20.4] certified enclosures of sigma_K, K <= 16, by (b) and (c) with exact positivity certificates;
  [20.5] the corrected table and the old ones.

Every line marked EXACT is decided by integer / Fraction comparison; enclosures are printed with
mpmath interval arithmetic (outward rounding).  Floating point (mpmath, 60 digits) is used only to
FIND candidate certificates g, r, mu, which are then rounded to rationals and checked exactly.

    python3 numerics/os_check20.py          (standard library + mpmath; about one minute)

MIT License (see LICENSE-CODE).
"""
import sys
from fractions import Fraction as F
from math import comb

import mpmath as mp
from mpmath import iv

mp.mp.dps = 60
iv.dps = 30
KENC = 16             # enclosures for K = 1..KENC
KDEC = 40             # threshold decisions listed for K = 1..KDEC (beyond: rho_c(K) - 1/2 > theta, monotone)


def header():
    print("os_check20 | interpreter", sys.executable, "| Python", sys.version.split()[0],
          "| mpmath", mp.__version__)
    print("=" * 100)


# ------------------------------------------------------------------ Laurent polynomials, transfer matrix
def lmul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return {k: v for k, v in out.items() if v != 0}


SIN2 = {0: F(1, 2), 1: F(-1, 4), -1: F(-1, 4)}       # sin^2(xi/2)
COS2 = {0: F(1, 2), 1: F(1, 4), -1: F(1, 4)}         # cos^2(xi/2)


def lpow(a, n):
    out = {0: F(1)}
    for _ in range(n):
        out = lmul(out, a)
    return out


def Pw(K):
    out, pw = {}, {0: F(1)}
    for n in range(K):
        if n:
            pw = lmul(pw, SIN2)
        for k, v in pw.items():
            out[k] = out.get(k, F(0)) + comb(K - 1 + n, n) * v
    return {k: v for k, v in out.items() if v != 0}


def transfer_laurent(c, f):
    """(T f)_k = 2 sum_n c_{2k-n} f_n  for Laurent dicts c (the weight) and f."""
    ks = {(m + n) // 2 for m in c for n in f if (m + n) % 2 == 0}
    out = {}
    for k in ks:
        s = sum(c.get(2 * k - n, F(0)) * fn for n, fn in f.items())
        if s != 0:
            out[k] = 2 * s
    return out


def even_transfer(K):
    c = Pw(K)
    R = [[F(0)] * K for _ in range(K)]
    for k in range(K):
        for n in range(-(K - 1), K):
            R[k][abs(n)] += 2 * c.get(2 * k - n, F(0))
    # invariance: T maps the span of cos(n xi), n < K, into itself
    for n in range(K):
        e = {n: F(1), -n: F(1)} if n else {0: F(1)}
        img = transfer_laurent(c, e)
        assert all(abs(k) < K for k in img), "invariance fails"
    return R


def matvec(R, g):
    return [sum(R[k][n] * g[n] for n in range(len(g))) for k in range(len(R))]


# ------------------------------------------------------------------ polynomials in x = cos(xi)
def cheb(K):
    T = [[F(1)], [F(0), F(1)]]
    for n in range(2, K):
        a = [F(0)] + [2 * c for c in T[n - 1]]
        b = T[n - 2] + [F(0)] * (len(a) - len(T[n - 2]))
        T.append([x - y for x, y in zip(a, b)])
    return T[:max(K, 1)]


def to_x(g):
    """g_0 + 2 sum g_n cos(n xi)  ->  polynomial in x = cos(xi) (low -> high)."""
    K = len(g)
    Tn = cheb(K)
    out = [F(0)] * K
    for n, gn in enumerate(g):
        w = gn if n == 0 else 2 * gn
        for i, c in enumerate(Tn[n]):
            out[i] += w * c
    return out


def taylor(p, c):
    """coefficients of p(c + t)"""
    d = len(p)
    out = [F(0)] * d
    for k in range(d):
        s, ck = F(0), F(1)
        for i in range(k, d):
            s += p[i] * comb(i, k) * (c ** (i - k))
        out[k] = s
    return out


def certify_positive(p, lo=F(-1), hi=F(1), maxdepth=60):
    """EXACT: p > 0 on [lo, hi]?  Taylor lower bound a0 - sum |a_k| h^k on bisected boxes."""
    stack, boxes = [(lo, hi, 0)], 0
    while stack:
        u, v, d = stack.pop()
        boxes += 1
        c, h = (u + v) / 2, (v - u) / 2
        a = taylor(p, c)
        lower = a[0] - sum(abs(a[k]) * h ** k for k in range(1, len(a)))
        if lower > 0:
            continue
        if a[0] <= 0 or d >= maxdepth:
            return False, boxes
        stack += [(u, c, d + 1), (c, v, d + 1)]
    return True, boxes


# ------------------------------------------------------------------ P_K(3/4) and rho_c (exact decisions)
def PK34(K):
    return sum(F(comb(K - 1 + n, n)) * F(3, 4) ** n for n in range(K))


def rho_c_greater(K, theta):
    """EXACT: rho_c(K) > theta  <=>  P_K(3/4) < 4^{K - theta}; theta = p/q."""
    th = F(theta)
    return PK34(K) ** th.denominator < F(2) ** (2 * (K * th.denominator - th.numerator))


def rho_c_num(K):
    v = PK34(K)
    return K - mp.log(mp.mpf(v.numerator) / v.denominator, 2) / 2


# ------------------------------------------------------------------ [20.1] exact cases
def exact_cases():
    print("[20.1] EXACT transfer data for K = 1, 2, 3 (Proposition prop:transferbounds (b),(c) with r = mu = lambda)")
    data = {1: ([F(1)], F(2)), 2: ([F(1), F(0)], F(4)), 3: ([F(18), F(1), F(0)], F(9))}
    ok = True
    for K, (g, lam) in data.items():
        R = even_transfer(K)
        Tg = matvec(R, g)
        eig = all(Tg[i] == lam * g[i] for i in range(K))
        G = to_x(g)
        pos, nb = certify_positive(G)
        # characteristic polynomial roots, exactly (K <= 3): det(R - x I) at the claimed roots
        def det(M):
            n = len(M)
            if n == 1:
                return M[0][0]
            if n == 2:
                return M[0][0] * M[1][1] - M[0][1] * M[1][0]
            return sum((-1) ** j * M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]]) for j in range(n))
        roots = {1: [F(2)], 2: [F(4), F(-1)], 3: [F(9), F(-4), F(3, 4)]}[K]
        dz = all(det([[R[i][j] - (x if i == j else 0) for j in range(K)] for i in range(K)]) == 0 for x in roots)
        tr = sum(R[i][i] for i in range(K)) == sum(roots)           # the roots are all of them (K distinct, trace)
        ok &= eig and pos and dz and tr
        print("   K=%d  T = %s" % (K, [[str(x) for x in row] for row in R]))
        print("        spectrum %s (EXACT: det(T - x) = 0 at each, trace = sum): %s;  g = %s,  T g = %s g: %s;  g > 0 on R: %s"
              % ([str(x) for x in roots], "yes" if (dz and tr) else "NO",
                 " + ".join(("%s" % g[0],) + tuple("%s cos(%d xi)" % (2 * g[n], n) for n in range(1, K) if g[n])),
                 lam, "yes" if eig else "NO", "yes" if pos else "NO"))
    # sigma_3 = 3 - log2 3 lies strictly between 1 and 3/2:  log2 3 < 2 (3 < 4) and log2 3 > 3/2 (9 > 8)
    s3_gt_1 = F(3) < F(4)               # 3 - log2 3 > 1  <=>  log2 3 < 2  <=>  3 < 4
    s3_lt_32 = F(3) ** 2 > F(2) ** 3     # 3 - log2 3 < 3/2  <=>  log2 3 > 3/2  <=>  9 > 8
    ok &= s3_gt_1 and s3_lt_32
    print("   => sigma_1 = 1/2, sigma_2 = 1, sigma_3 = 3 - log2 3 = %s, none attained; 1 < sigma_3 < 3/2 (EXACT: 3 < 4, 9 > 8): %s"
          % (mp.nstr(3 - mp.log(3, 2), 15), "yes" if (s3_gt_1 and s3_lt_32) else "NO"))
    # c_v of the old route, for comparison with the record: (1/2pi) int sin^{2K}(xi/2) g = sum_n (s_K)_n g_{-n}
    for K, (g, lam) in data.items():
        sK = lpow(SIN2, K)
        gl = {0: g[0], **{n: g[n] for n in range(1, K) if g[n]}, **{-n: g[n] for n in range(1, K) if g[n]}}
        cv = sum(sK.get(n, F(0)) * gl.get(-n, F(0)) for n in sK)
        print("   K=%d  (1/2pi) int sin^{2K}(xi/2) g(xi) dxi = %s  (> 0)" % (K, cv))
    return ok


# ------------------------------------------------------------------ [20.2] conjugation identity
def conjugation_identity():
    print("[20.2] EXACT: T_0(s_K g) = 4^{-K} s_K (T g), s_K = sin^{2K}(xi/2), T_0 the transfer operator of |m0|^2,"
          " for g = cos(n xi), n < K, K = 1..16")
    ok = True
    for K in range(1, 17):
        c = Pw(K)
        m0sq = lmul(lpow(COS2, K), c)
        sK = lpow(SIN2, K)
        for n in range(K):
            g = {n: F(1), -n: F(1)} if n else {0: F(1)}
            lhs = transfer_laurent(m0sq, lmul(sK, g))
            rhs = {k: v / F(4) ** K for k, v in lmul(sK, transfer_laurent(c, g)).items()}
            ok &= all(lhs.get(k, F(0)) == rhs.get(k, F(0)) for k in set(lhs) | set(rhs))
    print("   holds: %s" % ("yes" if ok else "NO"))
    return ok


# ------------------------------------------------------------------ [20.3] thresholds
def l1_certificate(K, theta, pmax=10):
    """(a): smallest p <= pmax with ||T^{2^p}||_1 < 4^{2^p (K - theta)}, EXACT (integers)."""
    R = even_transfer(K)
    den = 1
    for row in R:
        for x in row:
            den = den * x.denominator // __import__("math").gcd(den, x.denominator)
    A = [[int(x * den) for x in row] for row in R]
    M = A
    for p in range(0, pmax + 1):
        n0 = 2 ** p
        if p:
            M = [[sum(M[i][k] * M[k][j] for k in range(K)) for j in range(K)] for i in range(K)]
        e2 = 2 * n0 * (K - F(theta))
        if e2.denominator != 1:
            continue
        # induced norm of the full l^1 coefficient norm |g_0| + 2 sum_{n>=1} |g_n|
        worst = max(F(abs(M[0][j]) + 2 * sum(abs(M[k][j]) for k in range(1, K)), (1 if j == 0 else 2)) for j in range(K))
        if worst < F(den) ** n0 * F(2) ** int(e2):
            return n0, K - mp.log(mp.mpf(worst.numerator) / worst.denominator / mp.mpf(den) ** n0) / (n0 * mp.log(4))
    return None, None


def sigma3_greater(theta):
    """EXACT: 3 - log2 3 > theta  <=>  2^{3 - theta} > 3  <=>  2^{3q - p} > 3^q."""
    th = F(theta)
    return F(2) ** (3 * th.denominator - th.numerator) > F(3) ** th.denominator


def thresholds():
    print("[20.3] EXACT threshold decisions  sigma_K > theta  for K = 1..%d (beyond: rho_c(K) - 1/2 > theta)" % KDEC)
    print("       rule: K <= 3 exact values [20.1]; rho_c(K) <= theta => sigma_K <= theta (prop:cycle);")
    print("             rho_c(K) > theta + 1/2 => sigma_K > theta (thm:rhoexact, lem:shatdecay); otherwise certificate (a)")
    thetas = [F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(3), F(7, 2), F(4), F(9, 2), F(5)]
    allok, table = True, {}
    for th in thetas:
        dec, how = [], []
        for K in range(1, KDEC + 1):
            if K <= 3:
                v = {1: F(1, 2) > th, 2: F(1) > th, 3: sigma3_greater(th)}[K]
                dec.append(v); how.append("exact")
            elif not rho_c_greater(K, th):
                dec.append(False); how.append("cycle")
            elif rho_c_greater(K, th + F(1, 2)):
                dec.append(True); how.append("rho-1/2")
            else:
                n0, lb = l1_certificate(K, th)
                if n0 is None:
                    dec.append(None); how.append("UNDECIDED")
                else:
                    dec.append(True); how.append("l1 n0=%d (>= %s)" % (n0, mp.nstr(lb, 7)))
        K0 = next(K for K in range(1, KDEC + 1) if dec[K - 1] is True)
        mono = all(d is False for d in dec[:K0 - 1]) and all(d is True for d in dec[K0 - 1:])
        tail = rho_c_greater(KDEC, th + F(1, 2))
        allok &= mono and tail
        table[th] = K0
        band = ["K=%d %s" % (K, how[K - 1]) for K in range(1, KDEC + 1) if how[K - 1] not in ("cycle", "rho-1/2")]
        print("   sigma_K > %-4s <=> K >= %2d   monotone on 1..%d: %s; rho_c(%d) > theta + 1/2: %s;  decided by: %s"
              % (th, K0, KDEC, "yes" if mono else "NO", KDEC, "yes" if tail else "NO", "; ".join(band)))
    # independent route for theta <= 7/2 (Remark rem:regcertificates): certificates (a) for every
    # K0(theta) <= K <= 16, and the tail 1/2 + (K-1)((3/4)log2 3 - 1) > 7/2 for K >= 17, i.e.
    # 3^{3(K-1)} > 2^{4(K-1) + 12}, exact at K = 17 and inherited by K + 1 since 3^3 > 2^4.
    print("   independent route (no thm:rhoexact) for theta <= 7/2: certificates (a) for K0 <= K <= 16:")
    for th in [F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(3), F(7, 2)]:
        row, ok_row = [], True
        for K in range(max(table[th], 4), 17):
            n0, lb = l1_certificate(K, th)
            ok_row &= n0 is not None
            row.append("K=%d:%s" % (K, n0 if n0 else "NONE"))
        allok &= ok_row
        print("     theta=%-4s %s  -> %s" % (th, " ".join(row), "all certified" if ok_row else "MISSING"))
    tail = F(3) ** (3 * 16) > F(2) ** (4 * 16 + 12) and F(3) ** 3 > F(2) ** 4
    allok &= tail
    print("   tail: 3^48 > 2^76 (K = 17) and 3^3 > 2^4: %s, so 1/2 + (K-1)((3/4)log2 3 - 1) > 7/2 for all K >= 17"
          % ("yes" if tail else "NO"))
    return allok, table


# ------------------------------------------------------------------ [20.4] enclosures
def rat(x, bits, up):
    """rational with denominator 2^bits rounding x up or down (x an mpf)."""
    s = x * mp.mpf(2) ** bits
    n = int(mp.ceil(s)) if up else int(mp.floor(s))
    return F(n, 2 ** bits)


def enclosure(K):
    R = even_transfer(K)
    if K <= 3:
        g, lam = {1: ([F(1)], F(2)), 2: ([F(1), F(0)], F(4)), 3: ([F(18), F(1), F(0)], F(9))}[K]
        r = mu = lam
    else:
        M = mp.matrix([[mp.mpf(x.numerator) / x.denominator for x in row] for row in R])
        E, V = mp.eig(M)
        i = max(range(K), key=lambda j: abs(E[j]))
        lamf = mp.re(E[i])
        v = [mp.re(V[r_, i]) / mp.re(V[0, i]) for r_ in range(K)]
        g = [rat(x, 64, up=False) for x in v]
        r = rat(lamf * (1 + mp.mpf(10) ** -9), 80, up=True)
        mu = rat(lamf * (1 - mp.mpf(10) ** -9), 80, up=False)
    Tg = matvec(R, g)
    G, H = to_x(g), to_x(Tg)
    pos, b1 = certify_positive(G)
    sup_ok, b2 = certify_positive([r * a - b for a, b in zip(G, H)]) if r != mu else (all(t == r * x for t, x in zip(Tg, g)), 0)
    sub_ok, b3 = certify_positive([b - mu * a for a, b in zip(G, H)]) if r != mu else (sup_ok, 0)
    ok = pos and sup_ok and sub_ok and (r == mu or r / mu < 1 + F(201, 10 ** 11))   # implies log4(r/mu) < 1.5e-9
    lo = K - iv.log(iv.mpf(r.numerator) / iv.mpf(r.denominator)) / iv.log(4)
    hi = K - iv.log(iv.mpf(mu.numerator) / iv.mpf(mu.denominator)) / iv.log(4)
    # outward: the lower endpoint of the interval enclosing K - log4 r, the upper one of K - log4 mu
    return ok, mp.mpf(lo._mpi_[0]), mp.mpf(hi._mpi_[1]), (b1, b2, b3)


def enclosures():
    print("[20.4] certified enclosures of sigma_K (EXACT certificates (b), (c); bounds by interval arithmetic;"
          " checked: r/mu < 1 + 2.01e-9 exactly, hence width < 1.5e-9)")
    out, allok = {}, True
    for K in range(1, KENC + 1):
        ok, lo, hi, boxes = enclosure(K)
        allok &= ok and (hi - lo < mp.mpf('1.5e-9'))
        out[K] = (lo, hi)
        print("   K=%2d  g > 0, Tg <= r g, Tg >= mu g: %s (boxes %s)   %s <= sigma_K <= %s   width %s   rho_c - sigma_K <= %s"
              % (K, "yes" if ok else "NO", boxes, mp.nstr(lo, 13), mp.nstr(hi, 13), mp.nstr(hi - lo, 3),
                 mp.nstr(rho_c_num(K) - lo, 4)))
    return allok, out


# ------------------------------------------------------------------ [20.5] tables
OLD_REMARK_SIGMA = {2: "1.000", 3: "1.415", 4: "1.776", 5: "2.098", 6: "2.390", 7: "2.661", 8: "2.917",
                    9: "3.165", 10: "3.406", 11: "3.641"}
OLD_REMARK_RHO = {2: "1.336", 3: "1.634", 4: "1.910", 5: "2.174", 6: "2.431", 7: "2.681", 8: "2.927",
                  9: "3.170", 10: "3.409", 11: "3.646"}
OLD_RECORDED_SIGMA = {2: 1.0018116769390581, 3: 1.416041062474581, 4: 1.7762404420588591, 5: 2.0976293223828266,
                      6: 2.3894430275434955, 7: 2.659756390409052, 8: 2.9155244558704245, 9: 3.161829882558419,
                      10: 3.4019338238025685, 11: 3.6353590206847195, 12: 3.8653592637862717}


def tables(enc):
    print("[20.5] the corrected table (4 decimals; the rounding of each enclosure is unambiguous) and the old ones")
    print("       a 3-decimal entry v of the old tables is 'correct' iff the true value lies in [v - 0.0005, v + 0.0005];")
    print("       a 'rho (measured)' entry is 'impossible' iff v - 0.0005 > rho_c(K) = rho_K (EXACT comparisons)")
    allok, bad_sigma, bad_rho = True, [], []
    print("    K  sigma_K    rho_K=rho_c(K) | Rem.3.13 sigma (3rd decimal)  recorded.json sigma  | Rem.3.13 rho (measured)")
    for K in range(2, KENC + 1):
        lo, hi = enc[K]
        r4lo = "%.4f" % float(mp.nstr(lo, 20))
        r4hi = "%.4f" % float(mp.nstr(hi, 20))
        unamb = r4lo == r4hi
        allok &= unamb
        rc4 = "%.4f" % float(mp.nstr(rho_c_num(K), 20))
        olds = OLD_REMARK_SIGMA.get(K)
        if olds:
            v = mp.mpf(olds)
            ok3 = (v - mp.mpf("0.0005") <= lo) and (hi <= v + mp.mpf("0.0005"))
            s_flag = "%s %s (%+.4f)" % (olds, "correct" if ok3 else "WRONG  ", float(v - (lo + hi) / 2))
            if not ok3:
                bad_sigma.append(K)
        else:
            s_flag = "-"
        oldr = OLD_REMARK_RHO.get(K)
        if oldr:
            q = F(oldr) - F(1, 2000)
            impossible = not rho_c_greater(K, q)          # rho_c(K) <= v - 0.0005
            r_flag = "%s %s" % (oldr, "IMPOSSIBLE (exceeds rho_K by more than rounding)" if impossible else "consistent")
            if impossible:
                bad_rho.append(K)
        else:
            r_flag = "-"
        rec = ("%.4f" % OLD_RECORDED_SIGMA[K]) if K in OLD_RECORDED_SIGMA else "-"
        print("   %2d  %-9s%s %-14s | %-29s %-19s | %s" % (K, r4lo, "" if unamb else "?", rc4, s_flag, rec, r_flag))
    print("   Rem. 3.13 sigma row wrong in the third decimal at K =", bad_sigma,
          "; 'rho (measured)' impossible at K =", bad_rho)
    return allok


if __name__ == "__main__":
    header()
    a = exact_cases()
    b = conjugation_identity()
    c, tab = thresholds()
    d, enc = enclosures()
    e = tables(enc)
    print("=" * 100)
    print("summary of thresholds (sigma_K > theta <=> K >= K0):", ", ".join("%s: %d" % (t, k) for t, k in tab.items()))
    allok = a and b and c and d and e
    print("EXACT checks:", "ALL PASS" if allok else "FAILURE")
    sys.exit(0 if allok else 1)
