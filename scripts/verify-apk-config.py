import json
import re
import sys

lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
starts = [i for i, line in enumerate(lines) if re.match(r"^\s*resource\s+0x[0-9a-fA-F]+\s+string/config(?:\s|$)", line)]
if len(starts) != 1:
    raise SystemExit(f"Expected exactly one compiled string/config, found {len(starts)}")

values = []
for line in lines[starts[0] + 1:]:
    if re.match(r"^\s*(?:resource\s+0x|type\s+)", line):
        break
    # aapt2 appends a separate (Raw: ...) field; capture only the first quoted value.
    match = re.match(r"^\s*\([^)]*\)\s+(\"(?:\\\\.|[^\"\\\\])*\")", line)
    if match:
        values.append(json.loads(match.group(1)))
if len(values) != 1:
    raise SystemExit(f"Expected one compiled config value, found {len(values)}")

expected = {"displayName":"Paunegro ANGLE + GL4ES 1.8.9","rendererId":"opengles3","rendererGLPath":"**|libgl4es_114.so","rendererEGLPath":"**|libEGL_angle.so","dlopenLibPaths":["**|libGLESv2_angle.so","**|libEGL_angle.so"],"env":[{"type":"NormalEnv","key":"LIBGL_EGL","value":"**|libEGL_angle.so"},{"type":"NormalEnv","key":"LIBGL_GLES","value":"**|libGLESv2_angle.so"},{"type":"NormalEnv","key":"LIBGL_ES","value":"2"},{"type":"NormalEnv","key":"LIBGL_GL","value":"21"}],"minMCVer":"1.8.9","maxMCVer":"1.8.9"}
try:
    actual = json.loads(values[0])
except json.JSONDecodeError as exc:
    raise SystemExit(f"Compiled config is not valid JSON: {exc}; captured value={values[0]!r}")
if actual != expected:
    raise SystemExit("Unexpected APK renderer config")
print("Compiled ANGLE config verified")