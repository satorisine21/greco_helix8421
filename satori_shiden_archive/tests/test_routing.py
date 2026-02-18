import unittest
from pathlib import Path

from satori_shiden_archive.src.core.normalize.routing import decide_route, target_path


class RoutingTests(unittest.TestCase):
    def test_ibm_route_detected(self) -> None:
        decision = decide_route(Path('/tmp/new/IBM_ThinkPad_manual.pdf'))
        self.assertEqual(decision.route, 'ibm_archive')
        self.assertGreater(decision.confidence, 0)

    def test_greco_route_detected(self) -> None:
        decision = decide_route(Path('/tmp/new/greco-presentation-outline-v1.md'))
        self.assertEqual(decision.route, 'greco_design')

    def test_target_path_for_greco(self) -> None:
        repo = Path('/workspace/greco_armour21')
        decision = decide_route(Path('/tmp/new/greco-master-brief.md'))
        expected = repo / 'grecoarmour21' / 'docs' / 'incoming' / 'greco-master-brief.md'
        self.assertEqual(target_path(repo, decision), expected)


if __name__ == '__main__':
    unittest.main()
