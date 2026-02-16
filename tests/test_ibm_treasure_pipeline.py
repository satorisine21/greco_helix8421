from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


def _load_pipeline_module():
    pipeline_path = (
        Path(__file__).resolve().parents[1] / "ibm-treasure-pipeline" / "pipeline.py"
    )
    spec = spec_from_file_location("ibm_treasure_pipeline", pipeline_path)
    module = module_from_spec(spec)
    assert spec and spec.loader
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_pipeline_build_records_from_sample_fixtures():
    module = _load_pipeline_module()
    sample_dir = Path(__file__).resolve().parents[1] / "ibm-treasure-pipeline" / "samples"

    records = module.build_records(sample_dir)

    assert len(records) >= 2
    assert any("ibm" in record.tags for record in records)
