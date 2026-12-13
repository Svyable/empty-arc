-- Empty-arc arithmetic core, core-only Lean.
theorem gap_arc (p : Nat) (hp : 7 <= p) : 3 * p / 2 + 1 > p := by omega
theorem lambda_three_half_surplus (p : Nat) (hp : 1 <= p) : 2 * (p + 3 * p / 2) >= 5 * p - 1 := by omega
theorem surplus_mono (p L L' : Nat) (h : L <= L') : p + L <= p + L' := by omega
#print axioms gap_arc
