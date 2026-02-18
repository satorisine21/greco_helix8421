# Greco Failure Atlas

Standalone containerized lab to Greco-phi historical algorithm/system failures using deterministic geometric routing.

## Core idea
- Represent each failure as a BAR/VAR flow graph.
- Project graph transitions into a deterministic geometry.
- Measure intersection hot spots ("snap zones").
- Emit deterministic gate + damp recommendations.

## Run (local)
```powershell
python .\atlas.py --all --gbv .\examples\ra1990_style.gbv --out .\output\atlas_report.json
```

## Run (container)
```powershell
docker compose -f .\docker-compose.yml up --build
```

## BAR/VAR DSL
- `ALGO name`
- `VAR key = number`
- `EVENT key = number`
- `BAR src -> dst : weight`

## Built-in cases
- Ariane 5 overflow cascade (1996)
- Knight Capital deploy feedback loop (2012)
- Therac-25 race/interlock failure (1985)

## Output
`output/atlas_report.json` sorted by `cascade_risk` descending.
