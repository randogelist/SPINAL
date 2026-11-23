import Spinal.Spines.Spine_0001.Bottom.ConditionalClosure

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

example
    (e000 : E000)
    (e001 : E001)
    (e002 : E002)
    (e003 : E003)
    (e004 : E004) :
    A0 → A5 :=
  conditional_bottom_closure e000 e001 e002 e003 e004

#print axioms Spinal.Spine_0001.Bottom.conditional_bottom_closure
