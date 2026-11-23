import Spinal.Dummy.Endpoint

set_option autoImplicit false

namespace Spinal.Dummy

abbrev B000 : Prop := True
abbrev B001 : Prop := ∀ n : Nat, n = n
abbrev T001 : Prop := ∀ n : Nat, n + 0 = n
abbrev T000 : Prop := Target

end Spinal.Dummy
