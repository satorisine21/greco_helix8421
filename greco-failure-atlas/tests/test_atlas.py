import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from atlas import evaluate_case, load_builtin_cases, parse_gbv  # noqa: E402


class TestAtlas(unittest.TestCase):
    def test_builtin_cases_evaluate(self):
        cases = load_builtin_cases(ROOT / 'data' / 'failure_cases.json')
        self.assertGreaterEqual(len(cases), 3)
        report = evaluate_case(cases[0])
        self.assertIn('metrics', report)
        self.assertIn('cascade_risk', report['metrics'])
        self.assertGreaterEqual(report['metrics']['cascade_risk'], 0.0)
        self.assertLessEqual(report['metrics']['cascade_risk'], 1.0)

    def test_gbv_parser_roundtrip(self):
        gbv = ROOT / 'output' / 'tmp_test.gbv'
        gbv.parent.mkdir(parents=True, exist_ok=True)
        gbv.write_text(
            'ALGO Demo\\nVAR risk = 3\\nEVENT shock = 1\\nBAR a -> b : 2\\nBAR b -> c : 1.5\\n',
            encoding='utf-8',
        )
        case = parse_gbv(gbv)
        report = evaluate_case(case)
        self.assertEqual(report['name'], 'Demo')
        self.assertEqual(report['metrics']['edge_count'], 2)

    def test_report_serializable(self):
        cases = load_builtin_cases(ROOT / 'data' / 'failure_cases.json')
        report = evaluate_case(cases[-1])
        payload = json.dumps(report)
        self.assertIn('greco_rework', payload)


if __name__ == '__main__':
    unittest.main()
