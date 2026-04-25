#!/usr/bin/env bash
# Run the test suite. Assumes futu-opend is already running locally and
# logged in. No credentials live in this repo.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "${ROOT}"

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
  .venv/bin/pip install -q --upgrade pip
  .venv/bin/pip install -q -r requirements.txt
fi

HOST="${FUTU_OPEND_HOST:-127.0.0.1}"
PORT="${FUTU_OPEND_PORT:-11111}"

echo "==> Probing gateway at ${HOST}:${PORT}"
if ! timeout 3 bash -c "exec 3<>/dev/tcp/${HOST}/${PORT}" 2>/dev/null; then
  echo "ERROR: futu-opend not reachable at ${HOST}:${PORT}" >&2
  echo "Start it first, e.g.:" >&2
  echo "  ./bin/futu-opend --platform moomoo --login-account <acct> --login-pwd '<pwd>'" >&2
  exit 1
fi
echo "==> Gateway reachable"

exec .venv/bin/pytest "$@"
