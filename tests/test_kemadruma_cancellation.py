"""Kemadruma: BPHS 37.11-13 formation; cancellations of PD 6.5, BJ 13.3 and
JP 7.80 on by default, with the result both with and without them."""

from tests.test_batch_a import AQ, AR, GE, LE, SG, VI, ctx, lib


def test_moon_in_kendra_cancels_by_default():
    c = ctx(AR, Moon=AR, Mars=GE, Mercury=LE, Jupiter=LE, Venus=GE, Saturn=SG, Sun=VI)
    assert not lib("kemadruma yoga", c)
    d = c["kemadruma_detail"]
    assert d["formed_without_cancellation"] is True
    assert d["with_cancellation"] is False
    assert any("moon_in_kendra" in x for x in d["cancelled_by"])


def test_without_cancellation_option():
    c = ctx(
        AR,
        Moon=AR,
        Mars=GE,
        Mercury=LE,
        Jupiter=LE,
        Venus=GE,
        Saturn=SG,
        Sun=VI,
        opts={
            "kema_kendra_from_moon_cancels": False,
            "kema_moon_in_kendra_cancels": False,
            "kema_jp_bhanga": False,
        },
    )
    assert lib("kemadruma yoga", c)


def test_formed_no_cancellation():
    c = ctx(AR, Moon=GE, Mars=LE, Mercury=LE, Jupiter=LE, Venus=LE, Saturn=AQ, Sun=VI)
    assert lib("kemadruma yoga", c)
    assert c["kemadruma_detail"]["cancelled_by"] == []
