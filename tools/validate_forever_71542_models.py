#!/usr/bin/env python3
"""Verify DamageTips models against exact 1.60.1.71542 client DB2 exports.

The review scope is every rank in the baseline SpellPowerModels table.
A rank is approved for 71542 only when every input the validator follows
(effects, costs, cast times, tooltip dependencies, trigger chains, and
modifier traits) is identical between the pinned 70938 baseline exports
and the pinned 71542 candidate exports, and the model still matches the
candidate data. Ranks with any difference stay on the basic tooltip
path. The 70938-only healing table is out of scope and stays 70938-only.
"""
import argparse
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate_certification as certification
import validate_forever_models as historical

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = "71542"
RECORD = ROOT / "docs" / "forever-71542-validation.md"


def candidate_fingerprints():
    rows = re.findall(r"^ +([A-Za-z]+) +([a-f0-9]{64}) *$", RECORD.read_text(encoding="utf-8"), re.M)
    if len(rows) != len(historical.TABLE_KEYS) or {name for name, _ in rows} != set(historical.TABLE_KEYS):
        raise ValueError("the 71542 evidence record must pin every required table")
    return {f"{table}.csv": digest for table, digest in rows}


def verify(lua, baseline_dir, candidate_dir):
    certification.preflight(baseline_dir, certification.fingerprints()["70938"])
    certification.preflight(candidate_dir, candidate_fingerprints())
    baseline = historical.ClientData(baseline_dir)
    candidate = historical.ClientData(candidate_dir)
    models = historical.load_models(lua)
    accepted, rejected, _ = historical.validate(
        baseline, candidate, models, historical_mana_transition=False)
    return accepted, rejected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lua", required=True)
    parser.add_argument("--baseline", required=True, type=Path, help="Pinned 70938 exports")
    parser.add_argument("--live", required=True, type=Path, help="Pinned 71542 exports")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--emit-lua", action="store_true")
    args = parser.parse_args()
    try:
        accepted, rejected = verify(args.lua, args.baseline, args.live)
        block = historical.lua_allowlist(accepted, build=CANDIDATE,
                                         tool="validate_forever_71542_models.py")
        if args.check:
            source = historical.MODEL_PATH.read_text(encoding="utf-8")
            begin = f"-- BEGIN GENERATED {CANDIDATE} ALLOWLIST"
            end = f"-- END GENERATED {CANDIDATE} ALLOWLIST"
            if source.count(begin) != 1 or source.count(end) != 1 or block not in source:
                raise ValueError("the generated 71542 allowlist differs from the validated ranks")
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"71542 validation failed: {error}\n")
    if args.emit_lua:
        print(block)
    else:
        print(f"71542 exact client-data check passed: {len(accepted)} ranks approved, "
              f"{len(rejected)} ranks withheld.")
        for spell, reasons in sorted(rejected.items()):
            print(f"WITHHELD {spell}: {'; '.join(reasons)}")


if __name__ == "__main__":
    main()
