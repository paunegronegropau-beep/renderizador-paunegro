#!/usr/bin/env bash
set -euo pipefail

readonly SOURCE_URL="https://github.com/PojavLauncherTeam/gl4es-114-extra.git"
readonly PINNED_COMMIT="144d0dc79855b392e5256dd15fb2dbdedb17141a"
readonly ABI="arm64-v8a"
readonly API="26"
readonly ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly SOURCE_DIR="${GL4ES_SOURCE_DIR:-${RUNNER_TEMP:-/tmp}/paunegro-gl4es-source}"
readonly BUILD_DIR="${GL4ES_BUILD_DIR:-${RUNNER_TEMP:-/tmp}/paunegro-gl4es-build}"
readonly OUT_DIR="${ROOT}/app/src/main/jniLibs/${ABI}"

: "${ANDROID_NDK_HOME:?ANDROID_NDK_HOME must point to an installed Android NDK}"
test -x "${ANDROID_NDK_HOME}/ndk-build" || { echo "Missing Android ndk-build" >&2; exit 2; }

if [[ ! -d "${SOURCE_DIR}/.git" ]]; then
  rm -rf "${SOURCE_DIR}"
  git clone --filter=blob:none --no-checkout "${SOURCE_URL}" "${SOURCE_DIR}"
  git -C "${SOURCE_DIR}" fetch --depth 1 origin "${PINNED_COMMIT}"
  git -C "${SOURCE_DIR}" checkout --detach FETCH_HEAD
fi
actual="$(git -C "${SOURCE_DIR}" rev-parse HEAD)"
[[ "${actual}" == "${PINNED_COMMIT}" ]] || {
  echo "Wrong GL4ES revision: expected ${PINNED_COMMIT}, got ${actual}" >&2
  exit 3
}
cmp -s "${ROOT}/third_party/licenses/GL4ES-LICENSE.txt" "${SOURCE_DIR}/LICENSE" || {
  echo "Checked-in GL4ES license does not match the pinned source" >&2
  exit 3
}
mkdir -p "${ROOT}/app/src/main/assets/third_party"
install -m 0644 "${SOURCE_DIR}/LICENSE" "${ROOT}/app/src/main/assets/third_party/GL4ES-LICENSE.txt"

mkdir -p "${BUILD_DIR}/obj" "${BUILD_DIR}/libs" "${OUT_DIR}"
# Use the exact upstream Android.mk so Pojav-specific sources and export flags are retained.
printf 'APP_ABI := arm64-v8a\nAPP_PLATFORM := android-26\nAPP_OPTIM := release\n' > "${BUILD_DIR}/Application.mk"
"${ANDROID_NDK_HOME}/ndk-build" -j"${BUILD_JOBS:-2}" \
  NDK_PROJECT_PATH=null \
  APP_BUILD_SCRIPT="${SOURCE_DIR}/Android.mk" \
  NDK_APPLICATION_MK="${BUILD_DIR}/Application.mk" \
  NDK_OUT="${BUILD_DIR}/obj" \
  NDK_LIBS_OUT="${BUILD_DIR}/libs"
source_lib="${BUILD_DIR}/libs/${ABI}/libgl4es_114.so"
test -s "${source_lib}" || { echo "Missing compiled library: ${source_lib}" >&2; exit 4; }
install -m 0644 "${source_lib}" "${OUT_DIR}/libgl4es_114.so"

readelf_bin="${ANDROID_NDK_HOME}/toolchains/llvm/prebuilt/linux-x86_64/bin/llvm-readelf"
if [[ -x "${readelf_bin}" ]]; then
  header="$("${readelf_bin}" -h "${OUT_DIR}/libgl4es_114.so")"
  grep -q 'AArch64' <<<"${header}" || { echo 'GL4ES output is not AArch64' >&2; exit 5; }
fi
printf 'Built pinned GL4ES %s for %s: %s\n' "${actual}" "${ABI}" "${OUT_DIR}/libgl4es_114.so"
