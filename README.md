# Paunegro GL4ES Renderer (experimental)

Standalone Android renderer-plugin APK for Zalith Launcher 2 / its FCL-compatible legacy renderer-plugin parser. This is not a Minecraft mod. It targets `arm64-v8a` and builds GL4ES from the official PojavLauncherTeam source; no prebuilt third-party binary is downloaded.

## Source and build provenance

- Native renderer source: [`PojavLauncherTeam/gl4es-114-extra`](https://github.com/PojavLauncherTeam/gl4es-114-extra), pinned commit `144d0dc79855b392e5256dd15fb2dbdedb17141a` (archived upstream repository; MIT; notice in `third_party/licenses/GL4ES-LICENSE.txt`).
- Launcher V1 metadata format: Zalith Launcher 2's `RendererPluginManager` (`fclPlugin`, `renderer`, `des`, `pojavEnv`).
- GitHub Actions installs JDK 17, Android SDK 35, NDK `27.2.12479018`, compiles GL4ES with the Android NDK, then runs Gradle 8.9 `:app:assembleDebug` and checks the APK contents.
- CI artifact name: `paunegro-gl4es-renderer-arm64-debug`.

## Experimental setting

The launcher plugin experimentally sets `LIBGL_BATCH=1` in `pojavEnv`. Upstream GL4ES documentation says this attempts to merge some consecutive draw calls, for arrays in its documented range; it does **not** establish a performance gain on this Mali-G57 device, and may expose rendering bugs. This V1 metadata is always-on while this plugin is selected; turn it off by switching back to the launcher's built-in GL4ES renderer or uninstalling this plugin. No FPS improvement is promised.

## Important validation / compatibility caveat

The manifest requests `opengles2:libgl4es_114.so:libEGL.so`. The V1 parser preserves the simple EGL name `libEGL.so` for platform resolution. This project does not include a private EGL implementation. CI checks the metadata and GL4ES library, **not** successful EGL loading or a game launch. Treat this first APK as an integration experiment until it has been tested on the target phone.

## Run locally

Requires Android SDK/NDK, Git, JDK 17 and Gradle 8.9. Set `ANDROID_NDK_HOME`; optionally set `ANDROID_SDK_ROOT`, `CMAKE`, `GL4ES_SOURCE_DIR`, `GL4ES_BUILD_DIR`, `BUILD_JOBS`.

```sh
bash scripts/build-gl4es.sh
gradle --no-daemon :app:assembleDebug
```

The script checks the exact source commit and places the ARM64 library under `app/src/main/jniLibs/arm64-v8a/`. Build output is ignored by Git. To get a tested artifact, push this directory to the authorized repository and inspect the GitHub Actions run/artifact; no APK is claimed to exist until that CI run succeeds.
