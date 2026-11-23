set_option autoImplicit false

namespace Spinal.Dummy.AddZeroEndpoint

/-- Exact endpoint statement indexed as UE000001@1. -/
def Statement : Prop :=
  ∀ n : Nat, n + 0 = n

/-- Lightweight explicit input interface. No realization is supplied yet. -/
structure Input where
  endpoint : Statement

end Spinal.Dummy.AddZeroEndpoint
