import Std

namespace MixedLattice

structure Point where
  a : Int
  b : Int
  c : Int

def cone (x : Point) : Prop :=
  0 ≤ x.a ∧ 0 ≤ x.b ∧ 0 ≤ x.c ∧ x.a ≤ x.b + x.c

def lexLE (x y : Point) : Prop :=
  x.a < y.a ∨ x.a = y.a ∧ (x.b < y.b ∨ x.b = y.b ∧ x.c ≤ y.c)

def envelope (x : Point) : Point :=
  if x.a < 0 then ⟨0, 0, 0⟩
  else if x.b < 0 then ⟨x.a, 0, x.a⟩
  else ⟨x.a, x.b, max x.c (max 0 (x.a - x.b))⟩

def sub (x y : Point) : Point :=
  ⟨x.a - y.a, x.b - y.b, x.c - y.c⟩

theorem envelope_feasible (x : Point) :
    cone (envelope x) ∧ lexLE x (envelope x) := by
  rcases x with ⟨a, b, c⟩
  by_cases ha : a < 0
  · simp [envelope, cone, lexLE, ha]
  · by_cases hb : b < 0
    · simp [envelope, cone, lexLE, ha, hb]
      omega
    · simp [envelope, cone, lexLE, ha, hb]
      omega

theorem envelope_least (x z : Point) (hz : cone z) (hxz : lexLE x z) :
    lexLE (envelope x) z := by
  rcases x with ⟨a, b, c⟩
  rcases z with ⟨u, v, w⟩
  by_cases ha : a < 0
  · simp [envelope, cone, lexLE, ha] at *
    omega
  · by_cases hb : b < 0
    · simp [envelope, cone, lexLE, ha, hb] at *
      omega
    · simp [envelope, cone, lexLE, ha, hb] at *
      omega

theorem explicit_escape :
    let x : Point := ⟨1, 1, 0⟩
    let y : Point := ⟨1, 0, 1⟩
    cone x ∧ cone y ∧ ¬ cone (sub x (envelope (sub x y))) := by
  simp [cone, sub, envelope] <;> omega

#print axioms envelope_feasible
#print axioms envelope_least
#print axioms explicit_escape

end MixedLattice
