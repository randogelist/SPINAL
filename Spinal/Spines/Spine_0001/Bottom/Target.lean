import Spinal.Spines.Spine_0001.Bottom.MathlibCutout

noncomputable section

open Set
open scoped BigOperators ContDiff

namespace Spinal.Spine_0001.Bottom

/-- Source-compatible cover of `T³ = ℝ³ / ℤ³`. Periodic fields descend to the torus. -/
abbrev T3Cover := Fin 3 → ℝ
abbrev T3Vector := Fin 3 → ℝ
abbrev T3Initial := T3Cover → T3Vector
abbrev T3Velocity := T3Cover → ℝ → T3Vector
abbrev T3Pressure := T3Cover → ℝ → ℝ
abbrev PositiveViscosity := {ν : ℝ // 0 < ν}

def basisDirection (j : Fin 3) : T3Cover :=
  fun i => if i = j then 1 else 0

noncomputable def spatialDerivative
    (j : Fin 3) (f : T3Cover → ℝ) (x : T3Cover) : ℝ :=
  (fderiv ℝ f x) (basisDirection j)

def unitShift (x : T3Cover) (j : Fin 3) : T3Cover :=
  fun i => if i = j then x i + 1 else x i

def InitialPeriodic (u₀ : T3Initial) : Prop :=
  ∀ x j, u₀ (unitShift x j) = u₀ x

def VelocityPeriodic (u : T3Velocity) : Prop :=
  ∀ x t, 0 ≤ t → ∀ j, u (unitShift x j) t = u x t

def PressurePeriodic (p : T3Pressure) : Prop :=
  ∀ x t, 0 ≤ t → ∀ j, p (unitShift x j) t = p x t

def InitialSmooth (u₀ : T3Initial) : Prop :=
  ∀ i : Fin 3, ContDiff ℝ ∞ (fun x => u₀ x i)

def InitialDivergenceFree (u₀ : T3Initial) : Prop :=
  ∀ x, (∑ i : Fin 3, spatialDerivative i (fun y => u₀ y i) x) = 0

def InitialAdmissible (u₀ : T3Initial) : Prop :=
  InitialSmooth u₀ ∧ InitialDivergenceFree u₀ ∧ InitialPeriodic u₀

def CInfinityVelocityOnT3ClosedHalfSpace (u : T3Velocity) : Prop :=
  ∀ i : Fin 3,
    ContDiffOn ℝ ∞
      (fun z : T3Cover × ℝ => u z.1 z.2 i)
      {z : T3Cover × ℝ | 0 ≤ z.2}

def CInfinityPressureOnT3ClosedHalfSpace (p : T3Pressure) : Prop :=
  ContDiffOn ℝ ∞
    (fun z : T3Cover × ℝ => p z.1 z.2)
    {z : T3Cover × ℝ | 0 ≤ z.2}

/-- Unforced incompressible NSE on the torus for every strictly positive time. -/
def PositiveTimeUnforcedNSEOnT3
    (ν : PositiveViscosity) (u : T3Velocity) (p : T3Pressure) : Prop :=
  (∀ x : T3Cover, ∀ t : ℝ, 0 < t →
    (∑ j : Fin 3, spatialDerivative j (fun y => u y t j) x) = 0) ∧
  (∀ x : T3Cover, ∀ t : ℝ, 0 < t → ∀ i : Fin 3,
    deriv (fun r => u x r i) t +
      (∑ j : Fin 3,
        u x t j * spatialDerivative j (fun y => u y t i) x) =
      ν.val *
        (∑ j : Fin 3,
          spatialDerivative j
            (fun y => spatialDerivative j (fun z => u z t i) y) x) -
      spatialDerivative i (fun y => p y t) x)

/-- Fully witnessed target object. -/
structure T3RegularNonTimeAnalyticNSEWitness
    (ν : PositiveViscosity) where
  initial : T3Initial
  velocity : T3Velocity
  pressure : T3Pressure
  nonanalyticPoint : T3Cover
  nonanalyticComponent : Fin 3

  initial_is_admissible : InitialAdmissible initial
  velocity_is_periodic : VelocityPeriodic velocity
  pressure_is_periodic : PressurePeriodic pressure
  initial_trace : ∀ x : T3Cover, velocity x 0 = initial x

  velocity_is_cInfinity : CInfinityVelocityOnT3ClosedHalfSpace velocity
  pressure_is_cInfinity : CInfinityPressureOnT3ClosedHalfSpace pressure
  solves_positive_time_nse : PositiveTimeUnforcedNSEOnT3 ν velocity pressure

  not_time_analytic_at_initial_boundary :
    ¬ AnalyticWithinAt ℝ
      (fun t => velocity nonanalyticPoint t nonanalyticComponent)
      (Ici 0) 0

/-- Exact theorem target of `Spine_0001`. -/
def T3RegularNonTimeAnalyticUnforcedNSE : Prop :=
  ∀ ν : PositiveViscosity,
    Nonempty (T3RegularNonTimeAnalyticNSEWitness ν)

end Spinal.Spine_0001.Bottom
