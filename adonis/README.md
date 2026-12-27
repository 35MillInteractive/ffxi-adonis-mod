# Adonis 0.3.7  |  Public playtest

Galka Shade Harness, Shade Harness +1, Sombra Harness and Sombra Harness +1 now use the Summer Style fit. All four share Galka body model 129. The change is visual only and preserves their existing stats and equipment requirements. Equip any of the four normally. The 21 level 1 wardrobe items remain available through `!adonis`.

For XI Forever Offline v0.4.28, v0.5.7, v0.5.8 or v0.5.9 with Ashita v4 and XIPivot. Hume male, Elvaan male and Galka each get seven distinct Rare/Ex body items. Level 1, all 22 standard jobs, DEF 5, HP +5, MP +5 and STR, DEX, VIT, AGI, INT, MND and CHR +1 each. Each uses the same shirt icon. The command grants a free item for your race. There is no nation, rank or job restriction.

## Install on a test world

1. Finish any pending Altonis or Guardian changes first. Close the game and stop the world. Back up the world. The launcher warns that modded play affects Hardcore and Randomized shields. If you installed the 0.1.0 prototype, discard its items and remove it through Mods first. Its item numbers are different.
2. In Mods choose Add a mod and select Adonis-0.3.7.zip. Install and enable Adonis. The script adds the XIPivot entry automatically. You can keep Altonis enabled. The launcher manages module loading and backups.
3. Start the world and use !adonis for help. Leave one free inventory slot. Equip your chosen item in Body. Test with two different colors on screen, check name, stats, run and idle, then zone and relog.

| Command | Item | Finish | Hume | Elvaan | Galka |
|---|---|---|---:|---:|---:|
| !adonis sandy | San d'Orian Tank | Light red | 10374 | 10381 | 10853 |
| !adonis windy | Windurst Tank | Army green | 10375 | 10386 | 10854 |
| !adonis bastok | Bastok Tank | Navy blue | 10376 | 10387 | 10855 |
| !adonis jeuno | Jeuno Tank | Beige | 10377 | 10388 | 10856 |
| !adonis worker | Worker's Tank | Dark grey | 10378 | 10389 | 10857 |
| !adonis ranger | Ranger's Tank | Olive | 10379 | 10390 | 10858 |
| !adonis summer | Summer Style | Bare | 10380 | 10391 | 10859 |

## Updates and removal

Adonis checks the launcher registry and active XIPivot list at install and reapply. If Altonis is on, its English world armor table must be active and win over other packs supplying that table. If Altonis is absent or off, the installer uses the winning pack for each language or the game copy. A pending Altonis change, inconsistent pack list or occupied item or model slot stops installation. Fix the reported conflict, then reapply Adonis. Leave Altonis enabled if you want its content.

XIPivot reads whole tables. Adonis generates ROM/118/109.DAT and ROM/0/7.DAT in its own overlay from the current sources and places itself first. It preserves other entries in order. Item titles are English in both languages. The older 0.1.0 tables conflicted with Forever's HD cleanup.

**Reapply Adonis last in Mods after installing, updating, switching stages, disabling or removing Altonis, and after changing other armor packs.** Do this before Play. The launcher does not notify Adonis whenever other mods change. A stale merged table could hide edits or show obsolete names. Never distribute generated overlays.

To turn off or remove Adonis, first unequip and discard its items on all characters and clear deliveries. Stop the world, then use Mods. The script removes only its own entry from the current pack list. Removal stops if Adonis items remain in inventory or delivery records.

## Build notes

Body models 218, 474 and 513 through 517 use separate race-specific paths. Each texture has its own internal name. Hume uses V13 and Elvaan V11. Galka uses the six saved Kade tanks and the DetailBake bare body. The stock racial gilets are unchanged. Race selection is enforced by the claim command and client race masks. The server equipment table has no race column. Avoid GM transfers to unsupported races.

Public test build. The installer checks active overlays, file mappings and database slots. Custom NPC looks or scripts using these model numbers can still display these styles. Verified with isolated launcher file operations, a simulated SQL database, local client tables, simulated Altonis changes and LuaJIT mock characters. Live MariaDB, game rendering and multiplayer behavior remain unverified.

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
