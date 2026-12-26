#!/usr/bin/env python3
"""Apply the experimental, fail-closed GL4ES ANGLE loader patch."""
from pathlib import Path
import sys

OLD = 'const char *gles_override = GetEnvVar("LIBGL_GLES");'
NEW = 'const char *gles_override = GetEnvVar("PAUNEGRO_ANGLE_GLES");'
EGL = 'const char *egl_override = GetEnvVar("LIBGL_EGL");'


def patch_loader(source_root: Path) -> Path:
    loader = source_root / "src" / "gl" / "loader.c"
    if not loader.is_file():
        raise SystemExit(f"Expected GL4ES loader not found: {loader}")
    source = loader.read_text(encoding="utf-8")
    occurrences = source.count(OLD)
    if occurrences != 1:
        raise SystemExit(
            f"Expected exactly one upstream LIBGL_GLES loader marker; found {occurrences}. "
            "Refusing to patch an unknown GL4ES source layout."
        )
    if EGL not in source:
        raise SystemExit("Expected LIBGL_EGL loader override is missing; refusing unsafe patch")
    patched = source.replace(OLD, NEW, 1)
    if OLD in patched or patched.count(NEW) != 1 or EGL not in patched:
        raise SystemExit("Post-patch GL4ES loader verification failed")
    loader.write_text(patched, encoding="utf-8")
    return loader


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: patch-gl4es-angle-env.py <gl4es-source-root>")
    result = patch_loader(Path(sys.argv[1]))
    print(f"Patched ANGLE GLES override in {result}; LIBGL_EGL remains unchanged")
