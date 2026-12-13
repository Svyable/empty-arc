#!/usr/bin/env python3
"""Controls for the Singer empty-arc / Bonferroni packet.

Exact integer/rational computations only.  Singer set S = {i mod M :
Tr(g^i) = 0} in GF(p^3), M = p^2+p+1, built by the order-3 linear
recurrence of u_i = Tr(g^i).  Checks:
  * |S| = p+1 and S is a perfect difference set (small p, brute force);
  * gaps are distinct, max gap > 3p/2 (distinct-gap bound), ratio table;
  * window counts X_s for L = lambda*p: exact factorial moments
    E[C(X,k)] as Fractions, odd Bonferroni partial sums S_{2r+1} <= P(X=0),
    with equality once 2r+1 >= max X;
  * falsifier: lambda=12, p=997 has P(X=0)=0 and every odd partial sum
    with 2r+1 < max X is negative -- positivity is not automatic;
  * surplus algebra boundary: (p+1)-sqrt(M-L) >= (p+L)/(2(p+1)).
Guards are explicit raises so the checker survives `python3 -O`.
"""
import math
import sys
from fractions import Fraction


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


# --- GF(p^3) = F_p[x]/(x^3 + m1 x + m0), elements as triples -------------
class GF3:
    def __init__(self, p):
        self.p = p
        mod = None
        for c0 in range(1, p):
            for c1 in range(p):
                if all((i ** 3 + c1 * i + c0) % p != 0 for i in range(p)):
                    mod = (c0, c1)
                    break
            if mod:
                break
        check(mod is not None, "no irreducible cubic")
        self.mod = mod

    def mul(self, a, b):
        p, (m0, m1) = self.p, self.mod
        c = [0] * 5
        for i in range(3):
            for j in range(3):
                c[i + j] = (c[i + j] + a[i] * b[j]) % p
        # x^3 = -m1 x - m0 ; x^4 = -m1 x^2 - m0 x
        if c[4]:
            c[1] = (c[1] - c[4] * m0) % p
            c[2] = (c[2] - c[4] * m1) % p
        if c[3]:
            c[0] = (c[0] - c[3] * m0) % p
            c[1] = (c[1] - c[3] * m1) % p
        return (c[0] % p, c[1] % p, c[2] % p)

    def pow(self, a, e):
        r = (1, 0, 0)
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def primitive(self):
        p, order = self.p, self.p ** 3 - 1
        fac, n, d = {}, order, 2
        while d * d <= n:
            while n % d == 0:
                fac[d] = fac.get(d, 0) + 1
                n //= d
            d += 1 if d == 2 else 2
        if n > 1:
            fac[n] = 1
        for a in range(p):
            cand = (a, 1, 0)
            if all(self.pow(cand, order // q) != (1, 0, 0) for q in fac):
                return cand
        raise AssertionError("no primitive element")

    def trace(self, a):
        # Tr(a) = a + a^p + a^(p^2), returned as int in F_p
        ap = self.pow(a, self.p)
        ap2 = self.pow(ap, self.p)
        t = tuple((a[i] + ap[i] + ap2[i]) % self.p for i in range(3))
        check(t[1] == 0 and t[2] == 0, "trace not in F_p")
        return t[0]


def singer_set(p):
    """S = {i < M : Tr(g^i) = 0} via the recurrence of u_i = Tr(g^i)."""
    F = GF3(p)
    g = F.primitive()
    M = p * p + p + 1
    # minimal polynomial of g: x^3 + c2 x^2 + c1 x + c0, solve 3x3 system
    g2, g3 = F.mul(g, g), F.mul(F.mul(g, g), g)
    A = [[1, g[0], g2[0]], [0, g[1], g2[1]], [0, g[2], g2[2]]]
    b = [(-g3[i]) % p for i in range(3)]
    Mx = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if Mx[r][col] % p)
        Mx[col], Mx[piv] = Mx[piv], Mx[col]
        inv = pow(Mx[col][col], -1, p)
        Mx[col] = [(v * inv) % p for v in Mx[col]]
        for r in range(3):
            if r != col and Mx[r][col]:
                f = Mx[r][col]
                Mx[r] = [(Mx[r][j] - f * Mx[col][j]) % p for j in range(4)]
    c0, c1, c2 = Mx[0][3], Mx[1][3], Mx[2][3]
    u = [3 % p, F.trace(g), F.trace(g2)]
    S = [i for i in range(3) if u[i] == 0]
    a, bb, c = u
    for i in range(3, M):
        d = (-c2 * c - c1 * bb - c0 * a) % p
        if d == 0:
            S.append(i)
        a, bb, c = bb, c, d
    return sorted(S), M


def window_counts(S, M, L):
    ind = [0] * (2 * M)
    for a in S:
        ind[a] = 1
        ind[a + M] = 1
    pref = [0]
    for v in ind:
        pref.append(pref[-1] + v)
    return [pref[s + L] - pref[s] for s in range(M)]


def bonferroni(S, M, L, kmax):
    X = window_counts(S, M, L)
    counts = {}
    for x in X:
        counts[x] = counts.get(x, 0) + 1
    moms, partial, s = [], [], Fraction(0)
    for k in range(kmax + 1):
        mom = Fraction(sum(cnt * math.comb(x, k) for x, cnt in counts.items()
                           if x >= k), M)
        moms.append(mom)
        s += (-1) ** k * mom
        partial.append(s)
    p0 = Fraction(counts.get(0, 0), M)
    return X, moms, partial, p0


def main():
    # perfect difference set + distinct gaps, small p brute force
    for p in (2, 3, 5, 7, 11):
        S, M = singer_set(p)
        check(len(S) == p + 1, f"|S| != p+1 at p={p}")
        diffs = {(b - a) % M for a in S for b in S if a != b}
        check(diffs == set(range(1, M)), f"not perfect difference set p={p}")
    print("perfect difference set OK p=2,3,5,7,11")

    print(f"{'p':>5} {'maxgap':>7} {'gap/p':>6} {'gap/(p log p)':>13}")
    for p in (31, 101, 251, 499, 997):
        S, M = singer_set(p)
        gaps = [(S[(i + 1) % len(S)] - S[i]) % M for i in range(len(S))]
        check(len(set(gaps)) == len(gaps), f"gaps not distinct p={p}")
        check(sum(gaps) == M, "gap sum")
        # distinct-gap bound: max gap > 3p/2
        check(2 * max(gaps) > 3 * p, f"max gap <= 3p/2 at p={p}")
        print(f"{p:>5} {max(gaps):>7} {max(gaps)/p:>6.3f} "
              f"{max(gaps)/(p*math.log(p)):>13.3f}")

    # Bonferroni: odd partial sums <= P0, equality past max X
    for p, lam in ((251, 2), (499, 3), (997, 5), (997, 8)):
        S, M = singer_set(p)
        X, moms, partial, p0 = bonferroni(S, M, lam * p, 25)
        for k in range(1, 26, 2):
            check(partial[k] <= p0, f"Bonferroni violated p={p} lam={lam} k={k}")
        check(partial[25] == p0, "full sum != P0")
        # exact first two moments vs Poisson prediction
        check(abs(float(moms[1]) - lam) < 0.01, "mean")
        check(abs(float(moms[2]) - lam * lam / 2) < 0.05 * lam, "second moment")
        first_pos = next((k for k in range(1, 26, 2) if partial[k] > 0), None)
        print(f"p={p} lambda={lam} P0={float(p0):.6f} exp(-lam)="
              f"{math.exp(-lam):.6f} maxX={max(X)} first positive odd "
              f"partial at k={first_pos} value="
              f"{float(partial[first_pos]) if first_pos else None}")


    # endpoint grouping identity (exact): S_{2r+1} = 1 - E X + gap weight
    # - rich-interval penalty, grouping subsets by diameter endpoints
    for p, lam, r in ((101, 3, 2), (251, 5, 6)):
        S, M = singer_set(p)
        L = lam * p
        X, moms, partial, p0 = bonferroni(S, M, L, 2 * r + 1)
        Sset = set(S)
        gapw, pen = Fraction(0), Fraction(0)
        for s in range(1, L):
            pairs = [a for a in S if (a + s) % M in Sset]
            check(len(pairs) == 1, "unique pair at distance s")
            a = pairs[0]
            tt = sum(1 for i in range(1, s) if (a + i) % M in Sset)
            if tt == 0:
                gapw += Fraction(L - s, M)
            elif tt >= 2 * r:
                pen += Fraction((L - s) * math.comb(tt - 1, 2 * r - 1), M)
        endpoint = 1 - Fraction((p + 1) * L, M) + gapw - pen
        check(endpoint == partial[2 * r + 1], "endpoint identity")
        print(f"endpoint identity OK p={p} lambda={lam} r={r} "
              f"gapw={float(gapw):.6f} penalty={float(pen):.6f} "
              f"S={float(endpoint):.6f}")

    # falsifier: lambda=12 at p=997, no empty window, sign not automatic
    S, M = singer_set(997)
    X, moms, partial, p0 = bonferroni(S, M, 12 * 997, 29)
    check(p0 == 0, "expected no empty 12p window at p=997")
    check(all(partial[k] < 0 for k in range(1, 24, 2)),
          "odd partial sums should be negative below max X")
    print(f"falsifier OK: p=997 lambda=12 P0=0 maxX={max(X)} "
          f"S23={float(partial[23]):.6f}")

    # surplus algebra boundary + monotonicity in L
    for p in (2, 5, 101, 997):
        for L in (0, p, 3 * p, 8 * p):
            if L > p * p + p + 1:
                continue
            surplus = (p + 1) - math.sqrt(p * p + p + 1 - L)
            check(surplus >= (p + L) / (2 * (p + 1)) - 1e-12,
                  "surplus algebra")
    print("surplus algebra OK")
    print("ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
