"""The in-process crash pin — the guard act's deleted one-off, now the standing pin.

Purpose: pin the ERROR lane in-process — the crash class cannot be provoked
black-box without a real bug, so the monkeypatch seam is the design's priced
strategy (the parser table reads the module global engine._cmd_add at
_build_parser time INSIDE main — a patch set before the call takes effect,
the guard act's live proof). Four rows ride the seam: the crash pin (a
patched handler raising TypeError -> main returns 3, the four-line ERROR
envelope byte-pinned on stderr, stdout byte-empty, no traceback); the
pass-throughs (SystemExit from argparse's unknown op exits 2 uncaught;
KeyboardInterrupt raised at the handler passes uncaught — the guard's
`except Exception` blind to both, never an envelope); the belt's
precedence (a patched handler raising ValueError exits 1 doctrine-shaped —
the REFUSED block, never the envelope — the masquerade row pinning main's
catch order: the belt precedes the guard, exit 1 not 3).
Refuses when: never — the battery reads the engine and asserts; the rows
never mutate the tree (monkeypatch restores the module global at teardown).
Re-run: deterministic — same argv + same patch, same bytes (pytest).
Touches: nothing on disk — stdout/stderr through capsys, the engine module's
parser-table global through monkeypatch (restored at teardown).
Provenance: Q-refusal-error-split (ruled C, point 6, 2026-11-29): the
in-process crash pin, the guard act's one-off made standing — the envelope's
bytes engine.py's _error (:114-126), the catch order main's five catches
(:1542-1566), the seam the parser table's handler read (:1369).
"""

from __future__ import annotations

import argparse
from typing import NoReturn

import pytest

from kepric_calculate import engine

# The four-line ERROR envelope's bytes — hardcoded from the born engine's own
# _error (engine.py:114-126, the guard act's landed region, never computed-with):
# the crash pin's provocation carries the message 'boom', the Found line riding
# the exception type + message verbatim (TypeError: boom), each line
# newline-terminated, the traceback never riding (host paths never leak).
_ERROR_ENVELOPE_STDERR = (
    "ERROR\n"
    "Expected: the engine's own contract to hold (never the caller's input's fault)\n"
    "Found: TypeError: boom\n"
    "Next-action: report at the repo's issues "
    "(https://github.com/markalosey/kepric-calculate/issues) with this block + the exact "
    "inputs; do not retry (no input change fixes this)\n"
)

# The belt's masquerade block — hardcoded from main's belt catch riding _refuse's
# shape (engine.py :1548-1558 over :108-111): the provocation carries the message
# 'simulated belt hit', the REFUSED block the float lane's range doctrine — the
# belt's standing residue (a handler bug in its class masquerades as a refusal),
# byte-verbatim.
_MASQUERADE_REFUSED_STDERR = (
    "REFUSED\n"
    "Expected: a result within the representable emission range (the float lane's float64 bound)\n"
    "Found: simulated belt hit\n"
    "Next-action: the smaller operand (the float lane's representable range), or the log+exp "
    "chain exp(b*ln(a)) where the base is positive (a negative base has no ln)\n"
)


def _crash(args: argparse.Namespace) -> NoReturn:
    """Crash the handler lane unruled — raise TypeError (the crash class: outside
    the belt's named set, never _RefusedError — the total guard's own lane).

    Purpose: stand in as a buggy handler at the monkeypatch seam — an unruled
    Exception raised at the handler's site, the crash pin's provocation (the
    black-box channel cannot produce this class without a real engine bug).
    Refuses when: never — the raise is the act, no return path.
    Re-run: deterministic — the same raise, the same class + message.
    Touches: nothing — the raise fires before any output.
    Provenance: Q-refusal-error-split (ruled C, point 6, 2026-11-29) — the crash
    pin's provocation class, the guard act's one-off made standing.
    """
    raise TypeError("boom")


def _interrupt(args: argparse.Namespace) -> NoReturn:
    """Interrupt the handler lane as the user's break — raise KeyboardInterrupt
    (BaseException, outside Exception's subtree: the guard's catch never sees it).

    Purpose: stand in as the operator's Ctrl-C at the monkeypatch seam — the
    pass-through row's provocation, the design's ruled price (the crash guard
    must never swallow the operator's break).
    Refuses when: never — the raise is the act, no return path.
    Re-run: deterministic — the same raise, the same class.
    Touches: nothing — the raise fires before any output.
    Provenance: Q-refusal-error-split (ruled C, point 6, 2026-11-29) — the
    KeyboardInterrupt pass-through's provocation.
    """
    raise KeyboardInterrupt


def _masquerade(args: argparse.Namespace) -> NoReturn:
    """Masquerade as the belt's residue — raise ValueError (the float lane's
    range class: the belt's catch precedes the guard's, exit 1, never 3).

    Purpose: stand in as a handler bug wearing the belt's own class at the
    monkeypatch seam — the precedence row's provocation, pinning main's catch
    order (the belt first, the guard blind to its classes).
    Refuses when: never — the raise is the act, no return path.
    Re-run: deterministic — the same raise, the same class + message.
    Touches: nothing — the raise fires before any output.
    Provenance: Q-refusal-error-split (ruled C, point 6, 2026-11-29) — the
    masquerade row's provocation class, the belt's standing residue named.
    """
    raise ValueError("simulated belt hit")


def test_crash_pin_typeerror_error_envelope(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test the crash pin — a TypeError at the handler returns 3 with the four-line
    ERROR envelope byte-verbatim on stderr (stdout byte-empty, no traceback)."""
    monkeypatch.setattr(engine, "_cmd_add", _crash)
    rc = engine.main(["add", "--a", "1", "--b", "2"])
    captured = capsys.readouterr()
    assert rc == 3
    assert captured.out == ""
    assert captured.err == _ERROR_ENVELOPE_STDERR


def test_system_exit_passes_uncaught(capsys: pytest.CaptureFixture[str]) -> None:
    """Test SystemExit's pass-through — an unknown op raises SystemExit(2) from
    argparse, the guard's `except Exception` never intercepts (no ERROR envelope)."""
    with pytest.raises(SystemExit) as excinfo:
        engine.main(["no-such-op"])
    captured = capsys.readouterr()
    assert excinfo.value.code == 2
    assert captured.out == ""
    assert "ERROR" not in captured.err


def test_keyboard_interrupt_passes_uncaught(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test KeyboardInterrupt's pass-through — a KeyboardInterrupt raised at the
    handler propagates uncaught, stderr byte-empty (no envelope ever written)."""
    monkeypatch.setattr(engine, "_cmd_add", _interrupt)
    with pytest.raises(KeyboardInterrupt):
        engine.main(["add", "--a", "1", "--b", "2"])
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_belt_precedence_valueerror_masquerades_refusal(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test the belt's precedence over the guard — a ValueError at the handler
    exits 1 doctrine-shaped: the REFUSED block byte-verbatim on stderr, "ERROR"
    absent, return 1 not 3 — the masquerade row pinning main's catch order."""
    monkeypatch.setattr(engine, "_cmd_add", _masquerade)
    rc = engine.main(["add", "--a", "1", "--b", "2"])
    captured = capsys.readouterr()
    assert rc == 1
    assert captured.out == ""
    assert captured.err == _MASQUERADE_REFUSED_STDERR
    assert "ERROR" not in captured.err
