import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mcp_filesystem as m
class T(unittest.TestCase):
    def test_round_trip(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            root = m.Root(folder)
            root.write("notes/a.txt", "hello")
            self.assertEqual(root.read("notes/a.txt"), "hello")
    def test_escape(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            root = m.Root(folder)
            with self.assertRaises(PermissionError):
                root.read("../secret.txt")
    def test_missing(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(FileNotFoundError):
                m.Root(folder).read("missing.txt")
