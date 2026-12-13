# k-consecutive gap-sum distinctness: excess Omega(sqrt p) over lambda=3/2

**Verdict: lambda >= 3/2 + Omega(1/sqrt p), surplus > 5/4 + Omega(1/sqrt p),
proved written + Lean arithmetic core + exact checker. Constant delta>0
(lambda >= 3/2+delta) is NOT proved and does NOT follow from k=1,2 internal
distinctness alone (countermodel below). Arbitrary-lambda Bonferroni sign
and unbounded surplus remain open; upper coefficient 2sqrt2/3 untouched.**

Labels: [Lean] [proved-written] [exact-computation] [open].

## Exact statement

Singer parameters: q=p+1 marks, modulus M=p^2+p+1=q^2-q+1, perfect
difference set (hypothesis/input, Singer 1938; existence not re-proved).
Gaps g_1..g_q cyclic, sum M, G=max gap, E=2G-3q.

**Theorem [proved-written + Lean core].** For q large enough that
a:=#{gaps <= t}>=9 with t=floor(q/6) (in fact a>=sqrt(t/2), so q>=~1000
suffices; checker sees a>=16 already at p=101):

```
a <= 3E,   q <= 108 E^2 + 5,   E = Omega(sqrt q).
```

Hence empty arc L=G-1 has lambda=L/p >= 3/2+Omega(1/sqrt p) and cut surplus
>= (p+L)/(2(p+1)) = 5/4 + (E-4)/(4(p+1)) > 5/4 once E>=5.

Negation tested: E=O(1) (lambda=3/2+O(1/p)) is impossible for large q.
Stronger negation E<=delta*q for some fixed delta>0 is **not** ruled out
by this argument.

## Proof (written; arithmetic composition in ExcessCore.lean)

1. **k-consecutive distinctness, all k.** Window sums
   s_i^(k)=g_i+...+g_{i+k-1} are clockwise distances between mark pairs;
   perfect difference property makes all q(q-1) of them (1<=k<q) exactly
   the residues 1..M-1, each once. In particular windows with sum<=t
   number exactly t (residues 1..t). This is the step k=1 alone misses:
   small residues must be realized by *some* window.
2. **Few starts, few per start.** A window sum<=t starts at a gap<=t:
   a starts. From one start, window lengths are prefixes of distinct
   positive gaps summing <=t, so length K satisfies K(K+1)/2<=t,
   K^2<=2t. Hence t<=aK and t<=2a^2 [Lean: `small_gap_count`], i.e.
   a>=sqrt(t/2): many small gaps are forced.
3. **Deficit.** Distinct gaps: a small gaps sum <=a*t; q-a large gaps are
   distinct and <=G, sum <=(q-a)G-(q-a)(q-a-1)/2. Total =M=q^2-q+1.
   Clearing denominators and substituting 2G=3q+E, t<=q/6 gives
   2aq <= 9q + 3(q-a)E (algebra in checker-verified form).
4. **Composition.** a>=9 forces a<=3E [Lean: `excess_ge_a_div_three`];
   q<=6t+5<=12a^2+5<=108E^2+5 [Lean: `excess_squared`]. Surplus margin
   2G-3p-7=E-4 [Lean: `surplus_margin`].

Step 2 is where the exponent is set: a cluster of r tiny distinct gaps
realizes O(r^2) small windows at deficit ~rq/2, so sqrt(q) excess is the
natural scale of *this* counting; beating it needs multi-scale windows
or character sums, not a constant tweak.

## Countermodel: k=1,2 alone cannot give constant delta [exact-computation]

q=60, gaps a permutation of 30..89 (explicit in checker): gaps distinct,
adjacent (2-consecutive) sums distinct, max gap 89<90=3q/2, sum 3570.
So internal distinctness for k=1,2 plus sum~q^2 does not force
lambda>3/2 at all. What it violates is step 1 across k: small residues
1..10 are realized by no window (window count 0 != t=10). Cross-k
residue coverage -- equivalently the full perfect-difference property --
is load-bearing, exactly as the clone-inherits-plan rule predicts.

## Computation [exact-computation]

`check_excess.py` (python3 and python3 -O): Singer p=101,251,499,997;
k=1,2,3 window sums distinct; window count =t exactly; all inequalities
above; countermodel; boundary a=9,E=3; interval-mark falsifier.
Actual E is far larger (max gap ~p log p): E=616,1896,5368,13648 --
the theorem is a floor, not a fit.

## Lean

`ExcessCore.lean`, core-only, `lean -DwarningAsError=true` exit 0,
zero sorry, axioms subset of [propext, Quot.sound] (printed).
Hypotheses are the written counting inputs (t<=aK, K^2<=2t, deficit
inequality); Singer existence / perfect-difference property is input,
not formalized here. Label: conditional arithmetic core, not a
standalone formalization of the theorem.

## Residual / next flip [open]

Smallest missing implication for constant delta: a multi-scale version
of step 2 -- windows with sum in (t, Ct] for several scales jointly
forcing a>=c*q small gaps, or equivalently gap-weight excess
G_L>=lambda-1+delta(lambda) at lambda=3/2+delta. Falsifier to hunt:
a perfect-difference-like gap sequence (all-k window sums distinct,
sum q^2-q+1) with E=o(q); none known, existence would kill constant
delta elementarily. Hexagon 2612.01079 claim lambda>=3/2+eta remains
CLAIM (not ours), unrefereed.
