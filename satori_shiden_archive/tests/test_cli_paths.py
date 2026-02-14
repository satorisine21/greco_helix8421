import tempfile
import unittest
from pathlib import Path

from satori_shiden_archive.src.core.pathing import (
    asset_path_for_id_with_ext,
    bucket_dir,
    locate_asset_path,
    manifest_path_for_id,
)


class PathingTests(unittest.TestCase):
    def test_manifest_path_is_extension_independent(self) -> None:
        store = Path('/tmp/store')
        asset_id = 'a' * 64
        expected = store / 'aa' / 'aa' / f'{asset_id}.json'
        self.assertEqual(manifest_path_for_id(store, asset_id), expected)

    def test_asset_path_uses_lowercase_extension(self) -> None:
        store = Path('/tmp/store')
        asset_id = 'b' * 64
        expected = bucket_dir(store, asset_id) / f'{asset_id}.jpg'
        self.assertEqual(asset_path_for_id_with_ext(store, asset_id, '.JPG'), expected)

    def test_locate_asset_path_ignores_manifest_file(self) -> None:
        asset_id = 'c' * 64
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            bucket = root / asset_id[:2] / asset_id[2:4]
            bucket.mkdir(parents=True)
            (bucket / f'{asset_id}.json').write_text('{}', encoding='utf-8')
            image = bucket / f'{asset_id}.png'
            image.write_bytes(b'abc')
            self.assertEqual(locate_asset_path(root, asset_id), image)


if __name__ == '__main__':
    unittest.main()
