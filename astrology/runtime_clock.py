"""One UTC instant for a run, set at start-up."""

from __future__ import annotations

import datetime
import os
import sys

_run_now_utc: datetime.datetime | None = None


def configure_run(argv: list[str] | None = None) -> datetime.datetime:
    """Read --now or ASTRO_NOW_UTC, otherwise the current UTC instant, once."""
    global _run_now_utc
    args = list(sys.argv if argv is None else argv)
    raw = os.environ.get("ASTRO_NOW_UTC")
    if "--now" in args:
        index = args.index("--now")
        if index + 1 >= len(args):
            raise SystemExit("--now needs an ISO-8601 UTC instant")
        raw = args[index + 1]
    if raw:
        _run_now_utc = parse_utc_instant(raw)
    else:
        _run_now_utc = datetime.datetime.now(datetime.UTC)
    return _run_now_utc


def parse_utc_instant(raw: str) -> datetime.datetime:
    text = raw.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    parsed = datetime.datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        parsed = datetime.datetime(
            parsed.year,
            parsed.month,
            parsed.day,
            parsed.hour,
            parsed.minute,
            parsed.second,
            parsed.microsecond,
            tzinfo=datetime.UTC,
        )
    return parsed.astimezone(datetime.UTC)


def run_now_utc() -> datetime.datetime:
    global _run_now_utc
    if _run_now_utc is None:
        _run_now_utc = configure_run()
    return _run_now_utc


def ensure_utc(value: datetime.datetime) -> datetime.datetime:
    """Convert an aware datetime to UTC. A naive value is already a UTC clock."""
    if value.tzinfo is None:
        return datetime.datetime(
            value.year,
            value.month,
            value.day,
            value.hour,
            value.minute,
            value.second,
            value.microsecond,
            tzinfo=datetime.UTC,
        )
    return value.astimezone(datetime.UTC)
