# DamageTips 1.6.7 developer notes

Implementation merged in [PR #35](https://github.com/SeanShaffer88/DamageTips/pull/35) as `635baca6d238c870d45f9abdefd3507dae5279a6`.

## What changed

- Build 71346 now uses an explicit list of 58 reviewed spell ranks. Eleven Frostbolt ranks are scaling-only; the other 47 retain the reviewed expected damage or healing model. Older lists are unchanged. The 70938-only native refresh is a separate gate and was not extended.
- The [71346 validation record](forever-71346-validation.md) pins every source table and documents the reviewed families and the remaining gaps. The certification inventory records runtime coverage and evidence checks; it is not a live combat measurement.

## What to avoid next time

- Do not enable a new build just because the interface number stayed the same. The eight Arcane Shot base-damage changes were useful to confirm the dataset, not a reason to approve Arcane Shot. Fire Blast and Lightning Bolt also had changed inputs. Keep those and all other unreviewed ranks on the basic tooltip path.
- The old 70888-to-70938 Arcane Shot check validates a mana change. Do not loosen it to cover a damage change in a later build. Use the separate 71346 check for the new pair of datasets.
- Use the pinned CSV exports, not a nearby game build or the contents of a web preview. Reversed datasets correctly fail the hash check. Do not regenerate the inventory to hide a failing model check.
- There may be a different local mod under the same installed version number. Preserve the live add-on and SavedVariables. Test a new package with an explicit backup rather than overwriting a different worktree during release preparation.

## What passed

- Replayed the historical 70888/70938 validation and the exact 70938/71346 validation. All documented historical hashes matched. The 71346 check verified its 58 selected ranks.
- Lua 5.1.5 syntax checks, eight Lua mock suites, 39 Python tests, and the pre-merge ZIP inventory and content checks passed. [PR check](https://github.com/SeanShaffer88/DamageTips/actions/runs/48680799114) also passed.
- For the published ZIP, use the exact release-tag artifact and download/hash procedure in the [release guide](release.md). A verified ZIP and mock tests do not prove live tooltip refresh, model behavior in combat, or freedom from UI taint. No in-game test was performed.
