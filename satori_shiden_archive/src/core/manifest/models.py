from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class HashInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sha256: str
    phash: Optional[str] = None
    size_bytes: int


class DedupeInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    canonical_id: Optional[str] = None
    variant_of: Optional[str] = None
    similarity_score: Optional[float] = None


class WitnessInfo(BaseModel):
    model_config = ConfigDict(extra="allow")

    run_id: str
    tool_versions: Dict[str, str]
    command: str
    git_commit: str
    context: Dict[str, Any] = Field(default_factory=dict)


class DerivativeInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    thumb_path: Optional[str] = None
    preview_path: Optional[str] = None
    extracted_text_path: Optional[str] = None


class OcrInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    enabled: bool = False
    engine: Optional[str] = None
    language: Optional[str] = None


class AssetManifest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str
    original_path: str
    ingest_time_utc: datetime
    media_type: str
    tags: List[str] = Field(default_factory=list)
    collection: str
    location: Optional[str] = None
    notes: str = ""
    hashes: HashInfo
    dedupe: DedupeInfo = Field(default_factory=DedupeInfo)
    witness: WitnessInfo
    derivatives: DerivativeInfo = Field(default_factory=DerivativeInfo)
    ocr: Optional[OcrInfo] = None

    def to_serializable_dict(self) -> Dict[str, Any]:
        return self.model_dump(mode="json")
