import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RendererConfigTests(unittest.TestCase):
    def test_is_distinct_angle_batch_fps_renderer_and_keeps_angle_loader(self):
        resources = ET.parse(ROOT / "app/src/main/res/values/strings.xml").getroot()
        app_name = resources.findtext("string[@name='app_name']")
        escaped_config = resources.findtext("string[@name='config']")
        config = json.loads(json.loads('"' + escaped_config + '"'))
        gradle = (ROOT / "app/build.gradle.kts").read_text(encoding="utf-8")
        app_id = re.search(r'applicationId\s*=\s*"([^"]+)"', gradle).group(1)

        self.assertEqual(app_name, "Paunegro ANGLE + GL4ES (FPS test)")
        self.assertEqual(app_id, "com.movtery.zalithplugin.renderer.paunegro.gl4es.angle.batchfps")
        self.assertNotEqual(app_id, "com.movtery.zalithplugin.renderer.paunegro.gl4es.angle")
        self.assertEqual(config["displayName"], "Paunegro ANGLE + GL4ES 1.8.9 (FPS test: LIBGL_BATCH=1)")
        self.assertEqual(config["rendererId"], "opengles3")
        self.assertEqual(config["rendererGLPath"], "**|libgl4es_114.so")
        self.assertEqual(config["rendererEGLPath"], "**|libEGL_angle.so")
        self.assertEqual(config["dlopenLibPaths"], ["**|libGLESv2_angle.so", "**|libEGL_angle.so"])
        self.assertEqual(
            config["env"],
            [
                {"type": "NormalEnv", "key": "LIBGL_EGL", "value": "**|libEGL_angle.so"},
                {"type": "NormalEnv", "key": "PAUNEGRO_ANGLE_GLES", "value": "**|libGLESv2_angle.so"},
                {"type": "NormalEnv", "key": "LIBGL_BATCH", "value": "1"},
                {"type": "NormalEnv", "key": "LIBGL_ES", "value": "2"},
                {"type": "NormalEnv", "key": "LIBGL_GL", "value": "21"},
            ],
        )
        keys = [entry["key"] for entry in config["env"]]
        self.assertEqual(len(keys), len(set(keys)), "environment keys must not conflict")
        self.assertNotIn("LIBGL_GLES", keys, "keep the launcher-sensitive GLES override private")


if __name__ == "__main__":
    unittest.main()
