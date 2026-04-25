"""Shared fixtures for tests against a local futu-opend gateway.

These tests assume YOU have already started the gateway on the same host:

    ./bin/futu-opend --platform <futunn|moomoo> \\
                     --login-account <account> \\
                     --login-pwd '<password>'

No credentials live in this repo. Tests only talk to 127.0.0.1:11111.
Override with FUTU_OPEND_HOST / FUTU_OPEND_PORT env vars if needed.
"""
from __future__ import annotations

import os
import socket
from contextlib import closing

import pytest


def _gateway_addr() -> tuple[str, int]:
    host = os.environ.get("FUTU_OPEND_HOST", "127.0.0.1")
    port = int(os.environ.get("FUTU_OPEND_PORT", "11111"))
    return host, port


def _gateway_reachable() -> bool:
    host, port = _gateway_addr()
    with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
        s.settimeout(2.0)
        try:
            s.connect((host, port))
        except OSError:
            return False
    return True


requires_gateway = pytest.mark.skipif(
    not _gateway_reachable(),
    reason=(
        "futu-opend gateway not reachable on "
        f"{_gateway_addr()[0]}:{_gateway_addr()[1]} — "
        "start it before running this test"
    ),
)


@pytest.fixture(scope="session")
def gateway_addr() -> tuple[str, int]:
    return _gateway_addr()


@pytest.fixture
def quote_ctx(gateway_addr):
    from futu import OpenQuoteContext

    host, port = gateway_addr
    ctx = OpenQuoteContext(host=host, port=port)
    yield ctx
    ctx.close()
