"""Smoke tests: prove gateway is up and SDK can handshake."""
from __future__ import annotations

import socket
from contextlib import closing

from .conftest import requires_gateway


def test_gateway_tcp_open(gateway_addr):
    host, port = gateway_addr
    with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
        s.settimeout(2.0)
        s.connect((host, port))


@requires_gateway
def test_sdk_can_open_quote_context(quote_ctx):
    state, data = quote_ctx.get_global_state()
    assert state == 0, f"get_global_state RET_OK expected, got {state}: {data}"
    print("global_state:", data)


@requires_gateway
def test_sdk_market_state(quote_ctx):
    from futu import Market

    state, data = quote_ctx.get_market_state([Market.HK, Market.US])
    assert state == 0, f"get_market_state failed: {data}"
    print(data)
