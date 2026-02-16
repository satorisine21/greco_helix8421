# TERMS / GLOSSARY (Canonical)

## Core
- **JL**: John Law constant. Canonical numeric identity: JL = π.
- **σ₁ (SIGMA_1)**: human/AI harmonic scaling constant. Canonical: σ₁ = 122.5.
- **R**: radius (base), scalar.
- **C**: circumference, C = 2πR.
- **U**: unit normalization, U = C / 64.

## Shells / S-index
- **Sₙ**: shell index (polygon index). Canonical set:
  {3,4,5,6,7,8,9,10,16,64}.
- **Pₙ**: polygon perimeter approximation at radius R.
- **ΔSₙ**: shell distortion magnitude vs circle at same R.

## Laws
- **GZ (Green Zone)**: acceptance region; ΔSₙ ≤ εₙ.
- **SL (Snap-Lock)**: correction gate; ΔSₙ > εₙ and ΔSₙ ≤ κₙ.
- **PA (Precision Alignment)**: hard precision rule; ΔSₙ ≤ 0.125·JL.

## Transforms
- **R₄₅**: 45° rotation matrix.
- **VERM45**: “verify mirror” constraint; |V(x) − x′| ≤ τ.
- **M45**: projection operator; M₄₅(x) = (x + R₄₅x)/2.

## Routing
- **FIO-421×4**: 4-lane routing manifold (L₁..L₄) with merge x′ = ΣLᵢ/4.

## Identity
- **GFV**: Greco Feature Vector ⟨d₁,d₂,d₃,d₄⟩.
- **GFH**: Greco Feature Hash = H(GFV ∥ Sₙ ∥ JL) (H is adapter-supplied).

## Stability
- **H₁**: heat metric; Σ(ΔSₙ/n).
- **Stable**: H₁ → 0 (trend-to-zero).

## Docking / Compression / Continuity
- **DTP**: Docking portal: Dock ⇔ (GZ ∨ PA) ∧ ¬SL.
- **TN**: thumbnail compression: TN = GFH mod 2¹⁶.
- **CSCL**: shard continuity anchor tuple; monthly anchor CSₜ = ⟨CSR,Sₙ,H₁,σ₁⟩.
- **Dust continuity**: Dₜ₊₁ = Dₜ + δ with spend constraints.

## Axis
- **CA**: clerical axis invariance; CA(t)=constant.
- **CE**: clerical echo tuple ⟨eventID,GFH,status⟩.
