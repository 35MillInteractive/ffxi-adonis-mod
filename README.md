# Adonis

Galka Shade Harness, Shade Harness +1, Sombra Harness and Sombra Harness +1 now use the Summer Style fit. All four share Galka body model 129. The change is visual only and preserves their existing stats and equipment requirements. Equip any of the four normally. The 21 level 1 wardrobe items remain available through `!adonis`.

Custom level 1 fitted tanks and Summer Style for Hume male, Elvaan male and Galka in XI: Forever Offline.

Adonis 0.3.8 is a public playtest for Forever v0.4.28, v0.5.7, v0.5.8, v0.5.9 and v0.5.10 with Ashita v4 and XIPivot. It has 21 equipment items, a wardrobe command and an installer for the Forever Mods page. Its installer detects Altonis and merges the active armor table into the Adonis overlay. Reapply Adonis after changes to Altonis or other armor packs.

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

## 0.3.5 Galka armor fits

Equip the existing items normally. Each appearance is shared by all Galka using that model. Item IDs, stats, jobs and levels stay the same.

| Body model | Armor sharing this appearance |
| --- | --- |
| 16 | Beetle Harness, Bone Harness, their +1 versions and Healing Harness |
| 5 | Chainmail, Silver Mail, their +1 versions, Bannaret Mail, Outrider Mail and the two Hexed Haubert records |
| 12 | Royal Squire's Chainmail including +1 and +2, Iron Ram Chainmail, Banded Mail and Banded Mail +1 |
| 13 | Royal Knight's Chainmail |

This build gives 30 Galka models sleeveless armor with Summer Style arms. It keeps the Hands slot separate. The original Shade and Sombra fit remains unchanged. The full table below lists one representative name per model. Other items sharing each model get the same look.

| Model | Family | XIPivot path |
| --- | --- | --- |
| 5 | Chainmail | ROM/56/116.DAT |
| 12 | Royal Squire | ROM/56/123.DAT |
| 13 | Royal Knight | ROM/56/124.DAT |
| 14 | Darksteel | ROM/56/125.DAT |
| 15 | Bronze | ROM/56/126.DAT |
| 16 | Beetle | ROM/56/127.DAT |
| 26 | Coral Scale | ROM/57/9.DAT |
| 27 | Gavial | ROM/57/10.DAT |
| 28 | Scale | ROM/57/11.DAT |
| 34 | Scorpion | ROM/57/16.DAT |
| 35 | Demon | ROM/57/17.DAT |
| 40 | Haubergeon | ROM/57/22.DAT |
| 41 | Byrnie | ROM/57/23.DAT |
| 52 | Iron Scale | ROM/119/43.DAT |
| 53 | Steel Scale | ROM/121/115.DAT |
| 56 | Coral Harness | ROM/121/118.DAT |
| 58 | Hauberk | ROM/121/120.DAT |
| 60 | Dragon Mail | ROM/121/122.DAT |
| 62 | Crimson Scale | ROM/125/17.DAT |
| 63 | Adaman | ROM/125/18.DAT |
| 100 | Hecatomb | ROM/127/94.DAT |
| 110 | Dragon Harness | ROM/130/36.DAT |
| 128 | Hydra Harness | ROM/145/39.DAT |
| 150 | Alumine | ROM/154/89.DAT |
| 164 | Hydra Haubert | ROM/154/31.DAT |
| 219 | Cobra | ROM/199/70.DAT |
| 221 | Iron Ram | ROM/201/52.DAT |
| 239 | Perle | ROM/249/13.DAT |
| 328 | Fulad | ROM/272/20.DAT |
| 336 | Dux | ROM/282/94.DAT |

## 0.3.8 Forever v0.5.10

Adonis now supports Forever v0.5.10 as well. When Altonis updates on the same PLAY, Adonis checks its armor again afterwards. The items and armor models are unchanged.

## 0.3.7 Forever v0.5.8 and v0.5.9

Adonis now supports Forever v0.5.8 and v0.5.9 as well. It also keeps working while Altonis waits for a version that supports your Forever. The items and armor models are unchanged.

## 0.3.6 Forever v0.5.7

Adonis now supports Forever v0.5.7 as well as v0.4.28. It also accepts the Time Mage access that Altonis adds to all-job gear, which used to stop an update or reapply with "Unrelated records in item_equipment". The items and armor models are unchanged.
