import Spinal.Spines.Spine_0001.Bottom.ConditionalClosure
import Spinal.Spines.Spine_0001.Bottom.ConditionalEdgeInputs

namespace Spinal.Spine_0001.Bottom

/-- The Bottom chain has no anonymous structural gap: each adjacent edge is
supplied by one named, explicit A-Tierable endpoint input. -/
theorem conditional_edge_chain_to_goal
    (ue000101 : UE000101Input)
    (ue000102 : UE000102Input)
    (ue000103 : UE000103Input)
    (ue000104 : UE000104Input)
    (ue000105 : UE000105Input) :
    A0 → A5 :=
  conditional_bottom_closure
    (e000_of_ue000101 ue000101)
    (e001_of_ue000102 ue000102)
    (e002_of_ue000103 ue000103)
    (e003_of_ue000104 ue000104)
    (e004_of_ue000105 ue000105)

end Spinal.Spine_0001.Bottom
