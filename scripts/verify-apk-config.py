import json,re,sys
lines=open(sys.argv[1],encoding='utf-8').read().splitlines()
starts=[i for i,l in enumerate(lines) if re.match(r'^\s*resource\s+0x[0-9a-fA-F]+\s+string/config(?:\s|$)',l)]
if len(starts)!=1: raise SystemExit('Expected exactly one compiled string/config')
values=[]
for l in lines[starts[0]+1:]:
 if re.match(r'^\s*(?:resource\s+0x|type\s+)',l): break
 m=re.match(r'^\s*\([^)]*\)\s+"(.*)"(?:\s+src=.*)?$',l)
 if m: values.append(m.group(1))
expected={"displayName":"Paunegro ANGLE + GL4ES 1.8.9","rendererId":"opengles3","rendererGLPath":"**|libgl4es_114.so","rendererEGLPath":"**|libEGL_angle.so","dlopenLibPaths":["**|libGLESv2_angle.so","**|libEGL_angle.so"],"env":[{"type":"NormalEnv","key":"LIBGL_EGL","value":"**|libEGL_angle.so"},{"type":"NormalEnv","key":"LIBGL_GLES","value":"**|libGLESv2_angle.so"},{"type":"NormalEnv","key":"LIBGL_ES","value":"2"},{"type":"NormalEnv","key":"LIBGL_GL","value":"21"}],"minMCVer":"1.8.9","maxMCVer":"1.8.9"}
for raw in values:
 if json.loads(raw)!=expected: raise SystemExit('Unexpected APK renderer config')
print('Compiled ANGLE config verified')
