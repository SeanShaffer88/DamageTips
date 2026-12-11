# Forever 1.60.1.71346 partial model validation

Scope: WoW Forever 1.60.1.71346, Interface 16001, compared with the
previously approved 1.60.1.70938 baseline. Reviewed 2026-12-10 Central.

- Restores power scaling for 58 reviewed ranks. Among them, 20 keep
  expected damage (Fireball and Arcane Missiles), 27 keep expected healing
  (Healing Touch, Flash Heal, Heal, and Greater Heal), and 11 Frostbolt
  ranks keep scaling only.
- On 71346, every other rank keeps the basic tooltip path. This includes
  Arcane Shot, Fire Blast, Lightning Bolt, Mind Flay, Starfire, Wrath,
  and the 70938-only healing table. It is not valid to infer that an
  unlisted rank is unchanged. Existing 70888 and 70938 output is unchanged.

## Evidence and limits

The [Blizzard US build feed](https://us.version.battle.net/wowf/versions)
reports 71346, build config c92e92629e8cc3b3e5c28db0b6429cc4. The installed
client executable also reported 1.60.1.71346. The official
[Forever hotfix list through December 9](https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-9-2026)
was reviewed for these spell families. The named Fireball reduction there
applies to the Deathless Sorcerer, not the reviewed player ranks. No
additional ranks were approved solely because their data happened to match.

The exact-build Wago DB2 CSVs supplied the same 23 table schemas as the
historical baseline. All 23 historical 70938 inputs matched the recorded
hashes. The validator checks the Arcane Shot base-damage change on all eight
ranks as a candidate-build fingerprint, then compares effects, costs, cast
times, tooltip dependencies, trigger chains, and relevant modifier inputs for
every approved rank. It reruns the existing numerical model checks on the
candidate. It does not give any new spell a coefficient, enable held-tooltip
replay on 71346, or establish live server behavior, other locales, or taint.

## Reproduce

Download each pinned table as TableName.csv from
https://wago.tools/db2/TableName/csv?build=1.60.1.71346 and the same
tables for 1.60.1.70938 into separate directories. Use Lua 5.1.

    python -B tools/validate_forever_71346_models.py --lua LUA --baseline DIR70938 --live DIR71346 --check

Use --emit-lua to print the block without editing source. The tests use the
actual Lua resolver and representative tooltip mocks; no game client was
launched and no live combat logs were used. Raw exports are not bundled.

## Candidate SHA-256 fingerprints

    Table                          SHA-256
    Spell                          4504f2fd5cbf07b5ef0d36f3913a57148db701ee8893b7f7345de3343618fb8f
    SpellName                      974e658c82e1ff04caaa9d40980f4edbaaedac0bd3bd86049b1b4645b80e2fff
    SpellEffect                    5553a57fd5025121d21fed544e1f7e23c28babe13e8759287cacb32aae147a8c
    SpellMisc                      d5b59a0d170e78bb465276a3788f52e0b3e5753fa6b3d018a4bf7d2eb8a771aa
    SpellClassOptions              79bbd63e3bfbbbe71baa5d36614dc55849d0db430ca59bea6591b49393dfeb93
    SpellLevels                    44a0cee399e1203655a12709c7d5773975be90fa0545df4b41101043c901c229
    SpellCategories                6bc9089052d51692a9386ef0ac5ea080fa08af69da9b4a57bf41c8c24c3bd49c
    SpellAuraOptions               d6ff158bcf28d3f9796e79768c7112fe5134a07ee9c5eabc030e724dab33654e
    SpellCooldowns                 00bc60aef48ea9848db613a8ede607a36a92b5f20df5ebe6c550ba0f27380e4f
    SpellPower                     d43b0717da328aee33d4ad6b4ca4ad27f2be0cade45404c93761a15cca4adbe4
    SpellShapeshift                1e007eb321086516603acd5eaf935aed556f3e9c29e7fa8f8303afdb01a43833
    SpellXSpellVisual              c6ba9d743c0c30ffa4e52a8b997604c7eb469e09f353ac5e6879ded583f401a6
    SpellXDescriptionVariables     107b3d23691955ed29b9f7a51705423b88e91a6672d1579ca53b8db59c3ddef3
    SpellCastTimes                 f94e1e3a3495d11af875fd7b007124fdd660a19ba626bc1de00a609da81f25d8
    SpellDuration                  6c1f9c6888c769c771514794ca41cb51a6214a2349c37783067a64e919eddd46
    SpellRange                     30734ead3acfb44c57737ed7c9f8ff2feafda2fbffa291711d4c4afef989b1b3
    SpellDescriptionVariables      79df159a5e88db2474404384781877c9f2f899e99f93a4008d37662db9a02f5b
    TraitDefinition                2f5ed7e34ff6b2d648efeb7560c12feb08d29aa4a98e093000d26eb536d5f991
    TraitDefinitionEffectPoints    35ab256cc265f20197bd1c6b41d0aae6e4c1b4d36338ebb23fe3c9c379ea57b8
    TraitNode                      b464b5ce83bee1abc213445d9ff141df6721f2111e1efecc1558f491e21621fb
    TraitNodeEntry                 b8af8d51dcee7f47d302ac292f65315d8b957fd0dcac060b229f71f84226b4cc
    TraitNodeXTraitNodeEntry       707904b63bcf5908b7c10552cb692e22daf4c30b6779a9b02bbdb091fb4cfd7c
    CurvePoint                     b1783e0b60daf39577d230dc8e4c4d1a31cf2dd658c2c9806f065b946e443c9f
