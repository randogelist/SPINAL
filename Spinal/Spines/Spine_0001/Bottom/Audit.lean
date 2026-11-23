import Spinal.Spines.Spine_0001.Bottom.ClickedChain

open Spinal.Spine_0001.Bottom

#check T3RegularNonTimeAnalyticNSEWitness
#check T3RegularNonTimeAnalyticUnforcedNSE
#check A0
#check A1
#check A2
#check A3
#check A4
#check A5
#check E000
#check E001
#check E002
#check E003
#check E004
#check conditional_bottom_closure

#check UE000101Statement
#check UE000102Statement
#check UE000103Statement
#check UE000104Statement
#check UE000105Statement
#check UE000101Input
#check UE000102Input
#check UE000103Input
#check UE000104Input
#check UE000105Input
#check e000_of_ue000101
#check e001_of_ue000102
#check e002_of_ue000103
#check e003_of_ue000104
#check e004_of_ue000105
#check conditional_edge_chain_to_goal

example
    (e000 : E000)
    (e001 : E001)
    (e002 : E002)
    (e003 : E003)
    (e004 : E004) :
    A0 → A5 :=
  conditional_bottom_closure e000 e001 e002 e003 e004

example
    (ue000101 : UE000101Input)
    (ue000102 : UE000102Input)
    (ue000103 : UE000103Input)
    (ue000104 : UE000104Input)
    (ue000105 : UE000105Input) :
    A0 → A5 :=
  conditional_edge_chain_to_goal
    ue000101 ue000102 ue000103 ue000104 ue000105

#print axioms Spinal.Spine_0001.Bottom.conditional_bottom_closure
#print axioms Spinal.Spine_0001.Bottom.e000_of_ue000101
#print axioms Spinal.Spine_0001.Bottom.e001_of_ue000102
#print axioms Spinal.Spine_0001.Bottom.e002_of_ue000103
#print axioms Spinal.Spine_0001.Bottom.e003_of_ue000104
#print axioms Spinal.Spine_0001.Bottom.e004_of_ue000105
#print axioms Spinal.Spine_0001.Bottom.conditional_edge_chain_to_goal
