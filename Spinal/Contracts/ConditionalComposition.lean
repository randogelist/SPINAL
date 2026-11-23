import Spinal.Contracts.Bridge

set_option autoImplicit false

namespace Spinal

/-- Generic three-edge conditional chain closure. -/
theorem conditionalChain3 {A B C Target : Prop}
    (ab : Bridge A B)
    (bc : Bridge B C)
    (ct : Bridge C Target) :
    Bridge A Target :=
  fun hA => ct (bc (ab hA))

end Spinal
