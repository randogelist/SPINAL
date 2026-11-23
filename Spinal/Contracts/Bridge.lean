set_option autoImplicit false

namespace Spinal

/-- Exact directed implication edge between two proposition nodes. -/
abbrev Bridge (source destination : Prop) : Prop :=
  source → destination

/-- Compose two adjacent exact bridge signatures. -/
theorem composeBridge {A B C : Prop}
    (ab : Bridge A B)
    (bc : Bridge B C) :
    Bridge A C :=
  fun hA => bc (ab hA)

end Spinal
