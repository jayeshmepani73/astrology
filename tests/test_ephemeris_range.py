"""Out-of-kernel dates must raise, never yield placeholder longitudes."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DE440 = Path(os.environ.get("JME_DE440_PATH", ROOT / "data" / "de440.bsp"))
DE440S = Path(os.environ.get("JME_DE440S_PATH", ROOT / "data" / "de440s.bsp"))

_PROBE = r"""
import datetime, json, sys
import pytz
from astronomy import jme_compat as jme
from astronomy.ephemeris import calculate_planets

out = {"kernel": jme.kernel_coverage()}
for label, (y, m, d) in json.loads(sys.argv[1]).items():
    dt = pytz.UTC.localize(datetime.datetime(y, m, d, 6, 0, 0))
    jd = jme.jd_from_datetime(dt)
    row = {}
    calls = {
        "calculate_planets": lambda: calculate_planets(dt, 23.0225, 72.5714),
        "calc_ut": lambda: jme.calc_ut(jd, jme.MOON, jme.FLG_JME | jme.FLG_SIDEREAL),
        "time_equ": lambda: jme.time_equ(jd),
        "rise_trans": lambda: jme.rise_trans(
            jd, jme.SUN, jme.CALC_RISE, (72.5714, 23.0225, 0.0)
        ),
        "lun_eclipse_when": lambda: jme.lun_eclipse_when(jd, jme.FLG_JME, False),
    }
    for name, call in calls.items():
        try:
            value = call()
            row[name] = {"ok": True, "value": repr(value)}
        except jme.EphemerisRangeError as exc:
            row[name] = {"ok": False, "range": True, "message": str(exc)}
        except jme.EphemerisError as exc:
            row[name] = {"ok": False, "range": False, "message": str(exc)}
    out[label] = row
print(json.dumps(out))
"""


def _run(kernel: Path, dates: dict[str, tuple[int, int, int]]) -> dict:
    if not kernel.is_file():
        pytest.skip(f"kernel not present: {kernel}")
    env = dict(os.environ, JME_RUNTIME_ENGINE="JPL", JME_KERNEL_PATH=str(kernel))
    proc = subprocess.run(
        [sys.executable, "-c", _PROBE, json.dumps(dates)],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout.strip().splitlines()[-1])


def _assert_out_of_range(row: dict, kernel_name: str) -> None:
    for name, result in row.items():
        assert result["ok"] is False, f"{name} returned {result.get('value')}"
        assert result["range"] is True, f"{name}: {result['message']}"
        assert kernel_name in result["message"]
        assert "outside the coverage" in result["message"]


def _assert_in_range(row: dict) -> None:
    for name, result in row.items():
        assert result["ok"] is True, f"{name}: {result.get('message')}"


def test_de440_rejects_dates_beyond_1550_2650():
    out = _run(
        DE440,
        {"before": (1500, 6, 1), "after": (2700, 6, 1), "inside": (2026, 10, 12)},
    )
    assert out["kernel"][0] == "de440.bsp"
    _assert_out_of_range(out["before"], "de440.bsp")
    _assert_out_of_range(out["after"], "de440.bsp")
    _assert_in_range(out["inside"])


def test_de440s_rejects_dates_beyond_1849_2150():
    out = _run(
        DE440S,
        {
            "before": (1800, 6, 1),
            "after": (2200, 6, 1),
            "inside_early": (1851, 1, 1),
            "inside_late": (2149, 1, 1),
        },
    )
    assert out["kernel"][0] == "de440s.bsp"
    _assert_out_of_range(out["before"], "de440s.bsp")
    _assert_out_of_range(out["after"], "de440s.bsp")
    _assert_in_range(out["inside_early"])
    _assert_in_range(out["inside_late"])


def test_polar_no_event_is_not_a_range_error():
    from astronomy import jme_compat as jme

    jd = jme.julday(2026, 6, 21, 0.0)
    retflag, _ = jme.rise_trans(jd, jme.SUN, jme.CALC_RISE, (20.0, 80.0, 0.0))
    assert retflag < 0
