import json, re, sys
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
starts = [i for i, line in enumerate(lines) if re.match(r"^\s*resource\s+0x[0-9a-fA-F]+\s+string/config(?:\s|$)", line)]
if len(starts) != 1:
    raise SystemExit(f"Expected exactly one string/config; found {len(starts)}")
values = []
for line in lines[starts[0] + 1:]:
    if re.match(r"^\s*(?:resource\s+0x|type\s+)", line):
        break
    m = re.match(r'^\s*\([^)]*\)\s+"(.*)"(?:\s+src=.*)?$', line)
    if m:
        values.append(m.group(1))
if not values:
    raise SystemExit("No string/config value found in APK")
expected = {"displayName": "Paunegro GL4ES Diagnostico", "rendererId": "opengles2", "rendererGLPath": "**|libgl4es_114.so", "rendererEGLPath": "libEGL.so", "dlopenLibPaths": [], "env": [], "minMCVer": "1.8.9", "maxMCVer": "1.8.9"}
for raw in values:
    try:
        config = json.loads(raw)
    except json.JSONDecodeError as e:
        raise SystemExit(f"APK config is invalid JSON: {e}")
    if config != expected:
        raise SystemExit(f"Unexpected APK config: {config!r}")
print(f"Validated {len(values)} compiled JSON config value(s) in APK")
