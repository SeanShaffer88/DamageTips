# Forever 1.60.1.71542 model validation

Scope: WoW Forever 1.60.1.71542, Interface 16001, compared with the
previously approved 1.60.1.70938 baseline. Reviewed 2026-12-18 Central.

- Review scope is every rank in the baseline SpellPowerModels table.
  A rank is approved for 71542 only when every input the validator
  follows is identical between the pinned 70938 and 71542 exports and
  the model still matches the candidate data.
- The 70938-only healing table (Wild Growth, Riptide, Holy Light,
  Flash of Light, Lesser Healing Wave) is out of scope. It stays
  70938-only.
- Held-tooltip replay (NativeRefreshBuilds) is not covered. It stays
  70938-only.
- Existing 70888, 70938, and 71346 output is unchanged.

## Evidence and limits

The Blizzard US build feed (https://us.version.battle.net/wowf/versions)
reports 1.60.1.71542 as the current Forever build. The exact-build Wago
DB2 CSVs supplied the same 23 table schemas as the historical baseline.
All 23 historical 70938 inputs matched the recorded hashes in
tools/validate_certification.py. The validator compares effects, costs,
cast times, tooltip dependencies, trigger chains, and relevant modifier
inputs for every modeled rank, then reruns the numerical model checks
on the candidate. It does not give any new spell a coefficient, enable
held-tooltip replay on 71542, or establish live server behavior, other
locales, or taint.

## Reproduce

Download each pinned table as TableName.csv from
https://wago.tools/db2/TableName/csv?build=1.60.1.71542 and the same
tables for 1.60.1.70938 into separate directories. Use Lua 5.1.

    python -B tools/validate_forever_71542_models.py --lua LUA --baseline DIR70938 --live DIR71542 --check

Use --emit-lua to print the block without editing source. The tests use
the actual Lua resolver and representative tooltip mocks; no game
client was launched and no live combat logs were used. Raw exports are
not bundled.

## Results

- 184 of the 209 baseline modeled ranks are approved for 71542.
- 25 ranks are withheld because their data changed between 70938 and
  71542. They keep the basic tooltip path on 71542:
  - Lightning Bolt (all 10 ranks): the Call of Thunder modifier spell
    16120 changed in Spell and SpellEffect.
  - Fire Blast (all 7 ranks): the Combustion modifier input changed
    in SpellClassOptions 11129.
  - Arcane Shot (all 8 ranks): each rank's own SpellEffect changed.
- No withheld rank was approved on a guess. A later review can approve
  them if their new data is modeled and checked.

## Candidate SHA-256 fingerprints

    Table                          SHA-256
    Spell                          6838107a915053b4c1595f7b4ba83ab92efe9170ee106b83cfa39a0d2ce0e731
    SpellName                      d4ab65a6d1be2bb58a415f79fa7785b537bb4fa84052ddc1fa4181127f280fd4
    SpellEffect                    3166bf0ce3662af9c8ea1ef3f6646c1d6ee6dc971335012384cc8f4af6421ebf
    SpellMisc                      786eee7d94e0af32b48f161dc0b14bd40da6fa8d022e866aa5ae7267a0b9599d
    SpellClassOptions              9d30bc0592349f1b556c65363f987e3eb41f1dddfb774b8e8c718d6553a9afa3
    SpellLevels                    b5ef5bc1d9e55ebef76394301b4850e30da7404772524f9d568c61477f007f3a
    SpellCategories                efbb7a94ad0e7046faacbc57cca3680868a1e325ca7a4e4a86d2475e7da7a55b
    SpellAuraOptions               44d414167f4631d07c3b6e864921bd1645ee64d1514fe60fcb39458fdb9fb0e0
    SpellCooldowns                 016d7a9406f5b0c5ec5cdd0234fd15cb5141b50e853abeb9b763a6285d6982a1
    SpellPower                     7ab85bceebd55d17d75a62d421dc607a1fed8ca3068e625fba14e78672a2ba2e
    SpellShapeshift                5162e6f1cde4658f42582bd719cc444ef10a9786c87954a093a1992f4ceb0848
    SpellXSpellVisual              ed2b0fb0cc5a9844f87d224cbe8207465f2aa3067066514a61a9bd128e54bee8
    SpellXDescriptionVariables     107b3d23691955ed29b9f7a51705423b88e91a6672d1579ca53b8db59c3ddef3
    SpellCastTimes                 f94e1e3a3495d11af875fd7b007124fdd660a19ba626bc1de00a609da81f25d8
    SpellDuration                  7960cf119cbc31cf204192db793fc38cd8c5e5b40839fc36a838c8b41be05e06
    SpellRange                     30734ead3acfb44c57737ed7c9f8ff2feafda2fbffa291711d4c4afef989b1b3
    SpellDescriptionVariables      79df159a5e88db2474404384781877c9f2f899e99f93a4008d37662db9a02f5b
    TraitDefinition                2f5ed7e34ff6b2d648efeb7560c12feb08d29aa4a98e093000d26eb536d5f991
    TraitDefinitionEffectPoints    84a734375f6297095c9be8b7bcd799655be4d6df8936c9f5a8e4bdef32361bae
    TraitNode                      b464b5ce83bee1abc213445d9ff141df6721f2111e1efecc1558f491e21621fb
    TraitNodeEntry                 3927295c4f20d6cc5f47ee7f14c3cec8b2a9bb26a7f10bf0e6df8ab59aee2ec9
    TraitNodeXTraitNodeEntry       707904b63bcf5908b7c10552cb692e22daf4c30b6779a9b02bbdb091fb4cfd7c
    CurvePoint                     ab767cfca3ef1acdd7b18f57e7e1a6514119315bd1b2c96a0c13ee2315983f18
