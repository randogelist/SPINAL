import Spinal.Spines.Spine_0001.Bottom.Target

noncomputable section

open Set

namespace Spinal.Spine_0001.Bottom

/-- Raw data selected for the explicit Fourier-shear construction. -/
structure A0Witness (ν : PositiveViscosity) where
  initial : T3Initial
  velocity : T3Velocity
  pressure : T3Pressure
  nonanalyticPoint : T3Cover
  nonanalyticComponent : Fin 3

/-- The data descend to `T³` and attain an admissible initial trace. -/
structure A1Witness (ν : PositiveViscosity) extends A0Witness ν where
  initial_is_admissible : InitialAdmissible initial
  velocity_is_periodic : VelocityPeriodic velocity
  pressure_is_periodic : PressurePeriodic pressure
  initial_trace : ∀ x : T3Cover, velocity x 0 = initial x

/-- The periodic candidate is classically `C∞` on the closed time half-space. -/
structure A2Witness (ν : PositiveViscosity) extends A1Witness ν where
  velocity_is_cInfinity : CInfinityVelocityOnT3ClosedHalfSpace velocity
  pressure_is_cInfinity : CInfinityPressureOnT3ClosedHalfSpace pressure

/-- The candidate solves the unforced incompressible NSE for every `t > 0`. -/
structure A3Witness (ν : PositiveViscosity) extends A2Witness ν where
  solves_positive_time_nse : PositiveTimeUnforcedNSEOnT3 ν velocity pressure

/-- The carried scalar time trace is not analytic at the initial boundary. -/
structure A4Witness (ν : PositiveViscosity) extends A3Witness ν where
  not_time_analytic_at_initial_boundary :
    ¬ AnalyticWithinAt ℝ
      (fun t => velocity nonanalyticPoint t nonanalyticComponent)
      (Ici 0) 0

/-- Bottom anchor: raw witness data exist for every positive viscosity. -/
def A0 : Prop := ∀ ν : PositiveViscosity, Nonempty (A0Witness ν)

/-- Periodic admissible data with exact initial trace. -/
def A1 : Prop := ∀ ν : PositiveViscosity, Nonempty (A1Witness ν)

/-- Closed-half-space classical smoothness has been acquired. -/
def A2 : Prop := ∀ ν : PositiveViscosity, Nonempty (A2Witness ν)

/-- Positive-time unforced NSE structure has been acquired. -/
def A3 : Prop := ∀ ν : PositiveViscosity, Nonempty (A3Witness ν)

/-- Non-time-analyticity at `t = 0` has been acquired. -/
def A4 : Prop := ∀ ν : PositiveViscosity, Nonempty (A4Witness ν)

/-- Bottom destination and exact witnessed target. -/
abbrev A5 : Prop := T3RegularNonTimeAnalyticUnforcedNSE

end Spinal.Spine_0001.Bottom
