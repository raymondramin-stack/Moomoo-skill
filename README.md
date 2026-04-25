# Moomoo / Futu API

Python project set up against the [Futu OpenAPI](https://futuapi.com) SDK
(`futu-api` on PyPI).

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Verify

```bash
python check_install.py
```

## OpenD gateway

The SDK talks to a local **Futu OpenD** gateway (defaults to
`127.0.0.1:11111`). Download it from the Futu/Moomoo site and start it
before issuing quote or trade calls. See the upstream docs at
<https://openapi.futunn.com/futu-api-doc/en/quick/env.html>.
