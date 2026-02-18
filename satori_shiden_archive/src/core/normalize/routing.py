from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

ROUTE_RULES: Dict[str, List[str]] = {
    "ibm_archive": ["ibm", "thinkpad", "datasheet", "manual", "pc", "server", "as400"],
    "vintage_parts": ["vintage", "part", "component", "carb", "engine", "collectible"],
    "greco_design": ["greco", "design", "presentation", "brief", "wireframe", "mock"],
}


@dataclass(frozen=True)
class RouteDecision:
    source: Path
    route: str
    confidence: float


def decide_route(path: Path) -> RouteDecision:
    tokens = f"{path.name} {' '.join(path.parts)}".lower()
    best_route = "unclassified"
    best_score = 0

    for route, keywords in ROUTE_RULES.items():
        score = sum(1 for kw in keywords if kw in tokens)
        if score > best_score:
            best_score = score
            best_route = route

    confidence = 0.0 if best_score == 0 else min(1.0, best_score / 3.0)
    return RouteDecision(source=path, route=best_route, confidence=confidence)


def target_path(repo_root: Path, decision: RouteDecision) -> Path:
    if decision.route in {"ibm_archive", "vintage_parts"}:
        return repo_root / "satori_shiden_archive" / "data" / "_inbox" / decision.route / decision.source.name
    if decision.route == "greco_design":
        return repo_root / "grecoarmour21" / "docs" / "incoming" / decision.source.name
    return repo_root / "satori_shiden_archive" / "data" / "_inbox" / "unclassified" / decision.source.name
