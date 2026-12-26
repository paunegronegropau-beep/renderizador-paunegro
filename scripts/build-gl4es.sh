#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REVISION="144d0dc79855b392e5256dd15fb2dbdedb17141a"
NDK_VERSION="${NDK_VERSION:-27.2.12479018}"
ANDROID_HOME="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
[ -n "$ANDROID_HOME" ] || { echo "ANDROID_HOME required" >&2; exit 1; }
NDK_BUILD="$ANDROID_HOME/ndk/$NDK_VERSION/ndk-build"
[ -x "$NDK_BUILD" ] || { echo "NDK missing: $NDK_BUILD" >&2; exit 1; }
TMP_ROOT="${RUNNER_TEMP:-${TMPDIR:-/tmp}}"
mkdir -p "$ROOT/app/src/main/jniLibs/arm64-v8a" "$ROOT/app/src/main/assets/licenses" "$TMP_ROOT/gl4es"
ANGLE_ZIP="$TMP_ROOT/angle.zip"
curl -fLsS --retry 3 https://github.com/abnormalmaps/build-angle/releases/download/angle-bb10246/angle-android-arm64.zip -o "$ANGLE_ZIP"
echo "005916441d314e4e6c81371e9a7911d85a9567029a7bf895d01f8f09b3027b80  $ANGLE_ZIP" | sha256sum -c -
mkdir -p "$TMP_ROOT/angle"; unzip -oq "$ANGLE_ZIP" -d "$TMP_ROOT/angle"
for lib in libEGL_angle.so libGLESv2_angle.so; do
  angle_lib="$TMP_ROOT/angle/arm64/lib/$lib"
  [ -s "$angle_lib" ] || { echo "ANGLE library missing: $angle_lib" >&2; exit 1; }
  readelf -h "$angle_lib" | grep -Eq "Machine:.*AArch64" || { echo "ANGLE library is not AArch64: $angle_lib" >&2; exit 1; }
done
curl -fLsS --retry 3 "https://codeload.github.com/PojavLauncherTeam/gl4es-114-extra/tar.gz/$REVISION" -o "$TMP_ROOT/gl4es.tar.gz"
tar -xzf "$TMP_ROOT/gl4es.tar.gz" -C "$TMP_ROOT/gl4es" --strip-components=1
cp "$TMP_ROOT/gl4es/LICENSE" "$ROOT/app/src/main/assets/licenses/GL4ES-MIT.txt"
python3 - "$TMP_ROOT/gl4es/src/gl/vgpu/shaderconv.c" <<"PY"
from pathlib import Path
import sys
p=Path(sys.argv[1]); s=p.read_text(); marker="#include <stdlib.h>\n"
if "#include <ctype.h>" not in s:
 if marker not in s: raise SystemExit("Missing safe patch point")
 p.write_text(s.replace(marker,marker+"#include <ctype.h>\n",1))
PY
# Keep the GLES override private to this experiment: Zalith's bridge also reads
# LIBGL_GLES as an EGL candidate, so a GLES path there can trigger invalid EGL symbols.
python3 "$ROOT/scripts/patch-gl4es-angle-env.py" "$TMP_ROOT/gl4es"
"$NDK_BUILD" NDK_PROJECT_PATH="$TMP_ROOT/gl4es" APP_BUILD_SCRIPT="$TMP_ROOT/gl4es/Android.mk" APP_ABI=arm64-v8a APP_PLATFORM=android-21 APP_OPTIM=release NDK_LIBS_OUT="$ROOT/app/src/main/jniLibs"
test -s "$ROOT/app/src/main/jniLibs/arm64-v8a/libgl4es_114.so"
# ndk-build owns NDK_LIBS_OUT and can clear it; install ANGLE only after it finishes.
for lib in libEGL_angle.so libGLESv2_angle.so; do
  cp "$TMP_ROOT/angle/arm64/lib/$lib" "$ROOT/app/src/main/jniLibs/arm64-v8a/$lib"
  test -s "$ROOT/app/src/main/jniLibs/arm64-v8a/$lib"
done
