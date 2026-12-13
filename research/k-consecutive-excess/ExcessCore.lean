-- k-consecutive gap-sum excess: arithmetic core, core-only Lean.
-- Written counting (README) supplies the hypotheses; this file certifies
-- the arithmetic composition.  q = p+1 marks, t = floor(q/6),
-- a = #{gaps <= t}, K = max windows starting at one mark with sum <= t,
-- G = max gap, E = 2*G - 3*q (doubled excess over lambda = 3/2).

/-- Small-residue counting: t windows, a starts, K per start, K^2 <= 2t
    forces t <= 2a^2. -/
theorem small_gap_count (a K t : Nat)
    (ht : t <= a * K) (hK : K * K <= 2 * t) (hpos : 0 < t) :
    t <= 2 * (a * a) := by
  have h1 : t * t <= (a * a) * (K * K) := by
    calc t * t <= (a * K) * (a * K) := Nat.mul_le_mul ht ht
      _ = (a * a) * (K * K) := by ac_rfl
  have h2 : (a * a) * (K * K) <= (a * a) * (2 * t) :=
    Nat.mul_le_mul_left _ hK
  have h3 : t * t <= t * (2 * (a * a)) := by
    have h := Nat.le_trans h1 h2
    calc t * t <= (a * a) * (2 * t) := h
      _ = t * (2 * (a * a)) := by ac_rfl
  exact Nat.le_of_mul_le_mul_left h3 hpos

/-- Deficit inequality (written: distinct-gap sum bound at t <= q/6)
    2*a*q <= 9*q + 3*(q-a)*E with a >= 9 forces a <= 3*E. -/
theorem excess_ge_a_div_three (a q E : Nat)
    (hq : 0 < q) (ha9 : 9 <= a)
    (hdef : 2 * (a * q) <= 9 * q + 3 * ((q - a) * E)) :
    a <= 3 * E := by
  have hle : (q - a) * E <= q * E :=
    Nat.mul_le_mul_right E (Nat.sub_le q a)
  have h1 : 2 * (a * q) <= 9 * q + 3 * (q * E) := by omega
  have h2 : q * (2 * a) <= q * (9 + 3 * E) := by
    calc q * (2 * a) = 2 * (a * q) := by ac_rfl
      _ <= 9 * q + 3 * (q * E) := h1
      _ = q * (9 + 3 * E) := by
          rw [Nat.mul_add]; ac_rfl
  have h3 : 2 * a <= 9 + 3 * E := Nat.le_of_mul_le_mul_left h2 hq
  omega

/-- Composition: q <= 6*t + 5 (t = floor(q/6)), t <= 2a^2, a <= 3E
    gives q <= 108*E^2 + 5, i.e. E = Omega(sqrt q). -/
theorem excess_squared (a q t E : Nat)
    (hqt : q <= 6 * t + 5) (ht : t <= 2 * (a * a)) (haE : a <= 3 * E) :
    q <= 108 * (E * E) + 5 := by
  have h1 : a * a <= (3 * E) * (3 * E) := Nat.mul_le_mul haE haE
  have h2 : (3 * E) * (3 * E) = 9 * (E * E) := by ac_rfl
  omega

/-- Surplus over 5/4, cleared form: with q = p+1 and E = 2*G - 3*q,
    E >= 5 already beats 5/4 (written algebra in README); here the
    integer margin 2*G - 3*p - 7 = E - 4. -/
theorem surplus_margin (p G E : Nat)
    (hE : E + 3 * (p + 1) = 2 * G) (h5 : 5 <= E) :
    3 * p + 8 <= 2 * G := by omega

#print axioms small_gap_count
#print axioms excess_ge_a_div_three
#print axioms excess_squared
#print axioms surplus_margin
