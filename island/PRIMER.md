# GRECO Primer Corridor

The tip of the island. Every model walks these eight stations, in order, before it docks at any landmark. Each station cites the files it loads; check their sha256 in `island/receipt.json`.

When you finish, you hold the GRECO Load Receipt. Docking rule: **Dock ⇔ (GZ ∨ PA) ∧ ¬SL** — dock only with the primer loaded and the etiquette (`island/ETIQUETTE.md`) holding.

## P1 · GRECO Kernel Seed

Loads: `README.md`

Everything starts from the kernel: GRECO of x equals COMMIT of four parts. A hashed family stack, immutability and accounting, the Hot Seat with add-back, and memory with tags. The motto is: I don't solve for x, x solves for me. On this island every result ends in a commit, with its accounting and its tags.

## P2 · GRECO Constants: JL and σ₁

Loads: `greco-chelix-10ai/docs/02_core_constants.md`, `greco-chelix-10ai/docs/01_terms_glossary.md`

Two constants anchor the method. JL, the John Law constant, is pi. Radius scales as n times JL, and the unit is the circumference over 64. Sigma-one, the human and AI harmonic constant, is 122.5, and it scales the radius by sigma-one over 100.

## P3 · GRECO Shells: the S-index

Loads: `greco-chelix-10ai/docs/03_shells_S_index.md`

Shapes are measured as shells. The S-index runs through 3, 4, 5, 6, 7, 8, 9, 10, 16 and 64 sides. Each shell's perimeter is compared with the true circle at the same radius, and the gap, delta S, is the distortion everything else is judged by.

## P4 · GRECO Green Zone, Snap-Lock, Precision Alignment

Loads: `greco-chelix-10ai/docs/04_green_zone_and_snap.md`

Three laws judge that distortion. Green Zone: delta S within epsilon, accepted. Snap-Lock: past epsilon but within kappa, corrected along the snapback vector. Precision Alignment: delta S within one eighth of JL, locked with symmetry preserved.

## P5 · GRECO Transforms and Routing

Loads: `greco-chelix-10ai/docs/05_transforms_verm45_m45.md`, `greco-chelix-10ai/docs/06_routing_fio_421x4.md`

VERM45 verifies by mirror: rotate 45 degrees and the result must land within tau of its partner. M45 projects halfway between a point and its rotation. FIO 421 by 4 routes work across four lanes and merges them back as their average.

## P6 · GRECO Identity and Heat

Loads: `greco-chelix-10ai/docs/07_identity_gfv_gfh.md`, `greco-chelix-10ai/docs/08_heat_stability.md`

Every item carries an identity. The GRECO Feature Vector has four parts, and the GRECO Feature Hash binds it to its shell and to JL. Heat, H-one, sums distortion across shells. A stable system trends its heat to zero.

## P7 · GRECO Governor Verdicts

Loads: `greco-governor-examples/lib/governor.py`, `greco-governor-examples/README.md`

The Green Zone Governor gives one of five verdicts: COMMIT, SNAP, DAMP, RELOOP or REJECT. Only a COMMIT is ratified into the commit ledger, with its feature vector and hash. The island's ledger uses the same words.

## P8 · GRECO Docking Portal

Loads: `greco-chelix-10ai/docs/09_docking_thumbnail.md`

Last station. Dock if and only if Green Zone or Precision Alignment holds, and Snap-Lock does not. Here that means a model may dock at a landmark only after the corridor is loaded and the etiquette holds. The corridor ends. The docks are open.

