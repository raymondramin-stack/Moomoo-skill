#!/usr/bin/env bash
# Mirror of the futuleaf/tap/futu-opend-rs Homebrew formula for non-brew hosts.
# Downloads the official release tarball, verifies its SHA-256, and installs
# futu-opend / futu-mcp / futucli into ./bin.
set -euo pipefail

VERSION="1.4.92"
BASE_URL="https://futuapi.com/releases/rs-v${VERSION}"

case "$(uname -s)-$(uname -m)" in
  Linux-x86_64)   ASSET="futu-opend-rs-${VERSION}-linux-x86_64.tar.gz"
                  SHA256="ca0cf72a2d5761763b08c1ce1f9a0018ffeadb498286cafb925b90ceb06859b6" ;;
  Linux-aarch64)  ASSET="futu-opend-rs-${VERSION}-linux-aarch64.tar.gz"
                  SHA256="" ;;
  Darwin-arm64)   ASSET="futu-opend-rs-${VERSION}-macos-arm64.tar.gz"
                  SHA256="" ;;
  Darwin-x86_64)  ASSET="futu-opend-rs-${VERSION}-macos-x86_64.tar.gz"
                  SHA256="" ;;
  *)              echo "Unsupported platform: $(uname -s)-$(uname -m)" >&2
                  exit 1 ;;
esac

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${ROOT}/vendor"
mkdir -p "${WORK}" "${ROOT}/bin" "${ROOT}/share/futu-opend-rs/examples" "${ROOT}/share/doc/futu-opend-rs"

cd "${WORK}"
curl -fsSL --retry 4 --retry-all-errors --retry-delay 2 -o "${ASSET}" "${BASE_URL}/${ASSET}"

if [[ -n "${SHA256}" ]]; then
  echo "${SHA256}  ${ASSET}" | sha256sum -c -
else
  echo "warning: no pinned sha256 for $(uname -s)-$(uname -m); skipping verification" >&2
fi

rm -rf extracted && mkdir extracted
tar -xzf "${ASSET}" -C extracted
SRC="$(find extracted -maxdepth 1 -mindepth 1 -type d | head -1)"

install -m 0755 "${SRC}/futu-opend" "${ROOT}/bin/"
install -m 0755 "${SRC}/futu-mcp"   "${ROOT}/bin/"
install -m 0755 "${SRC}/futucli"    "${ROOT}/bin/"
cp "${SRC}/examples/"* "${ROOT}/share/futu-opend-rs/examples/"
cp "${SRC}/README.md" "${SRC}/LICENSE" "${SRC}/CHANGELOG.md" "${ROOT}/share/doc/futu-opend-rs/"

echo "Installed futu-opend-rs ${VERSION} into ${ROOT}/bin"
"${ROOT}/bin/futu-opend" --version
