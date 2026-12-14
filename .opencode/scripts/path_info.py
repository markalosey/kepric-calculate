#!/usr/bin/env python3
"""path_info.py — THE AIR-GAPPED PATH SENSOR (build/path-info; the design:
the brief §1-U5 + the mechanisms §Q5): find + stat, the successor's own
envelope.

THE CLASS THIS ENGINE CURES: the glob tool family is BLIND to dot-directories
(.plans/, .opencode/, .junro/, .worktrees/ — the seats' own memory surfaces),
and a false-empty from a blind sensor is indistinguishable from a true
absence. This engine is the successor: find walks a BOUNDED os.scandir tree
(dot-dirs INCLUDED BY CONSTRUCTION — scandir yields dot entries; no glob in
the path, no gitignore consultation), and EVERY serve carries the honest
envelope {"root", "max_depth", "walked", "skipped", "matches"}: the scope
statement ALWAYS — an empty matches list inside a walked scope (walked > 0)
is the TRUE absence, never a bare empty, and the classes the bound did not
enter are disclosed (skipped: the unreadable directories + the directories
beyond the bound — the class-not-walked).

FIND — ``path_info.py find --root <path> [--name <pattern>] [--max-depth N]
[--dirs-only] [--files-only]``. The walk's mechanics adopt the stores-walk
precedent (scripts/junro/junro.py's op_query_stores): directories at depth
<= max_depth (the default FIND_DEFAULT_MAX_DEPTH = 8, DISCLOSED IN EVERY
ENVELOPE) are walked; entries at depth <= max_depth are the match
candidates; a walked edge directory's children live beyond the bound — its
child DIRS are counted skipped and never entered (a negative bound refuses
doctrine-shaped; 0 walks the root alone). ``--name`` is an fnmatch against
the entry's BASENAME (no pattern = every entry); ``--dirs-only`` /
``--files-only`` are the mutually exclusive entry-kind filters; a symlink is
its OWN class — matched by neither filter, never descended (loop-free by
construction). Walk order is an implementation detail (a LIFO stack keeps
the import surface to the construction set): the serve is the canonical
sorted match list. A nonexistent --root — or a file at --root — REFUSES
doctrine-shaped.

STAT — ``path_info.py stat --path <path> [--lines]``: the lstat truth of
ONE entry — kind (file | dir | symlink | other), size (st_size, bytes),
mtime_epoch (float) + mtime_iso (the UTC ISO-8601 form), tracked (tracked |
untracked | no-git-root). The path is served ABSOLUTE and lexically
normalized (os.path.abspath — the lstat-CONSISTENT resolution: the envelope
reports the entry it measured, never the symlink's target; find's --root
resolves the other way — THERE the resolved tree is the scope the matches
live under). The tracked lane runs the LOCAL git subprocess — ``git -C <the
path's nearest workable root> ls-files --error-unmatch -- <the path>``:
exit 0 → tracked; exit 1 → untracked; the fatal/not-a-repo family (128 and
every other non-0/1 class — git absent, a bare repo, a timeout) →
no-git-root — never a guess, never a network call (git is local; the outage
family is structurally unreachable). ``--lines`` (regular files only) counts
the b\"\\n\" bytes in 1 MiB chunks (LINES_CHUNK_BYTES), read to the file's end —
no cap-and-guess, the size disclosed beside the count; a non-file with
--lines REFUSES doctrine-shaped, as does a nonexistent path.

Construction: STDLIB ONLY — zero network syscalls anywhere (no socket /
urllib / http / requests imports; the battery parses this file's import
lines and pins the absence). The doctrine shapes — the refusal carrier
(PathInfoRefusalError), the never-a-bare-usage parser (PathInfoArgumentParser)
— are adopted from scripts/junro/junro.py's head, the construction precedent
(the CF-3 internal-engine class's subject). Exit codes: 0 every serve, 1
EVERY refusal (doctrine-shaped — expected / found / next-action), including
the CLI parser's own usage errors; the next-action IS the usage line, which
names only ops that exist.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, NoReturn

# The find walk's default depth bound (the stores-walk precedent's form,
# junro.py's STORES_WALK_DEFAULT_MAX_DEPTH): DISCLOSED IN EVERY ENVELOPE —
# never a hidden constant; a consumer reads the bound the walk actually ran,
# and the battery mirrors it.
FIND_DEFAULT_MAX_DEPTH = 8

# The chunked line count's read size: 1 MiB — fixed chunks to the file's
# end, never a whole-file slurp, never a cap-and-guess.
LINES_CHUNK_BYTES = 1 << 20

# The tracked lane's git timeout: git is LOCAL (the outage family is
# structurally unreachable) — the bound only guards a pathological hang,
# never a wire.
_GIT_TIMEOUT_SECONDS = 15.0

# POSIX st_mode file-type bits (the stat module's S_IFMT family — the
# platform-stable documented constants, hardcoded so the import surface
# stays the construction set; kind, size, and mtime all read the ONE lstat).
_IFMT = 0o170000
_IFLNK = 0o120000
_IFDIR = 0o040000
_IFREG = 0o100000


class PathInfoRefusalError(Exception):
    """The error doctrine's carrier (junro.py's precedent shape): expected /
    found / next-action — the refusal is data, never a bare error dump."""

    def __init__(self, expected: str, found: str, next_action: str) -> None:
        self.expected = expected
        self.found = found
        self.next_action = next_action
        super().__init__(f"REFUSED — Expected: {expected} Found: {found} Next-action: {next_action}")


def refuse(expected: str, found: str, next_action: str) -> NoReturn:
    """Raise the doctrine-shaped refusal (main prints it, exit 1)."""
    raise PathInfoRefusalError(expected, found, next_action)


class PathInfoArgumentParser(argparse.ArgumentParser):
    """The error doctrine applied to the CLI parser's own usage errors: an
    unknown op, a missing required argument, or a contradictory flag pair is
    a REFUSAL carrying expected / found / next-action — never a bare usage
    dump on an undocumented exit code. The next-action IS the usage line: it
    names the legal ops and flags, every one of which exists on this
    surface."""

    def error(self, message: str) -> NoReturn:
        usage = " ".join(self.format_usage().split())
        refuse(
            "a well-formed command: a known op, each with its required arguments",
            f"{message} (legal form: {usage})",
            f"re-run with the legal form — {usage}",
        )


def _entry_kind(mode: int) -> str:
    """The lstat kind from the st_mode file-type bits: symlink | dir | file |
    other — one lstat is the envelope's whole truth."""
    fmt = mode & _IFMT
    if fmt == _IFLNK:
        return "symlink"
    if fmt == _IFDIR:
        return "dir"
    if fmt == _IFREG:
        return "file"
    return "other"


def _flag_true(value: bool | str | None) -> bool:
    """The value-form flag's truth test: the bare CLI form serves True
    (argparse's const); the wrapper's --{name}={value} form serves the STRING
    — "true"/"1" (case-folded) true, None/"false"/"0" false, never bare
    truthiness (the non-empty string "false" is not true)."""
    if isinstance(value, str):
        return value.strip().lower() in ("true", "1")
    return bool(value)


def _entry_selected(entry: os.DirEntry[str], entry_is_dir: bool, args: argparse.Namespace) -> bool:
    """The find match test: the entry-kind filters first (mutually exclusive
    at the parser; a symlink is its own class — matched by neither), then
    --name's fnmatch against the basename (no pattern = every entry)."""
    if _flag_true(args.dirs_only) and not entry_is_dir:
        return False
    if _flag_true(args.files_only) and not entry.is_file(follow_symlinks=False):
        return False
    return args.name is None or fnmatch.fnmatch(entry.name, args.name)


def op_find(args: argparse.Namespace) -> None:
    """find: the bounded os.scandir walk — dot-dirs by construction, the
    honest envelope (the module docstring carries the doctrine)."""
    if args.max_depth < 0:
        refuse(
            "a non-negative integer for --max-depth (the walk's depth bound; 0 walks the root alone)",
            f"{args.max_depth}",
            "pass --max-depth as a non-negative integer (the default "
            f"{FIND_DEFAULT_MAX_DEPTH} rides when the flag is omitted, disclosed in every envelope)",
        )
    root = Path(args.root).expanduser()
    if not root.is_absolute():
        root = Path.cwd() / root
    root = root.resolve()
    if not root.is_dir():
        found = f"no such path: {root}" if not root.exists() else f"not a directory: {root}"
        refuse(
            "an existing directory at --root (the find walk's starting tree)",
            found,
            "check the path — find walks a directory tree (stat serves one entry)",
        )
    walked = 0
    skipped = 0
    matches: list[str] = []
    # The bounded walk (the stores-walk precedent's mechanics; a LIFO stack
    # in place of the deque — the import surface stays the construction set):
    # directories at depth <= max_depth are walked; a walked edge directory's
    # child dirs are the class-not-walked — counted skipped, never entered;
    # symlinks never followed (loop-free by construction); siblings scanned
    # in sorted order, and the serve sorts the matches canonically — the
    # walk order is an implementation detail.
    stack: list[tuple[str, int]] = [(str(root), 0)]
    while stack:
        directory, depth = stack.pop()
        try:
            with os.scandir(directory) as scan:
                entries = sorted(scan, key=lambda entry: entry.name)
        except OSError:
            # The unreadable class: disclosed as skipped — never fatal,
            # never a silent gap in the scope statement.
            skipped += 1
            continue
        walked += 1
        if depth >= args.max_depth:
            skipped += sum(1 for entry in entries if entry.is_dir(follow_symlinks=False))
            continue
        for entry in entries:
            entry_is_dir = entry.is_dir(follow_symlinks=False)
            if _entry_selected(entry, entry_is_dir, args):
                matches.append(entry.path)
            if entry_is_dir:
                stack.append((entry.path, depth + 1))
    envelope: dict[str, Any] = {
        "root": str(root),
        "max_depth": args.max_depth,
        "walked": walked,
        "skipped": skipped,
        "matches": sorted(matches),
    }
    print(json.dumps(envelope, indent=2, ensure_ascii=False))


def _count_lines(path: str) -> int:
    """The chunked newline count: the file is read in LINES_CHUNK_BYTES
    (1 MiB) chunks to its very end, the b\"\\n\" bytes counted per chunk — no
    cap, no guess; the envelope discloses the size beside the count."""
    total = 0
    try:
        with open(path, "rb") as handle:
            while True:
                chunk = handle.read(LINES_CHUNK_BYTES)
                if not chunk:
                    return total
                total += chunk.count(b"\n")
    except OSError as exc:
        refuse(
            "a readable regular file at --path (the chunked newline count reads its bytes)",
            f"the read failed — {type(exc).__name__}: {exc}",
            "check the file's read permissions, then re-run",
        )


def _tracked_state(path: str, kind: str) -> str:
    """tracked | untracked | no-git-root — the LOCAL git subprocess lane:
    ``git -C <the path's nearest workable root> ls-files --error-unmatch``.
    Exit 0 → tracked; exit 1 → untracked; the fatal/not-a-repo family (128
    and every other non-0/1 class — git absent, a bare repo, a timeout) →
    no-git-root — never a guess, never a network call (git is local). The
    anchor is the path itself for a dir, its parent for any other kind; the
    pathspec rides the -- guard (flag-like names stay pathspecs)."""
    anchor = path if kind == "dir" else os.path.dirname(path)
    try:
        proc = subprocess.run(
            ["git", "-C", anchor, "ls-files", "--error-unmatch", "--", os.path.relpath(path, anchor)],
            capture_output=True,
            timeout=_GIT_TIMEOUT_SECONDS,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return "no-git-root"
    if proc.returncode == 0:
        return "tracked"
    if proc.returncode == 1:
        return "untracked"
    return "no-git-root"


def op_stat(args: argparse.Namespace) -> None:
    """stat: the lstat truth of one entry — kind/size/mtime/tracked, plus
    the chunked line count under --lines (the module docstring carries the
    doctrine)."""
    raw = Path(args.path).expanduser()
    if not raw.is_absolute():
        raw = Path.cwd() / raw
    # The lstat-consistent resolution: ABSOLUTE and lexically normalized,
    # NEVER symlink-resolved — the envelope's kind/size/mtime are the lstat
    # facts of THIS entry (a symlink reports its own link truth, never its
    # target's).
    path = os.path.abspath(raw)
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        refuse(
            "an existing path at --path (the stat measurement's target)",
            f"no such path: {path}",
            "check the path — stat measures an existing entry (a broken symlink is an existing entry)",
        )
    except OSError as exc:
        refuse(
            "a measurable path at --path (the lstat measurement)",
            f"the lstat failed — {type(exc).__name__}: {exc}",
            "check the path and the enclosing directory's accessibility",
        )
    kind = _entry_kind(st.st_mode)
    line_count: int | None = None
    if _flag_true(args.lines):
        if kind != "file":
            refuse(
                "--lines on a regular file (the chunked newline count reads file bytes)",
                f"kind {kind!r} at {path}",
                "point --lines at a regular file, or drop the flag for the plain stat envelope",
            )
        line_count = _count_lines(path)
    envelope: dict[str, Any] = {
        "path": path,
        "kind": kind,
        "size": st.st_size,
        "mtime_epoch": st.st_mtime,
        "mtime_iso": datetime.fromtimestamp(st.st_mtime, tz=UTC).isoformat(),
        "tracked": _tracked_state(path, kind),
    }
    if line_count is not None:
        envelope["lines"] = line_count
    print(json.dumps(envelope, indent=2, ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    parser = PathInfoArgumentParser(
        prog="path_info",
        description=(
            "path_info — the air-gapped path sensor (build/path-info): find (the bounded "
            "os.scandir walk, dot-dirs by construction, the honest envelope) + stat (the "
            "lstat truth + the local-git tracked state)."
        ),
    )
    ops = parser.add_subparsers(dest="op", required=True, parser_class=PathInfoArgumentParser)

    p = ops.add_parser(
        "find",
        help="the bounded os.scandir walk — every entry under a root, dot-dirs included, the honest envelope",
    )
    p.add_argument(
        "--root",
        required=True,
        metavar="PATH",
        help="the walk's root directory (dot-dirs walked by construction; a nonexistent root refuses)",
    )
    p.add_argument(
        "--name",
        default=None,
        metavar="PATTERN",
        help="an fnmatch pattern against the entry basename (omit for every entry)",
    )
    # "--max_depth" is the TS-identifier-safe alias (the CF-5d ruling-2
    # precedent, junro.py's --entry-condition form: a wire-registration
    # wrapper forwards argv as --{param}={value}; dest stays max_depth).
    p.add_argument(
        "--max-depth",
        "--max_depth",
        type=int,
        default=FIND_DEFAULT_MAX_DEPTH,
        metavar="N",
        help=(
            f"the walk's depth bound (default {FIND_DEFAULT_MAX_DEPTH}, disclosed in every "
            "envelope; entries deeper than the bound are not matched — the skipped count "
            "discloses the directories the bound did not enter)"
        ),
    )
    kind_filters = p.add_mutually_exclusive_group()
    kind_filters.add_argument(
        "--dirs-only",
        "--dirs_only",
        nargs="?",
        const=True,
        default=None,
        help="match directory entries only (a symlink is its own class — never classed a dir)",
    )
    kind_filters.add_argument(
        "--files-only",
        "--files_only",
        nargs="?",
        const=True,
        default=None,
        help="match regular-file entries only (a symlink is its own class — never classed a file)",
    )
    p.set_defaults(func=op_find)

    p = ops.add_parser(
        "stat",
        help="the lstat truth of one entry — kind/size/mtime + the local-git tracked state",
    )
    p.add_argument(
        "--path",
        required=True,
        metavar="PATH",
        help="the entry to measure (a nonexistent path refuses)",
    )
    p.add_argument(
        "--lines",
        nargs="?",
        const=True,
        default=None,
        help="count the file's lines (1 MiB chunked reads, no cap-and-guess; files only — a dir refuses)",
    )
    p.set_defaults(func=op_stat)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
        args.func(args)
    except PathInfoRefusalError as refusal:
        print(
            f"REFUSED — Expected: {refusal.expected}\n"
            f"         Found: {refusal.found}\n"
            f"         Next-action: {refusal.next_action}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
