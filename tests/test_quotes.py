"""Read-only quote tests. No orders, no money movement."""
from __future__ import annotations

from .conftest import requires_gateway


@requires_gateway
def test_market_snapshot(quote_ctx):
    state, data = quote_ctx.get_market_snapshot(["HK.00700", "US.AAPL"])
    assert state == 0, f"snapshot failed: {data}"
    assert len(data) == 2
    print(data[["code", "last_price", "update_time"]])


@requires_gateway
def test_kline_snapshot(quote_ctx):
    from futu import KLType, AuType

    state, data, page_key = quote_ctx.request_history_kline(
        "HK.00700",
        start="2026-04-01",
        end="2026-04-15",
        ktype=KLType.K_DAY,
        autype=AuType.QFQ,
        max_count=20,
    )
    assert state == 0, f"history_kline failed: {data}"
    assert len(data) > 0
    print(data.head())


@requires_gateway
def test_subscribe_unsubscribe(quote_ctx):
    from futu import SubType

    state, data = quote_ctx.subscribe(["HK.00700"], [SubType.QUOTE])
    assert state == 0, f"subscribe failed: {data}"

    state, data = quote_ctx.get_stock_quote(["HK.00700"])
    assert state == 0, f"get_stock_quote failed: {data}"
    print(data)

    state, data = quote_ctx.unsubscribe(["HK.00700"], [SubType.QUOTE])
    assert state == 0, f"unsubscribe failed: {data}"
