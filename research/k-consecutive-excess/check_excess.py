#!/usr/bin/env python3
"""Controls for k-consecutive gap-sum excess (exact integer arithmetic).

Positive: Singer sets, windows of consecutive gaps with sum <= t=floor(q/6)
count exactly t (residues 1..t, perfect difference property); a=#{gaps<=t},
K=max windows per start; t<=aK, K^2<=2t, deficit inequality, E=2G-3q,
q<=108E^2+5 all verified.
Falsifier: interval-gap countermodel (gaps 30..89 permuted, adjacent sums
distinct, max gap 89 < 3*60/2) -- k=1,2 internal distinctness alone does
NOT force lambda>3/2; its small-residue window count is 0 != t.
Boundary: a=9, E=3 saturates a<=3E; t=2a^2 boundary arithmetic.
Guards are explicit raises (survive python3 -O).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from check_empty_arc import singer_set

def check(cond, msg):
    if not cond:
        raise AssertionError(msg)

COUNTER = [84,58,40,86,68,72,80,44,61,75,74,36,47,73,43,85,70,37,53,33,
           54,50,56,38,30,67,81,64,79,60,71,63,45,87,66,55,83,31,62,82,
           65,48,69,34,39,41,35,88,89,78,52,77,42,46,49,51,76,59,32,57]

def windows(gaps, t):
    q = len(gaps); total = 0; K = 0
    for i in range(q):
        s = 0; k = 0
        while k < q and s + gaps[(i + k) % q] <= t:
            s += gaps[(i + k) % q]; k += 1; total += 1
        K = max(K, k)
    return total, K

def main():
    for p in (101, 251, 499, 997):
        S, M = singer_set(p); q = p + 1
        gaps = [(S[(i + 1) % q] - S[i]) % M for i in range(q)]
        check(len(set(gaps)) == q and sum(gaps) == M, f"gap distinct/sum p={p}")
        # k-consecutive sums distinct for k=1,2,3 (perfect difference)
        for k in (1, 2, 3):
            sums = [sum(gaps[(i + j) % q] for j in range(k)) for i in range(q)]
            check(len(set(sums)) == q, f"k={k} sums not distinct p={p}")
        t = q // 6; a = sum(g <= t for g in gaps); G = max(gaps); E = 2 * G - 3 * q
        total, K = windows(gaps, t)
        check(total == t, f"small-residue windows {total} != t={t} p={p}")
        check(t <= a * K and K * K <= 2 * t, f"count bound p={p}")
        check(t <= 2 * a * a, f"t<=2a^2 p={p}")
        check(a >= 9, f"a>=9 p={p}")
        check(2 * a * q <= 9 * q + 3 * (q - a) * E, f"deficit ineq p={p}")
        check(a <= 3 * E, f"a<=3E p={p}")
        check(q <= 108 * E * E + 5, f"excess squared p={p}")
        check(E >= 5, f"surplus beats 5/4 p={p}")
        print(f"p={p} q={q} t={t} a={a} K={K} G={G} E={E} "
              f"lambda={G/p:.3f} surplus_margin_E-4={E-4}")
    # falsifier / countermodel: k=1,2 distinctness alone is not enough
    q = len(COUNTER)
    check(sorted(COUNTER) == list(range(30, 90)), "countermodel gap set")
    adj = [COUNTER[i] + COUNTER[(i + 1) % q] for i in range(q)]
    check(len(set(adj)) == q, "countermodel adjacent sums distinct")
    check(max(COUNTER) * 2 < 3 * q, "countermodel max gap below 3q/2")
    total, K = windows(COUNTER, q // 6)
    check(total == 0 and total != q // 6,
          "countermodel must miss small residues (not perfect difference)")
    print(f"countermodel OK q={q} maxgap={max(COUNTER)}<90 adj-sums distinct "
          f"small-windows={total}!=t={q//6}")
    # boundary arithmetic
    check(9 <= 3 * 3 and not (10 <= 3 * 3), "a<=3E boundary a=9,E=3")
    check(2 * 9 * 9 == 162, "t=2a^2 boundary")
    # falsifier: non-Sidon interval marks, window count != t
    gaps = [1] * 60
    total, K = windows(gaps, 10)
    check(total != 10, "interval marks must fail small-residue count")
    print("ALL PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
