#!/usr/bin/env python3
"""Verify the reviewed 71346 ranks against exact client DB2 exports."""
import argparse
from collections import Counter
from pathlib import Path
import re
import subprocess

import validate_certification as certification
import validate_forever_models as historical

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = "71346"
RECORD = ROOT / "docs" / "forever-71346-validation.md"
FAMILIES = {
    "Arcane Missiles": 8,
    "Fireball": 12,
    "Flash Heal": 7,
    "Frostbolt": 11,
    "Greater Heal": 5,
    "Heal": 4,
    "Healing Touch": 11,
}
ARCANE_SHOT_BASES = ((25, 18), (35, 25), (50, 35), (85, 60),
                    (120, 84), (175, 122), (220, 154), (280, 196))
APPROVED_PROBE = """
local addon = {}
assert(loadfile(arg[1]))("DamageTips", addon)
for id, enabled in pairs(addon.Verified70938) do
    if enabled == true then print(id) end
end
"""


def candidate_fingerprints():
    rows = re.findall(r"^ +([A-Za-z]+) +([a-f0-9]{64}) *$", RECORD.read_text(encoding="utf-8"), re.M)
    if len(rows) != len(historical.TABLE_KEYS) or {name for name, _ in rows} != set(historical.TABLE_KEYS):
        raise ValueError("the 71346 evidence record must pin every required table")
    return {f"{table}.csv": digest for table, digest in rows}


def expected_base(data, spell):
    return [int(row["EffectBasePointsF"]) for row in data.get("SpellEffect", spell).values()
            if row["Effect"] == "2" and row["DifficultyID"] == "0"]


def approved_70938(lua):
    result = subprocess.run([lua, "-", str(historical.MODEL_PATH)], input=APPROVED_PROBE,
                            text=True, capture_output=True, check=True, timeout=30)
    return {int(line) for line in result.stdout.splitlines()}


def reviewed_models(baseline, models, approved):
    selected = {}
    counts = Counter()
    for spell, model in models.items():
        records = baseline.get("SpellName", spell)
        name = records.get(spell, {}).get("Name_lang")
        if name in FAMILIES:
            if spell not in approved:
                raise ValueError(f"rank {spell} was not approved on 70938")
            selected[spell] = model
            counts[name] += 1
    if counts != FAMILIES:
        raise ValueError(f"reviewed rank counts differ: {dict(counts)}")
    return selected


def verify(lua, baseline_dir, candidate_dir):
    certification.preflight(baseline_dir, certification.fingerprints()["70938"])
    certification.preflight(candidate_dir, candidate_fingerprints())
    baseline, candidate = historical.ClientData(baseline_dir), historical.ClientData(candidate_dir)
    for spell, (before, after) in zip(sorted(historical.ARCANE_SHOT), ARCANE_SHOT_BASES, strict=True):
        if expected_base(baseline, spell) != [before] or expected_base(candidate, spell) != [after]:
            raise ValueError(f"70938/71346 Arcane Shot fingerprint failed on {spell}")
    models = reviewed_models(baseline, historical.load_models(lua), approved_70938(lua))
    accepted, rejected, _ = historical.validate(baseline, candidate, models, historical_mana_transition=False)
    if rejected:
        raise ValueError(f"71346 reviewed models no longer match: {rejected}")
    return accepted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lua", required=True)
    parser.add_argument("--baseline", required=True, type=Path, help="Pinned 70938 exports")
    parser.add_argument("--live", required=True, type=Path, help="Pinned 71346 exports")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--emit-lua", action="store_true")
    args = parser.parse_args()
    try:
        reviewed = verify(args.lua, args.baseline, args.live)
        block = historical.lua_allowlist(reviewed, build=CANDIDATE,
                                         tool="validate_forever_71346_models.py")
        if args.check:
            source = historical.MODEL_PATH.read_text(encoding="utf-8")
            begin = f"-- BEGIN GENERATED {CANDIDATE} ALLOWLIST"
            end = f"-- END GENERATED {CANDIDATE} ALLOWLIST"
            if source.count(begin) != 1 or source.count(end) != 1 or block not in source:
                raise ValueError("the generated 71346 allowlist differs from the reviewed ranks")
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"71346 validation failed: {error}\n")
    print(block if args.emit_lua else f"71346 exact client-data check passed: {len(reviewed)} ranks.")


if __name__ == "__main__":
    main()
