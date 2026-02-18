from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

import imagehash


@dataclass
class DedupeGroup:
    canonical_id: str
    variants: List[str]
    scores: Dict[str, float]


def hamming_distance(hash_a: str, hash_b: str) -> int:
    return imagehash.hex_to_hash(hash_a) - imagehash.hex_to_hash(hash_b)


def group_by_phash(phashes: Dict[str, str], threshold: int) -> List[DedupeGroup]:
    seen = set()
    groups: List[DedupeGroup] = []
    for asset_id, phash in phashes.items():
        if asset_id in seen:
            continue
        canonical_id = asset_id
        group = DedupeGroup(canonical_id=canonical_id, variants=[], scores={})
        for other_id, other_hash in phashes.items():
            if other_id == asset_id or other_id in seen:
                continue
            distance = hamming_distance(phash, other_hash)
            if distance <= threshold:
                group.variants.append(other_id)
                group.scores[other_id] = float(distance)
                seen.add(other_id)
        seen.add(asset_id)
        groups.append(group)
    return groups
