import Spinal.Contracts.Bridge
import Spinal.Dummy.Nodes

set_option autoImplicit false

namespace Spinal.Dummy

abbrev E000 : Prop := Spinal.Bridge B000 B001
abbrev E001 : Prop := Spinal.Bridge B001 T001
abbrev E002 : Prop := Spinal.Bridge T001 T000

end Spinal.Dummy
