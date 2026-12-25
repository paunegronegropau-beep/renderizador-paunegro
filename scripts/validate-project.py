#!/usr/bin/env python3
"""Fail-closed static checks for the Android renderer plugin project."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
manifest = root / "app/src/main/AndroidManifest.xml"
ns = "{http://schemas.android.com/apk/res/android}"
app = ET.parse(manifest).getroot().find("application")
if app is None:
    raise SystemExit("FAIL: manifest has no application")
meta = {item.attrib.get(ns + "name"): item.attrib.get(ns + "value") for item in app.findall("meta-data")}
expected = {
    "fclPlugin": "true",
    "renderer": "opengles2:libgl4es_114.so:libEGL.so",
    "pojavEnv": "LIBGL_BATCH=1",
}
for key, value in expected.items():
    if meta.get(key) != value:
        raise SystemExit(f"FAIL: manifest metadata {key!r}: expected {value!r}, got {meta.get(key)!r}")

build_gradle = (root / "app/build.gradle").read_text()
for fragment in ("arm64-v8a", "useLegacyPackaging true", "com.movtery.zalithplugin.renderer"):
    if fragment not in build_gradle:
        raise SystemExit(f"FAIL: app/build.gradle missing {fragment!r}")
script = (root / "scripts/build-gl4es.sh").read_text()
commit = "144d0dc79855b392e5256dd15fb2dbdedb17141a"
if commit not in script or "PojavLauncherTeam/gl4es-114-extra.git" not in script:
    raise SystemExit("FAIL: source URL or pinned upstream commit missing")
license_path = root / "third_party/licenses/GL4ES-LICENSE.txt"
asset_license = root / "app/src/main/assets/third_party/GL4ES-LICENSE.txt"
if not license_path.is_file() or "Copyright (c) 2016-2018 Sebastien Chevalier" not in license_path.read_text():
    raise SystemExit("FAIL: upstream GL4ES MIT notice missing")
if not asset_license.is_file() or asset_license.read_bytes() != license_path.read_bytes():
    raise SystemExit("FAIL: APK asset license does not match the upstream license")
print("PASS: V1 metadata, ARM64 package config, pinned upstream, and MIT notice")
print("NOTE: this static check does not prove EGL loading or game compatibility")
