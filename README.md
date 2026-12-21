# Adonis

Galka Shade Harness, Shade Harness +1, Sombra Harness and Sombra Harness +1 now use the Summer Style fit. All four share Galka body model 129. The change is visual only and preserves their existing stats and equipment requirements. Equip any of the four normally. The 21 level 1 wardrobe items remain available through `!adonis`.

Custom level 1 fitted tanks and Summer Style for Hume male, Elvaan male and Galka in XI: Forever Offline.

Adonis 0.3.4 is a public playtest targeting Forever v0.4.28 with Ashita v4 and XIPivot. It has 21 equipment items, a wardrobe command and an installer for the Forever Mods page. Its installer detects Altonis and merges the active armor table into the Adonis overlay. Reapply Adonis after changes to Altonis or other armor packs.

## Installation

See the [installation and compatibility guide](adonis/README.md) for requirements, item IDs, commands and the removal procedure.

## Build and test

Python 3 is sufficient to package the checked-in custom models and installer.

```powershell
python package.py
python -B test.py
```

The package command verifies all model hashes before producing the installable ZIP and SHA-256 checksum. The compatibility test uses a local Forever v0.4.28 installation and exercises the launcher in a temporary folder. It defaults to the original development installation path. Set ADONIS_FOREVER_KIT to select a different installation.

build.py is the development asset refresh script for the original sculpting workspace. It expects the Hume V13, Elvaan V11 and Galka source projects adjacent to this project. Normal packaging uses package.py with the committed custom DATs.

Live gameplay validation is pending.

## Squad Gear

With **Squad gets all gear** enabled, open **Squad Gear → Body**. Hume men, Elvaan men and Galka each get six tanks and Summer Style based on the squadmate's race. No inventory claim is needed. Given Gear and individual bags still require the gear. Forever lists granted gear first and caps the list at 150, so very large granted collections can crowd out styles.

Update through Mods and restart the world to load the item restrictions and Lua changes. The player command remains `!adonis summer` or `!adonis` followed by sandy, windy, bastok, jeuno, worker or ranger.

Version 0.3.3 refreshes the fast Squad Gear list. If Ashita still sees the original placeholder resources, type `/squadlab off`, reopen Body and click Reload to request the server list. Use `/squadlab on` to restore fast lists. Trading a player's race-specific version cannot unlock a different race's fit.

## 0.3.4 glove fit

All six tanks and Summer Style now leave hands to the Hands slot on all three races. The forearms taper inside cuffs, and the Hume upper chest blends into the collar. Shade and Sombra are unchanged.
