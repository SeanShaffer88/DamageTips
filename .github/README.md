<p align="center"><img src="../Media/logo.png" width="180" alt="DamageTips logo"></p>

<h1 align="center">DamageTips</h1>
<p align="center"><strong>Add damage, healing, and mana details to WoW: Forever spell tooltips.</strong></p>

<div align="center">

[English](README.md) · [Español](../docs/i18n/README.es.md) · [Français](../docs/i18n/README.fr.md) · [Deutsch](../docs/i18n/README.de.md) · [Italiano](../docs/i18n/README.it.md) · [Português (Brasil)](../docs/i18n/README.pt-BR.md) · [Polski](../docs/i18n/README.pl.md) · [日本語](../docs/i18n/README.ja.md) · [简体中文](../docs/i18n/README.zh-Hans.md)

[![Release](https://img.shields.io/github/v/release/SeanShaffer88/DamageTips?label=release)](https://github.com/SeanShaffer88/DamageTips/releases/tag/v1.6.9) · [![Checks](https://github.com/SeanShaffer88/DamageTips/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/SeanShaffer88/DamageTips/actions/workflows/verify.yml) · [![Game](https://img.shields.io/badge/WoW-Forever%201.60.1-blue)](../README.txt) · [![License](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](../LICENSE.txt)

[Download ZIP](https://github.com/SeanShaffer88/DamageTips/releases/download/v1.6.9/DamageTips-1.6.9.zip) · [Release notes](https://github.com/SeanShaffer88/DamageTips/releases/tag/v1.6.9)

</div>

**Current release: 1.6.9.** Build 71542 has exact-export-checked power scaling for 184 spell ranks. Lightning Bolt, Fire Blast and Arcane Shot retain basic tooltips on 71542; 71427 is unverified. Offline checks passed; this release was not tested in-game. See the [71542 validation record](../docs/forever-71542-validation.md).

The localized quick guides are machine-assisted and await native-language review. They do not imply a localized addon interface. The English documentation remains the detailed reference.

Add damage, healing, and mana details to spell tooltips in WoW: Forever.

**On this page:** [Start here](#start-here) · [Guide](#help-and-reference)

## Start here

Download the current add-on ZIP. Advanced estimates depend on a supported game build; basic tooltip details remain available when those estimates are switched off.

[Download the add-on ZIP](https://github.com/SeanShaffer88/DamageTips/releases/latest)

DamageTips adds DPS, HPS, absorb amounts, and mana costs to action bar and spellbook tooltips in **World of Warcraft: Forever**. It can also show damage or healing per mana, compare spell ranks, and estimate how many casts your current mana can sustain.

[See the release notes](https://github.com/SeanShaffer88/DamageTips/releases/latest).

## Install

1. Exit WoW. If you're upgrading, back up your existing `DamageTips` folder and its SavedVariables outside `Interface/AddOns`.
2. Extract the ZIP into `_forever_/Interface/AddOns`. The TOC should be at `_forever_/Interface/AddOns/DamageTips/DamageTips.toc`. Keep your SavedVariables to retain your settings.
3. Start WoW, enable DamageTips in the AddOns list, and type `/dtips` to open settings.

## Help and reference

<details>
<summary>Usage and troubleshooting</summary>

## Use DamageTips

- In **Lines**, choose what appears in your tooltips. Hold **Shift** over a spell for its breakdown when Shift details are enabled.
- In **Calculation**, choose whether to include periodic effects. Mixed spells keep their direct damage or healing when you turn periodic effects off.
- In **Advanced**, import or export settings and toggle the minimap button.
- Run `/dtips status` for the detected build, verified spell model count, and estimate settings. Run `/dtips help` for more commands.
- Run `/dtips why <spellID>` for a learned spell rank to check whether DamageTips can calculate Expected DPS or HPS. Copy the selected report with **Ctrl+C**, or find it in local chat when the dialog is unavailable.

## Screenshots

Click either screenshot to view it at full size. These examples are from an earlier build.

<table>
  <thead>
    <tr>
      <th scope="col">Healing Touch</th>
      <th scope="col">Wrath</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="top">
        <a href="../docs/screenshots/healing-touch.png?raw=true"><img src="../docs/screenshots/healing-touch.png" alt="Healing Touch spellbook tooltip with HPS, HPM, mana cost, and Expected HPS" width="360"></a>
        <br><strong>Expected HPS: 52.4</strong>
      </td>
      <td align="center" valign="top">
        <a href="../docs/screenshots/wrath.png?raw=true"><img src="../docs/screenshots/wrath.png" alt="Wrath spellbook tooltip with DPS, DPM, mana cost, and equal-level PvE Expected DPS" width="360"></a>
        <br><strong>Expected DPS: 13.0 (equal-level PvE)</strong>
      </td>
    </tr>
  </tbody>
</table>

## Compatibility

DamageTips targets WoW Forever 1.60.1 (Interface 16001). **Spell and attack power scaling** and **Expected DPS and HPS** are off by default and appear only for supported ranks on the checked builds. Historical checks include **70888**, **70938**, and **71346**. Current 1.6.9 adds exact-export-checked power scaling for 184 ranks on **71542**; 71427 remains unverified. See the release-specific note above. Turn them on in **Lines**. Build 71346 supports power scaling for 58 ranks and expected damage or healing for 47.

DamageTips reads English and common German spell descriptions. In other languages, it can still show readable information from the game, such as mana cost.

</details>

<details>
<summary>Versions and roadmap</summary>

## What's new in 1.6.5

- The GitHub bug report form has an optional field for `/dtips why` output when Expected DPS or HPS is missing.

## What's new in 1.6.4

- `/dtips why` explains estimate availability for a specific spell rank and gives a next step when one is available.
- Release checks save the verified install ZIP and its SHA-256 checksum. [Release guide](../docs/release.md).

## What's new in 1.6.3

- GitHub Actions runs the Lua and Python suites and checks the install ZIP on version tags.

## What's new in 1.6.2

- Wild Growth ranks 1–3 show power scaling and Expected HPS per recipient on build 70938 when you enable those lines.
- All three Riptide ranks regain healing lines and can show scaling and Expected HPS on build 70938. Holy Light, Flash of Light, and Lesser Healing Wave gain scaling and baseline Expected HPS across 21 ranks.
- Next-rank comparisons now include healing per cast and healing per mana when the next learned rank is readable. Wild Growth comparisons stay per recipient.
- Open stock spellbook tooltips on build 70938 refresh when Shift, the target, or spell data changes. DamageTips defers its refresh during combat lockdown.
- Use the offline combat-log validator in the source checkout to check Forever 70938 healing models. [Validator guide](../docs/forever-combat-log-validator.md).

[Full manual](../README.txt) · [Changelog](../CHANGELOG.txt) · [Credits](../CREDITS.txt) · [License (GPL-3.0-or-later)](../LICENSE.txt) · [Report an issue](https://github.com/SeanShaffer88/DamageTips/issues/new?template=bug_report.yml)

</details>
