# DamageTips 1.6.8 developer notes

## What changed

- All build gating now comes from one gate in SpellPowerModels.lua
  (`addon.BuildGate`): the verified model builds (70888, 70938, 71346)
  and the separate native-refresh builds (70938 only). SpellEstimates,
  SpellModifiers and DamageTips read the gate instead of keeping their
  own build checks.
- SpellModifiers applies its talent, aura and curse IDs only when the
  gate reports a verified model build. Before, those IDs were used on
  any build that passed the model check elsewhere, with no guard of
  their own.
- Native tooltip refresh stays 70938-only. The 71346 validation record
  explicitly did not enable held-tooltip replay, so the refresh gate
  was single-sourced but not widened.
- Small fixes: the first occurrence of each distinct tooltip error is
  shown (the session-wide single-error latch is gone); a successful
  spell-data load and entering the world restore the per-spell request
  budget; UNIT_AURA coalesces parse-cache rebuilds to one per second
  instead of clearing the whole cache per event; DESCRIPTION.txt and
  README.txt now state the real locale support (enUS, enGB, deDE).

## Build 71427 is not enabled

- The public 71346-to-71427 client comparison names four changed
  spells (Mend Pet, Immolation Trap text in Spanish, Create
  Healthstone, Health Funnel). None is a modeled rank. The same build
  also changed 15 talents and other data the comparison summarizes.
- That is not the evidence this project approves builds with. The
  71346 record states the rule: it is not valid to infer that an
  unlisted rank is unchanged, and no rank is approved solely because
  its data happened to match. Approval needs the exact-build DB2
  export comparison in tools/validate_forever_71346_models.py style,
  run against pinned 71427 exports.
- The Wago export download was blocked from the machine that prepared
  this release (HTTP 403), so the comparison could not be run. Do not
  regenerate the certification inventory to hide this: 71427 stays on
  the basic tooltip path until the check is run on a machine that can
  fetch the exports, or in game.

## What passed

- Lua 5.1.5 syntax checks and the Lua mock suites, the certification
  inventory check (refreshed with --write after the source changes),
  and the Python test suites. No in-game test was performed.
