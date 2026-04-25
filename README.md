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

The script downloads the official tarball from `futuapi.com`, verifies it
against the upstream `.sha256` sidecar, and installs `futu-opend`,
`futu-mcp`, and `futucli` into `./bin`. Example configs land in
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

## License

`futu-opend-rs` ships under a proprietary "free to use, no modification, no
redistribution" license — see `share/doc/futu-opend-rs/LICENSE`.
