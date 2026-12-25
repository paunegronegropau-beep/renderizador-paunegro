#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REVISION="144d0dc79855b392e5256dd15fb2dbdedb17141a"
NDK_VERSION="${NDK_VERSION:-27.2.12479018}"
ANDROID_HOME="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"

if [[ -z "$ANDROID_HOME" ]]; then
  echo "ANDROID_HOME/ANDROID_SDK_ROOT is not set" >&2
  exit 1
fi
NDK_BUILD="$ANDROID_HOME/ndk/$NDK_VERSION/ndk-build"
if [[ ! -x "$NDK_BUILD" ]]; then
  echo "Android NDK $NDK_VERSION not found at $NDK_BUILD" >&2
  exit 1
fi

TMP_ROOT="${RUNNER_TEMP:-${TMPDIR:-/tmp}}"
SOURCE_DIR="$TMP_ROOT/paunegro-gl4es-114-extra"
ARCHIVE="$TMP_ROOT/paunegro-gl4es-114-extra.tar.gz"
mkdir -p "$SOURCE_DIR" "$ROOT/app/src/main/jniLibs/arm64-v8a" "$ROOT/app/src/main/assets/licenses"
curl --fail --location --silent --show-error --retry 3 \
  "https://codeload.github.com/PojavLauncherTeam/gl4es-114-extra/tar.gz/$REVISION" \
  --output "$ARCHIVE"
tar -xzf "$ARCHIVE" -C "$SOURCE_DIR" --strip-components=1
test -s "$SOURCE_DIR/Android.mk"
test -s "$SOURCE_DIR/LICENSE"
cp "$SOURCE_DIR/LICENSE" "$ROOT/app/src/main/assets/licenses/GL4ES-MIT.txt"

# The pinned upstream snapshot calls isdigit() without declaring it. Current NDK Clang
# rejects that implicit declaration, so this local build-only patch adds the standard header.
python3 - "$SOURCE_DIR/src/gl/vgpu/shaderconv.c" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
source = path.read_text()
if "#include <ctype.h>" not in source:
    marker = "#include <stdlib.h>\n"
    if marker not in source:
        raise SystemExit("Expected upstream include marker was not found; refusing an unsafe patch")
    path.write_text(source.replace(marker, marker + "#include <ctype.h>\n", 1))
PY

# Diagnostic only: report native initialization stages without creating or changing a context.
python3 - "$SOURCE_DIR/src/gl/init.c" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
def once(old, new):
    global s
    if s.count(old) != 1:
        raise SystemExit('Diagnostic patch anchor missing or duplicated: ' + old[:50])
    s = s.replace(old, new, 1)
once('#include <stdio.h>\n', '#include <stdio.h>\n#include <stdlib.h>\n')
once('static int inited = 0;', 'static int inited = 0;\n\n__attribute__((constructor)) static void paunegro_diag_loaded(void) {\n    fprintf(stderr, "[PaunegroDiag] library constructor reached\\n");\n    fflush(stderr);\n}')
once('void initialize_gl4es() {', 'void initialize_gl4es() {\n    fprintf(stderr, "[PaunegroDiag] initialize_gl4es entered\\n");\n    fflush(stderr);')
once('    load_libs();', '    fprintf(stderr, "[PaunegroDiag] before load_libs\\n"); fflush(stderr);\n    load_libs();\n    fprintf(stderr, "[PaunegroDiag] after load_libs\\n"); fflush(stderr);')
once('    GetHardwareExtensions(gl4es_notest);', '    fprintf(stderr, "[PaunegroDiag] before hardware extensions\\n"); fflush(stderr);\n    GetHardwareExtensions(gl4es_notest);\n    fprintf(stderr, "[PaunegroDiag] after hardware extensions\\n"); fflush(stderr);')
once('    gl_init();', '    fprintf(stderr, "[PaunegroDiag] before gl_init\\n"); fflush(stderr);\n    gl_init();\n    fprintf(stderr, "[PaunegroDiag] after gl_init\\n"); fflush(stderr);')
p.write_text(s)
PY

"$NDK_BUILD" \
  NDK_PROJECT_PATH="$SOURCE_DIR" \
  APP_BUILD_SCRIPT="$SOURCE_DIR/Android.mk" \
  APP_ABI=arm64-v8a \
  APP_PLATFORM=android-21 \
  APP_OPTIM=release \
  NDK_LIBS_OUT="$ROOT/app/src/main/jniLibs"

LIB="$ROOT/app/src/main/jniLibs/arm64-v8a/libgl4es_114.so"
test -s "$LIB"
readelf -h "$LIB" | grep -Eq 'Machine:.*AArch64'
echo "Built arm64-v8a GL4ES from pinned revision $REVISION"
