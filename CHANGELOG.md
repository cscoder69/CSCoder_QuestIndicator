# CS.Coder - Quest Indicator

## v1.2.14

- **Removed: the icon on quest items on the ground** (crates, herbs, sprouts). The game shows addons only one world object, the nearest in front of you, and only through a nameplate the addon had to switch on by changing game settings; it was never reliable and kept breaking with client updates. Its options (Quest items, their size and position, their own look and their count) are gone, and the game settings it changed are put back as they were before you used it. Quest mobs are not affected. For the game's own sparkle on quest items, use ForeverLootSparkles.
- **Renamed: "Bag for loot quests" is now "Bag on loot mobs"**, which says what it does: mobs that drop an item for your quest show a bag.

## v1.2.13

- **New: Bag for loot quests** (Icon section, off by default). Mobs that drop an item for your quest ("Wolf Hide: 2/5") show a bag instead of your icon; mobs you only need to kill keep your icon. The addon reads each objective's type from the quest log (and from Questie when it's loaded). 8 bag icons to pick from, in the same style as the others: leather, red, blue, green, purple, gold, plain and one in a circle. Suggested by D_Frankz.

## v1.2.12

- **Fix: no icon on quest items in the world** (for example Elune's Tear or Bathran's Hair in Ashenvale). On the current WoW Forever client (1.60.1.71427) `UnitExists("softinteract")` answers false for world objects, even though the game still names them, so the addon stopped before reading the object's tooltip. It now treats the object as present when the game names it, and recognizes it as a world object from its GUID too. Mobs were not affected. Thanks to the player who reported it with a test command.

## v1.2.11

- **Fix: endless errors in battlegrounds.** Entering a battleground, errors kept repeating until you typed /reload. The cause was this addon: to keep its own errors for `/cqi debug` it wrapped the game's error handler, which every error in the game passes through. That made the game treat its own error and chat code as touched by an addon ("tainted"). Battlegrounds hide many values from addons ("secret values"), and that tainted code then failed on them and raised a new error, which went through the wrapper again, over and over. The wrapper is gone, so `/cqi debug` no longer lists recent errors; nothing else changes.

## v1.2.10

- **Each character has its own profile**, named after it ("Name - Realm"): changes on one character no longer change the others. On update, every character that shared the "Default" profile gets its own copy of it, so nothing looks different. New characters start from "Default" when it exists, otherwise from the default settings. To share settings again, pick the same profile under Profiles > Existing Profiles.

## v1.2.9

- **New minimap button:** a "CS" button shared by every CS.Coder addon. With only Quest Indicator it works as before (left-click options, right-click on/off); with more CS.Coder addons installed (such as Class Indicator) one button opens a small menu to pick which one to open.
- New logo, in the setup guide too.

## v1.2.8

- **Removed:** quest pickup, auto turn-in and the Gameplay tab. The addon is about the quest icons only; your other options are kept.

## v1.2.7

- **Fix:** some mobs whose quest item is a drop showed no icon even though their tooltip listed your quest (for example a Strider young with "0/5 Moa Meat"). The game sometimes says these mobs aren't related to any quest; now the mob's own tooltip wins, including quest lines that only show in the tooltip on screen.
- New **/cqi why**: target a mob and see what the addon detects (helps with bug reports).

## v1.2.6

- Cleaner code: the addon now uses only the game's modern functions (no deprecated API left) and creates no unnecessary global variables.
- No change in what you see or how it works.

## v1.2.5

- New **Gameplay** tab in the options.
- **Quest pickup** (off by default): accepts the quests NPCs offer. Two modes:
  - **Automatic on talk**: talking to an NPC accepts all its quests.
  - **Button on the window**: an NPC with a list of quests gets an **Accept all** button; an NPC with a single quest is accepted at once.
  - Dailies and repeatables can be included or left out.
- **Auto turn-in** (off by default, separate switch): hands in finished quests. When you must choose a reward, nothing is done — you pick it.
- Hold **Shift** when you click an NPC to do everything by hand that time.
- Only NPCs: quests shared by players or started from items are never accepted by themselves.
- Never gets in the way of another addon that already does this (Questie's auto-accept / auto-complete, Leatrix Plus, QuickQuest, AutoTurnIn): the Gameplay tab tells you when one is active.
- Quest pickup is also on the setup guide's Extras page.

## v1.2.4

- **Level alert** (on by default): the icon turns red for quests above your level — light red at 2 levels above, red at 3, full red at 4 or more.
- **Hide during the fight** (off by default): a mob that is fighting you loses its icon; it comes back if the mob survives.
- **Questie as a helper**: when Questie is active, its data fills in the count for quest drops the game doesn't show. Without Questie (or with it disabled) nothing changes, and the game's own answer always comes first.
- Icons are now **always off in dungeons, raids and other instances**: WoW Forever locks nameplates and quest information there for every addon (Questie does the same). The options explain it next to an info icon.
- New setup guide page, **Extras**, with the two new options.
- **Fix:** in a group, a party member's unfinished objectives no longer mark mobs for you.
- **Fix:** no more errors when the game hides quest data from addons (for example a quest item's tooltip during combat); the icon simply stays as it was.
- **Lighter**: quest log updates are handled once per burst, nameplate changes are batched, sliders only redraw the look, and nothing runs while the addon is switched off.

## v1.2.3

- **Fix:** a mob needed by two quests kept no icon once one quest was done (for example 3/3 done, the other still at 2/8). It is marked again, with the count of the quest that still needs it when that quest names the mob.
- **Report a bug** button in the options window, with the link to the issues page.
- **/cqi debug**: a short report to copy (versions, client, language, main settings, place, other nameplate and quest addons, the addon's last errors), ready to paste in a bug report.
- Lighter with a full quest log and crowded areas (mob names are looked up once per quest log change).
- Every release is now checked automatically before it is published.

## v1.2.2

- **A new look**: the options open in their own window, with switches, gold buttons and sliders. The game's AddOns options keep a short page with an "Open settings" button.
- A green **check mark** when a mob is no longer needed.
- The **count pulses** when it goes up and turns gold when one is left.
- A chat line when a quest is **ready to turn in**.
- **Quest summary** on the minimap button.
- **Quick themes**: Classic, Subtle and Flashy.
- A play button next to each sound, and a **volume** slider.
- Icons **hide in instanced content** (dungeons and raids) by default.
- Safer with the nameplates dungeons hand out.

## v1.2.1

- A **setup guide** for new characters (`/cqi setup`).
- **Icon anchor**: top, bottom, left or right of the nameplate.
- Quest items can have their **own icon, float and glow**, and show the **count** too.
- Sharper, centred icons; new sounds; profile **export and import**; help on hover; what's new window.

## v1.2.0

- Progress text with fonts, formats, outline, colour and shadow; sound when an objective completes.
- 37 icons in 3 categories, picked from an icon window; one scrolling settings page; preview window.

## v1.1.0

- Profiles, 6 languages, colour by quest type, combat fade/hide, minimap button, smooth float.

## v1.0.0

- First release: quest mob icons, quest item icon, options panel.
