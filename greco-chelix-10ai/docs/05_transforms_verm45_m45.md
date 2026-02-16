# TRANSFORMS (VERM45 / VARR45 / M45)

## 45° rotation matrix
R₄₅ =
| cos45°  −sin45° |
| sin45°   cos45° |

## VERM45 (verify mirror constraint)
V(x) = R₄₅·x
VERM = |V(x) − x′| ≤ τ

## M45 projection
M₄₅(x) = (x + R₄₅x)/2
Mode set: {I₁, A₁, T₁} (reserved labels)
