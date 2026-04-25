# Moomoo / Futu API

Full Futu/Moomoo OpenAPI stack:

- **Gateway** — `futu-opend-rs` 1.4.92 (Rust reimplementation of Futu OpenD,
  protocol-compatible with the official C++ build). Ships `futu-opend`,
  `futu-mcp`, and `futucli`.
- **Client SDK** — `futu-api` (Python) from <https://futuapi.com>.

## Install

### Gateway (futu-opend-rs)

On macOS the upstream install is one line via the Homebrew tap:

```bash
brew install futuleaf/tap/futu-opend-rs
```

On Linux (or anywhere without brew) this repo vendors the release directly
into `bin/`. To re-fetch / upgrade:

```bash
./scripts/install-futu-opend-rs.sh
```

The script downloads the official tarball from `futuapi.com`, verifies its
SHA-256 against the Homebrew formula, and installs `futu-opend`, `futu-mcp`,
and `futucli` into `./bin`. Example configs land in
`share/futu-opend-rs/examples/`.

Verify:

```bash
./bin/futu-opend --version
./bin/futucli   --version
./bin/futu-mcp  --version
```

### Python client SDK

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python check_install.py
```

## Run the gateway

```bash
./bin/futu-opend --login-account <account> --login-pwd <password>
```

Default listener is `127.0.0.1:11111` (FTAPI TCP) — that's what the Python
SDK connects to. Pass `--rest-port` / `--grpc-port` to enable the REST and
gRPC interfaces. See `share/futu-opend-rs/examples/futu-opend.toml` for a
complete config and `share/doc/futu-opend-rs/README.md` for the full
upstream docs.

For moomoo accounts (US/SG/AU/JP/CA):

```bash
./bin/futu-opend --platform moomoo \
                 --login-account <account> \
                 --login-pwd '<password>'
```

Avoid passing the password on the command line on shared hosts — use
`--login-pwd-md5 <md5>` or `--login-pwd-file <path>` instead. The CLI
flag form ends up in `ps` and shell history.

## Run the tests

Tests live in `tests/` and connect to whatever gateway is reachable on
`127.0.0.1:11111` (override with `FUTU_OPEND_HOST` / `FUTU_OPEND_PORT`).
**No credentials live in this repo** — start the gateway yourself first.

```bash
./run-tests.sh                    # full suite
./run-tests.sh tests/test_smoke.py        # just the connectivity smoke
./run-tests.sh tests/test_quotes.py -k snapshot
```

Trade-side tests (`tests/test_account.py::test_positions`) skip unless
you export the trade-unlock password as an env var:

```bash
export FUTU_TRADE_PWD_MD5="$(printf '%s' '<your trade pwd>' | md5sum | awk '{print $1}')"
./run-tests.sh tests/test_account.py
```

Recommended SSH-from-iPad workflow:

1. Spin up a VPS in HK / SG / TYO (close to Futu/moomoo servers).
2. SSH in (Blink Shell / Termius / a-Shell).
3. `git clone` this repo, run `./scripts/install-futu-opend-rs.sh`.
4. Start the gateway in one tmux pane (you type the password — nobody
   else sees it).
5. Run `./run-tests.sh` in another pane.

## License

`futu-opend-rs` ships under a proprietary "free to use, no modification, no
redistribution" license — see `share/doc/futu-opend-rs/LICENSE`.
