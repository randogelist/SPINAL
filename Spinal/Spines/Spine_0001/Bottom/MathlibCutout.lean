/-
SPINAL Mathlib cutout for `Spine_0001.Bottom`.

Keep every direct Mathlib dependency of the endpoint behind this module.  The
endpoint and all downstream Spine modules import only this boundary, so the
external verifier can measure and freeze its exact dependency closure.
-/

import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.Calculus.Deriv.Basic
