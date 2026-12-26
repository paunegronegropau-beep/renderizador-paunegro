import importlib.util
import tempfile
import unittest
from pathlib import Path

PATCHER = Path(__file__).resolve().parents[1] / "scripts" / "patch-gl4es-angle-env.py"
SPEC = importlib.util.spec_from_file_location("angle_patcher", PATCHER)
patcher = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(patcher)


class AngleLoaderPatchTests(unittest.TestCase):
    def make_source(self, root, gles_line):
        loader = Path(root) / "src" / "gl" / "loader.c"
        loader.parent.mkdir(parents=True)
        loader.write_text(
            "void load_libs() {\n"
            f" {gles_line}\n"
            ' const char *egl_override = GetEnvVar("LIBGL_EGL");\n'
            "}\n",
            encoding="utf-8",
        )
        return loader

    def test_redirects_only_gles_and_preserves_egl(self):
        with tempfile.TemporaryDirectory() as tmp:
            loader = self.make_source(tmp, patcher.OLD)
            patcher.patch_loader(Path(tmp))
            text = loader.read_text(encoding="utf-8")
            self.assertIn(patcher.NEW, text)
            self.assertNotIn(patcher.OLD, text)
            self.assertIn(patcher.EGL, text)

    def test_fails_closed_if_upstream_marker_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            loader = self.make_source(tmp, 'const char *gles_override = GetEnvVar("OTHER");')
            before = loader.read_text(encoding="utf-8")
            with self.assertRaises(SystemExit):
                patcher.patch_loader(Path(tmp))
            self.assertEqual(before, loader.read_text(encoding="utf-8"))

    def test_fails_closed_if_upstream_marker_is_duplicated(self):
        with tempfile.TemporaryDirectory() as tmp:
            loader = self.make_source(tmp, patcher.OLD + "\n " + patcher.OLD)
            before = loader.read_text(encoding="utf-8")
            with self.assertRaises(SystemExit):
                patcher.patch_loader(Path(tmp))
            self.assertEqual(before, loader.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
