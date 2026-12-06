import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from hb_build import build


class BuildTest(unittest.TestCase):
    def test_wrong_extension_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = root / "hello.txt"
            source.write_text("not code")
            with self.assertRaises(ValueError):
                build("pico", source, root, root / "output")
            self.assertFalse((root / "output").exists())

    def test_existing_output_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = root / "hello.asm"
            source.write_text("db 1")
            out = root / "output"
            out.mkdir()
            sentinel = out / "keep"
            sentinel.write_text("unchanged")
            with self.assertRaises(FileExistsError):
                build("mellivora", source, root, out)
            self.assertEqual(sentinel.read_text(), "unchanged")

    def test_missing_tool_does_not_publish_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = root / "hello.asm"
            source.write_text("db 1")
            out = root / "output"
            with self.assertRaises(FileNotFoundError):
                build("mellivora", source, root, out)
            self.assertFalse((out / "build-result.json").exists())


if __name__ == "__main__":
    unittest.main()
