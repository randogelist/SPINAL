import Spinal.Contracts.ConditionalComposition
import Spinal.Dummy.BridgeSignatures

set_option autoImplicit false

namespace Spinal.Dummy

/-- Structural closure only: all three exact edges remain explicit inputs. -/
theorem conditionalClosure
    (e000 : E000)
    (e001 : E001)
    (e002 : E002) :
    B000 → T000 :=
  Spinal.conditionalChain3 e000 e001 e002

end Spinal.Dummy
