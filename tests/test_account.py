"""Read-only account/trade tests. No order placement."""
from __future__ import annotations

import os

import pytest

from .conftest import requires_gateway


def _trade_env_ready() -> bool:
    return bool(os.environ.get("FUTU_TRADE_PWD_MD5") or os.environ.get("FUTU_TRADE_PWD"))


requires_trade_pwd = pytest.mark.skipif(
    not _trade_env_ready(),
    reason="set FUTU_TRADE_PWD_MD5 (preferred) or FUTU_TRADE_PWD before running trade tests",
)


@requires_gateway
def test_account_list():
    from futu import OpenSecTradeContext, TrdMarket, SecurityFirm

    ctx = OpenSecTradeContext(
        filter_trdmarket=TrdMarket.HK,
        host=os.environ.get("FUTU_OPEND_HOST", "127.0.0.1"),
        port=int(os.environ.get("FUTU_OPEND_PORT", "11111")),
        security_firm=SecurityFirm.FUTUSECURITIES,
    )
    try:
        state, data = ctx.get_acc_list()
        assert state == 0, f"get_acc_list failed: {data}"
        assert len(data) > 0, "no accounts visible — check OpenD login"
        print(data)
    finally:
        ctx.close()


@requires_gateway
@requires_trade_pwd
def test_positions():
    """Lists positions for the first account. Trade unlock required."""
    from futu import OpenSecTradeContext, TrdMarket, SecurityFirm, TrdEnv

    ctx = OpenSecTradeContext(
        filter_trdmarket=TrdMarket.HK,
        host=os.environ.get("FUTU_OPEND_HOST", "127.0.0.1"),
        port=int(os.environ.get("FUTU_OPEND_PORT", "11111")),
        security_firm=SecurityFirm.FUTUSECURITIES,
    )
    try:
        pwd_md5 = os.environ.get("FUTU_TRADE_PWD_MD5")
        if not pwd_md5:
            import hashlib
            pwd_md5 = hashlib.md5(os.environ["FUTU_TRADE_PWD"].encode()).hexdigest()

        state, data = ctx.unlock_trade(password_md5=pwd_md5)
        assert state == 0, f"unlock_trade failed: {data}"

        state, data = ctx.position_list_query(trd_env=TrdEnv.SIMULATE)
        assert state == 0, f"position_list_query failed: {data}"
        print(data)
    finally:
        ctx.close()
