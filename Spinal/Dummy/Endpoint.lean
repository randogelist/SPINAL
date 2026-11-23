set_option autoImplicit false

namespace Spinal.Dummy

/-- Synthetic target used only to learn the SPINAL workflow. -/
def Target : Prop :=
  ∀ n : Nat, (n + 0 = n) ∧ (n = n)

end Spinal.Dummy
