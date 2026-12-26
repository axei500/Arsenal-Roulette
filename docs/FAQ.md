# Arsenal Roulette FAQ

## Do I need a new game?

You can start tracking on an existing GAMMA save. Back up its matching .scop and .scoc files first. The first scan finds current equipment. It cannot reconstruct gear you sold before installing the addon. Register each stash you want included. **Randomize My Journey** is available during character creation only.

## Is standalone Anomaly supported?

GAMMA is the only supported modpack for this beta. Standalone Anomaly and other modpacks have not been verified. A different inventory, PDA, MCM or character creator can affect the controls.

## I upgraded. Where are my settings and records?

Check **MCM / Arsenal Roulette** under **A**. Your preferences belong to MCM. Stash registrations, history and challenge locks belong to the save. Verify that only one version is enabled in MO2 and that the .scoc matches the .scop. Load your original pair with the previous version if records are unexpectedly missing. Avoid overwriting that pair or resetting Statistics while diagnosing.

## Why does F8 do nothing?

Close other menus and try **Arsenal Manager** at the bottom of personal inventory. It hides during loot, trade and repair. Check the enable switch and key in **General**. If the MCM page is missing, verify that MO2 shows `gamedata/scripts/gar_main.script` from the enabled addon and restart the game.

## What do N, =, +, V and ? mean?

**N** means no known copy. **=** means you own a verified copy. **+** flags higher overall condition. **V** marks a related variant and **?** means the information is uncertain. Check the actual parts before deciding what to keep. A higher overall number can still hide a worse barrel.

## Why is my stash missing from the wheel?

Open a supported container and click **Register with Arsenal**. Keep it included and check both **Ownership tracking / Include registered storage** and **Randomizer / Include verified stash contents**. Visit it and use **Overview / Reconcile**. Only verified copies from an available stash on your current level qualify. A cached count or PDA pin alone is insufficient. A missing or replaced box needs manual review.

## Why can't I see a marker?

Check visibility under **Stashes and PDA**. Empty pins are grey, excluded pins are yellow and active pins are green. Zoom in if another marker overlaps. **Show on PDA Map** needs a charged personal PDA. Give the 3D PDA time to open. You can still use the Stashes list if the map cannot focus.

## How can I roll just the guns sitting in storage?

Choose **Primary**, type `where=stash` and click **Apply**. For repair classes B and C, choose **Gun classes / Deselect all**, click **B** and **C**, then **Show matches**. If the list is empty, check availability, **Clear** the filters and try **Clear exclusions**. Use **Pick filters** for weapon categories.

## Why are there fewer segments than guns?

**Equal variant** gives each eligible variant one entry. **Equal item** gives each eligible physical copy an entry. Weighted modes can change the odds even when the segments look equal. With more than 40 entries, the name list follows the pointer in pages. The wheel still includes the whole eligible pool for the displayed slot.

## I accepted a draw. Where is the weapon?

Use **Details** to see its location. Accepting records a recommendation. Retrieve the selected copy and equip it normally. A full kit shows the first successful slot on the wheel. Review the list for skipped slots. Melee and Sidearm share a cell, and some suits block a helmet or backpack.

## Why can't I reroll?

Check the reroll switch and limit in **MCM / Arsenal Roulette / Randomizer**. **Daily** consumes the full-kit draw when the result is drawn, even if you close it. **Ironman** locks the selected slot in that mode for that save when you accept. Resetting statistics leaves these locks in place. **Expedition** keeps an accepted retrieval list in Statistics until you change maps.

## Can I still choose my starting equipment?

Yes. Set your name, difficulty and economy first. A faction change rebuilds the starting shop and can clear previous choices. Empty stages can mean no affordable offer is available. Use **Continue** to skip one. **Return to creator** keeps accepted choices and lets you edit before pressing **Start**. Backpack, Melee and Supplies are optional under **New game**.

## How do I skip the animation?

In **Randomizer / Draw style**, choose **Result only (no animation or sound)** for a silent selection. **Reduced motion** settles the visual immediately. The same eligibility checks and challenge rules apply.

## What should I do about Busy Hands or a crash?

1. If prompted, select **Return to Main Menu** and exit the game. Keep your last good save pair.
2. Before relaunching, copy the latest X-Ray log from `Anomaly/appdata/logs`. Save the first error, surrounding lines, stack trace and any `[GAR] spin=`, `engine warning`, `! [GAR]` or `[BusyHandsDebug]` entries.
3. Remove personal paths, account names and private chat from anything you share. Fill in the [bug report](BUG-REPORT.txt). The last logged phase helps locate the event. It does not identify the cause by itself.
4. If you choose to retest, use a copy of the last good save and **Result only** first. Stop if the warning returns. A crash or unexpected inventory change is worth reporting even if it happens once.
