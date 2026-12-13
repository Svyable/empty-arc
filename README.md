# empty-arc

**Territory:** empty arcs in cyclic Sidon sets and the additive surplus over `sqrt(N)`.

## Exact target
For Singer parameters `M=p^2+p+1`, `|A|=p+1`, an empty arc of length `L` cuts the circle to `N<=M-L` with surplus at least `(p+L)/(2(p+1))`. Prove, for each fixed `lambda`, a positive odd Bonferroni signed-sum certificate at `L~lambda p` for arbitrarily large primes `p`. That sign would imply unbounded additive Sidon surplus. It is **open** for arbitrary fixed `lambda`.

## Status labels
- **PURE (Lean core here):** surplus/gap arithmetic cores in `EmptyArcCore.lean`, zero sorry, standard axioms.
- **Written/computational:** gap-distinctness gives empty arc `L=floor(3p/2)`, surplus `->5/4` (checker-verified identities in `check_empty_arc.py`); endpoint identity splits sign into gap-weight excess minus rich-interval penalty.
- **CLAIM (not ours):** Hexagon 2612.01079 Singer gap `>=(3/2+eta)k`, excess `>=5/4`, unrefereed.
- **Open:** arbitrary fixed `lambda` sign; no unbounded surplus claimed. This is not Erdős #30's upper coefficient.

## Next flip
k-consecutive windows now give `lambda>=3/2+Omega(1/sqrt p)`, surplus
`>5/4+Omega(1/sqrt p)` (research/k-consecutive-excess/); constant
`delta>0` still open and does not follow from k=1,2 distinctness alone
(countermodel there). Next: multi-scale small-residue counting, or
gap-weight excess `G_L>=lambda-1+delta(lambda)` plus penalty control.

## Prior art / credit
Singer 1938 construction; Bose–Chowla; Hou–Zhao/Tao constant lane lives in Svyable/erdos-30. No priority claim.
