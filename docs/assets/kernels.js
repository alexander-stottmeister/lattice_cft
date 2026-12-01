/* Kernels of the lattice-CFT page: the same formulas the numerics use, in the browser.
 *
 * Conventions match the manuscript and numerics/: L = pi, eps_N = 2^-N pi,
 *   m0(xi)   = 2^-1/2 sum_n h_n e^{-i n xi}
 *   shat(xi) = prod_{j>=1} m0(2^-j xi), truncated adaptively
 * The filter taps come from data/filters.json, produced by tools/make_data.py, so the page
 * and the Python agree by construction rather than by transcription.
 */
export const PI = Math.PI;

/* --- complex helpers, kept minimal ------------------------------------------------- */
const cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const cabs = (a) => Math.hypot(a[0], a[1]);

export function m0(xi, h) {
  let re = 0, im = 0;
  for (let n = 0; n < h.length; n++) { const p = -n * xi; re += h[n] * Math.cos(p); im += h[n] * Math.sin(p); }
  const s = 1 / Math.SQRT2;
  return [re * s, im * s];
}

export function shat(xi, h, J) {
  if (J === undefined) J = Math.ceil(Math.log2(Math.max(Math.abs(xi), 1))) + 32;
  let acc = [1, 0];
  for (let j = 1; j <= J; j++) acc = cmul(acc, m0(xi * Math.pow(2, -j), h));
  return acc;
}
export const shatAbs = (xi, h, J) => cabs(shat(xi, h, J));

/* finite product, never formed as a quotient: this is the repair of Finding 1 */
export function prodM0(xi, h, jmin, jmax) {
  let acc = [1, 0];
  for (let j = jmin; j <= jmax; j++) acc = cmul(acc, m0(xi * Math.pow(2, -j), h));
  return acc;
}

export const centreOfMass = (h) => h.reduce((s, hn, n) => s + n * hn, 0) / Math.SQRT2;

/* --- momentum-cutoff operator norms, numerics/os_check12.py ------------------------ */
export function opnorm(N, k, delta, pad = 5) {
  const eps = Math.pow(2, -N) * PI, lim = PI / eps, c = Math.pow(Math.cos(0.25 * eps * k), 2);
  const M = Math.pow(2, N + pad);
  let best = 0;
  for (let i = -M; i < M; i++) {
    const n = i + 0.5;
    const chi = (Math.abs(n - k) < lim ? 1 : 0) * (Math.abs(n) < lim ? 1 : 0);
    const d = c * Math.sin(eps * (n - 0.5 * k)) / eps * chi - (n - 0.5 * k);
    const v = Math.abs(d) / Math.pow(1 + Math.abs(n), 1 + delta);
    if (v > best) best = v;
  }
  return best;
}

export function hsnorm(N, k) {
  const eps = Math.pow(2, -N) * PI, lim = PI / eps, c = Math.pow(Math.cos(0.25 * eps * k), 2);
  let s = 0;
  for (let i = -4 * Math.abs(k) - 4; i <= 4 * Math.abs(k) + 4; i++) {
    const n = i + 0.5;
    if (!(n > 0 && n - k < 0)) continue;
    const chi = (Math.abs(n - k) < lim ? 1 : 0) * (Math.abs(n) < lim ? 1 : 0);
    const d = c * Math.sin(eps * (n - 0.5 * k)) / eps * chi - (n - 0.5 * k);
    s += d * d;
  }
  return Math.sqrt(s);
}

/* --- vacuum symbol deviation, numerics/os_check14.py ------------------------------- */
export function vacuumDeviation(N, k) {
  const eps = Math.pow(2, -N) * PI;
  return { full: Math.abs(Math.sin(0.25 * eps * k)), chiral: Math.pow(Math.sin(0.25 * eps * k), 2) };
}

/* --- the certified simulation budget, v5 Proposition 6.3 and Remark 6.4 ------------------
 * Momentum-cutoff route, complex fermions, flow of the chiral conformal Hamiltonian (k = 0),
 * L = pi and eps_0 = L (L_0 = 1), so eps_N = 2^-N pi and the momenta are n = j (Ramond) or
 * j + 1/2 (Neveu-Schwarz), -L_M <= j < L_M, L_M = 2^M.  The bound of Proposition 6.3 is
 *   (1/4) d^2 eta_M(N) + (L/(6 pi)) d_B Theta_M T eps_N^2,     d = d_A + d_B,  |t| <= T,
 * with eta_M(N) the largest |sin(eps_N n/4)| (full algebra) or sin^2 (chiral subalgebra) over
 * Gamma_M, and Theta_M = ((2L_M)^-1 sum_{n in Gamma_M} |n|^6)^(1/2).  tools/make_data.py computes
 * the same quantities in Python (recorded.json, simulation_budget); tools/check_js.mjs compares. */
export function budgetMomenta(M, ramond) {
  const LM = Math.pow(2, M), out = [];
  for (let j = -LM; j < LM; j++) out.push(ramond ? j : j + 0.5);
  return out;
}
export function budgetTheta(M, ramond) {
  const ns = budgetMomenta(M, ramond);
  return Math.sqrt(ns.reduce((s, n) => s + Math.pow(Math.abs(n), 6), 0) / ns.length);
}
export function budgetEta(M, N, ramond, chiral) {
  const eps = Math.pow(2, -N) * PI;
  let best = 0;
  for (const n of budgetMomenta(M, ramond)) {
    const v = Math.abs(Math.sin(0.25 * eps * n));
    best = Math.max(best, chiral ? v * v : v);
  }
  return best;
}
export function budgetTerms(M, N, ramond, chiral, dA, dB, T) {
  const eps = Math.pow(2, -N) * PI, d = dA + dB;
  return { ground: 0.25 * d * d * budgetEta(M, N, ramond, chiral),
           dynamics: dB * budgetTheta(M, ramond) * T * eps * eps / 6 };
}
/* least N > M at which the bound is at most rho; the register then has 2^{N+2} qubits */
export function certifiedBudget(M, ramond, chiral, dA, dB, T, rho, Nmax = 200) {
  for (let N = M + 1; N <= Nmax; N++) {
    const b = budgetTerms(M, N, ramond, chiral, dA, dB, T);
    if (b.ground + b.dynamics <= rho) return { N, qubits: Math.pow(2, N + 2), ground: b.ground, dynamics: b.dynamics };
  }
  return null;
}

/* --- off-diagonal Hilbert-Schmidt norm of (lattice - continuum) current mode ------------------
 * Neveu-Schwarz sector, chirality +, momentum cutoff, L = pi: Gamma_N = {half-integers |n| < 2^N}.
 * The transported lattice shift maps e_n (n in Gamma_N) to e_{n+k}, wrapped into Gamma_N (cyclic,
 * eq. (284)) or deleted when n + k leaves Gamma_N (truncated, eq. (291)); it vanishes on n outside
 * Gamma_N.  The continuum shift maps e_n to e_{n+k}.  Counted by brute force: the squared norm is
 * the number of matrix entries of modulus one joining momenta of opposite sign. */
export function currentOffdiagHS(N, k, truncated) {
  const lim = Math.pow(2, N), span = lim + Math.abs(k) + 2;
  const entries = new Map();
  const add = (m, n, v) => { const key = m + '|' + n; entries.set(key, (entries.get(key) || 0) + v); };
  for (let i = -span; i < span; i++) {
    const n = i + 0.5;
    add(n + k, n, -1);                                   // minus the continuum shift
    if (Math.abs(n) < lim) {
      let m = n + k;
      if (Math.abs(m) >= lim) {
        if (truncated) continue;
        m = m >= lim ? m - 2 * lim : m + 2 * lim;        // cyclic wrap into Gamma_N
      }
      add(m, n, +1);
    }
  }
  let s = 0;
  for (const [key, v] of entries) {
    const [m, n] = key.split('|').map(Number);
    if (v !== 0 && Math.sign(m) !== Math.sign(n)) s += v * v;
  }
  return Math.sqrt(s);
}

/* --- Duhamel growth factor, v5 Lemma 4.12 ------------------------------------------ */
export function lambdaDuhamel(sigma, k, t, CL = 1) {
  if (k === 0) return Math.abs(t);
  const c = CL * sigma * Math.abs(k) * Math.pow(Math.hypot(1, k), sigma + 2);
  return (Math.exp(c * Math.abs(t)) - 1) / c;
}

/* --- analyticity radius, v5 Corollary 4.5 ------------------------------------------ */
export const radiusNew = (k) => 1 / Math.abs(k);
export const radiusOld = (k, m) => 1 / (2 * Math.abs(m) + Math.abs(k));

/* --- alias weights, v5 Lemma 3.18 -------------------------------------------------- */
export function aliasWeights(l, N, M, h, reach = 6) {
  /* w_M(k) over the aliasing class of l: |prod_{j=1..M} m0(eps_{N+j} k)|^2, which sums to 1 */
  const eps = Math.pow(2, -N) * PI, out = [];
  for (let i = -reach; i <= reach; i++) {
    const k = l + (2 * PI / eps) * i;
    let w;
    if (M === Infinity) w = Math.pow(shatAbs(eps * k, h), 2);
    else w = Math.pow(cabs(prodM0(eps * k, h, 1, M)), 2);
    out.push({ i, k, w });
  }
  return out;
}

/* --- rate fitting ------------------------------------------------------------------- */
export function fitRate(Ns, vals) {
  const n = Ns.length;
  const xs = Ns, ys = vals.map((v) => Math.log2(v));
  const mx = xs.reduce((a, b) => a + b, 0) / n, my = ys.reduce((a, b) => a + b, 0) / n;
  let num = 0, den = 0;
  for (let i = 0; i < n; i++) { num += (xs[i] - mx) * (ys[i] - my); den += (xs[i] - mx) ** 2; }
  return -num / den;
}

export const ENTROPY_DENSITY = 2 * Math.log(2) - 1;
export const commutatorNorm = (N, k) => 0.5 * Math.abs(Math.sin(0.5 * Math.pow(2, -N) * PI * k));
