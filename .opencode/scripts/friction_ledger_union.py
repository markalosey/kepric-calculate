#!/usr/bin/env python3
"""Union two forked friction-ledger JSONL copies into one, safely."""

import argparse
import json
import shutil
import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

EXIT_OK = 0
EXIT_CORRUPT = 2
EXIT_COLLISION = 3
EXIT_CONTAINMENT = 4

MAIN_DEFAULT = "/Users/marklosey/projects/kepric/hikari/.plans/state/friction-ledger.jsonl"
WT_DEFAULT = (
    "/Users/marklosey/projects/kepric/hikari/.worktrees/tool-ambiguity-reduction/.plans/state/friction-ledger.jsonl"
)
LEGEND = "exit legend: 0 ok | 2 corrupt input | 3 handle collisions | 4 containment failure"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="friction_ledger_union.py",
        description=("Union two forked friction-ledger JSONL copies into one, safely."),
    )
    parser.add_argument("--main-ledger", type=Path, default=Path(MAIN_DEFAULT))
    parser.add_argument("--worktree-ledger", type=Path, default=Path(WT_DEFAULT))
    parser.add_argument("--backup-dir", type=Path, default=Path("/tmp"))
    parser.add_argument("--allow-collisions", action="store_true")
    parser.add_argument("--write", action="store_true")
    return parser.parse_args(argv)


def load_ledger(path):
    if not path.is_file():
        print(f"ERROR: missing ledger: {path}", file=sys.stderr)
        sys.exit(EXIT_CORRUPT)
    pairs = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            print(f"ERROR: corrupt: {path}:{number} is blank", file=sys.stderr)
            sys.exit(EXIT_CORRUPT)
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            print(f"ERROR: corrupt: {path}:{number}: {exc}", file=sys.stderr)
            sys.exit(EXIT_CORRUPT)
        pairs.append((line, obj))
    return pairs


def common_prefix_length(main_pairs, wt_pairs):
    limit = min(len(main_pairs), len(wt_pairs))
    index = 0
    while index < limit and main_pairs[index][0] == wt_pairs[index][0]:
        index += 1
    return index


def entry_key(obj, raw_line):
    if obj.get("kind") == "mode":
        return ("mode", obj.get("name"))
    if obj.get("kind") != "triage" and obj.get("handle"):
        return ("handle", obj["handle"])
    return ("raw", raw_line)


def entry_timestamp(obj):
    return obj.get("timestamp") or ""


def build_union(main_pairs, wt_pairs, prefix_len):
    prefix = [line for line, _ in main_pairs[:prefix_len]]
    main_suffix = main_pairs[prefix_len:]
    wt_suffix = wt_pairs[prefix_len:]
    seen = set()
    merged = []
    for pair in main_suffix + wt_suffix:
        if pair[0] not in seen:
            seen.add(pair[0])
            merged.append(pair)
    merged.sort(key=lambda pair: entry_timestamp(pair[1]))
    handle_entries = {}
    for pair in main_suffix + wt_suffix:
        line, obj = pair
        key = entry_key(obj, line)
        if key[0] != "handle":
            continue
        bucket = handle_entries.setdefault(key[1], [])
        if line not in {entry_line for entry_line, _ in bucket}:
            bucket.append((entry_timestamp(obj), line))
    collisions = [(handle, sorted(entries)) for handle, entries in sorted(handle_entries.items()) if len(entries) > 1]
    union_lines = prefix + [line for line, _ in merged]
    return union_lines, collisions, len(main_suffix), len(wt_suffix)


def containment_holds(union_lines, main_pairs, wt_pairs):
    union_counts = Counter(union_lines)
    for side, pairs in (("main", main_pairs), ("worktree", wt_pairs)):
        for line, count in Counter(raw for raw, _ in pairs).items():
            if union_counts[line] < count:
                return side, False
    return None, True


def print_plan(args, main_pairs, wt_pairs, prefix_len, plan, union_lines):
    main_suffix_n, wt_suffix_n, collisions = plan
    print(f"main ledger: {args.main_ledger} ({len(main_pairs)} lines)")
    print(f"worktree ledger: {args.worktree_ledger} ({len(wt_pairs)} lines)")
    print(f"prefix: {prefix_len} lines identical")
    print(f"main suffix: {main_suffix_n} lines")
    print(f"worktree suffix: {wt_suffix_n} lines")
    print(f"union: {len(union_lines)} lines")
    if collisions:
        print(
            f"collisions: {len(collisions)} (both entries KEPT — append-only; "
            "renumbering is a triage ruling, never this tool's)"
        )
        for handle, entries in collisions:
            stamps = " | ".join(ts or "(no timestamp)" for ts, _ in entries)
            print(f"  COLLISION {handle}: {stamps}")
    else:
        print("collisions: 0")


def apply_union(args, union_lines):
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    text = "\n".join(union_lines) + "\n"
    for source in (args.main_ledger, args.worktree_ledger):
        backup = args.backup_dir / f"{source.name}.{stamp}.bak"
        shutil.copy2(source, backup)
        print(f"backup: {source} -> {backup}")
    for source in (args.main_ledger, args.worktree_ledger):
        source.write_text(text, encoding="utf-8")
    for source in (args.main_ledger, args.worktree_ledger):
        actual = source.read_text(encoding="utf-8")
        if actual != text or len(actual.splitlines()) != len(union_lines):
            print(f"ERROR: verify failed: {source}", file=sys.stderr)
            sys.exit(EXIT_CONTAINMENT)
        print(f"written: {source} ({len(union_lines)} lines, verified)")


def main(argv=None):
    args = parse_args(argv)
    main_pairs = load_ledger(args.main_ledger)
    wt_pairs = load_ledger(args.worktree_ledger)
    prefix_len = common_prefix_length(main_pairs, wt_pairs)
    union_lines, collisions, main_suffix_n, wt_suffix_n = build_union(main_pairs, wt_pairs, prefix_len)
    plan = (main_suffix_n, wt_suffix_n, collisions)
    side, holds = containment_holds(union_lines, main_pairs, wt_pairs)
    if not holds:
        print_plan(args, main_pairs, wt_pairs, prefix_len, plan, union_lines)
        print(f"ERROR: containment failed: {side} — nothing written", file=sys.stderr)
        print(LEGEND)
        sys.exit(EXIT_CONTAINMENT)
    print_plan(args, main_pairs, wt_pairs, prefix_len, plan, union_lines)
    if collisions and not args.allow_collisions:
        print("REFUSED: handle collisions present — rerun with --allow-collisions (both entries are kept)")
        print(LEGEND)
        sys.exit(EXIT_COLLISION)
    if not args.write:
        print("mode: DRY-RUN — nothing written (pass --write to apply)")
        print(LEGEND)
        sys.exit(EXIT_OK)
    apply_union(args, union_lines)
    print(LEGEND)
    sys.exit(EXIT_OK)


if __name__ == "__main__":
    main()
