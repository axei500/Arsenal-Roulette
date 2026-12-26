# Arsenal Roulette

**v0.1.0-beta.1 | First public beta | GAMMA | English**

You found a rifle in better condition. Is its barrel any good? Where did you leave the other one? And when did you last take either of them out of the stash?

Arsenal Roulette keeps track of the equipment you own in GAMMA. Compare the find against your collection, mark the stash where you leave it and spin for the kit you'll take on your next trip. The wheel recommends a loadout from your collection. You decide what to carry.

## Know what to keep

Open **Arsenal Manager** with **F8** or from your personal inventory. Browse firearms, melee weapons, armor, helmets and backpacks. See which variants you're missing, which ones you used to own and how many copies you have now.

Two identical rifles can tell very different stories. Cycle between copies to check the weakest part, attachments, upgrades and location. Inventory symbols and item descriptions give you a quick comparison while you're still looting.

## Put your stashes on the map

Open a container and click **Register with Arsenal**. Give it a name and decide whether its contents belong in the draw. Keep your display collection out of the running while leaving your field supplies in.

Backpack pins on the PDA mark included, excluded and empty stashes. Select **Show on PDA Map** to find one with a charged PDA.

Left a rifle in Jupiter? It can still come up in Pripyat after you reload. **Cached gear** includes eligible equipment from participating stashes on other maps. **[Cached]** shows the last recorded location and condition. Visit the stash and use **Overview / Reconcile** to refresh the record. Uncheck **Cached gear** to roll verified copies only. **Daily** and **Ironman** always require verification.

## Let the wheel choose

Roll a single slot or build a full loadout. Narrow the pool by repair class A–D, weapon category, caliber, location, condition or available reserve ammunition. Try **Primary** with `where=stash used=no` to rediscover a stored gun with no recorded firing events on that copy.

**Equal variant** gives each eligible model one entry. **Equal item** gives each copy its own chance. Follow the gold pointer to the winner, then open **Details** to see which copy to collect. Accepting a result records your choice. You still retrieve and equip the gear yourself.

## Take a challenge

- **Forgotten Arsenal** favors weapons you fire less often.
- **Repair Challenge** favors worn equipment and picks the weakest qualifying copy of each variant.
- **Combat Ready** checks both overall condition and the weakest recorded part against your thresholds.
- **Ironman** locks a slot for this mode and save once you accept its result.
- **Daily** gives you one full-kit draw per in-game day. Drawing it spends the chance, even if you close the window.
- **Expedition** keeps your accepted kit in Statistics as a retrieval list until you change maps.

## Randomize My Journey

Starting fresh? Roll an unlocked faction and choose a weapon, armor and helmet from the character creator's available offers. Add Backpack, Melee or Supplies independently. Journey uses the current point budget and shop. Changing faction rebuilds the shop, so roll that first. Review the summary, return to the creator and make your final edits before pressing **Start**.

## Make it yours

Statistics shows acquisitions, discoveries, firing events and draw history. See what you reach for most, then try a run with something else.

Open **MCM / Arsenal Roulette** to change the hotkey, inventory symbols, colors, stash pins, readiness thresholds, rerolls and starting stages. Use the wheel, switch to a horizontal reel or choose a silent result. Reduced motion, high contrast and monochrome options are available.

## Install and upgrade

This English beta supports **GAMMA only**. The reference profile uses definition 920. Other modpacks and standalone Anomaly are unverified.

1. Close the game and back up the matching **.scop** and **.scoc** files. Keep any custom `rules.ltx` edits.
2. Install **Arsenal Roulette-0.1.0-beta.1.zip** through Mod Organizer 2. Enable one copy below GAMMA's UI and MCM entries in the left pane. When upgrading, replace the previous files completely or disable the old entry.
3. Load a copied save, press **F8** and choose **Overview / Reconcile**. Check your settings, save in a new slot and reload. The beta keeps alpha.13's save format and MCM keys.

The catalogue is an estimate. Very large wheels can be hard to read, and a full draw may skip slots that conflict. Extra UI or starting-loadout mods can affect controls. See the included player guide and FAQ for details.

## Bugs and feature requests

Visit [Arsenal Roulette on GitHub](https://github.com/axei500/Arsenal-Roulette) for the source code. Search [GitHub Issues](https://github.com/axei500/Arsenal-Roulette/issues) before opening a new report. If someone has already reported the same problem, add your findings there.

- **Bug reports** should include your Arsenal Roulette version, GAMMA build, steps to reproduce and what you expected to happen. The ZIP includes a report template.
- **Feature requests** should describe what you're trying to do in the game and how the change would help. Please keep each request to one idea.

**If Busy Hands appears**, return to the main menu and copy the latest X-Ray log from `Anomaly/appdata/logs` before restarting. Include the draw style, pool size and nearby `[GAR]` or `[BusyHandsDebug]` lines. The original trigger remains under investigation. Issues are public, so remove personal details and local paths from excerpts and keep your saves private.

## Credits

Arsenal Roulette by **Huax**.

**OpenAI Codex** assisted with development, debugging, automated testing and release preparation.

Thanks to the Anomaly and Modded Exes teams, Grokitach and the GAMMA community, RavenAscendant for MCM, Alundaio for the storage manager, the DXML contributors and the addon authors whose work makes this setup possible.

Arsenal Roulette is an unofficial fan-made derivative of the S.T.A.L.K.E.R. games developed and owned by GSC Game World. It is independent of GSC Game World, Anomaly and GAMMA. [Support the original games](https://store.steampowered.com/franchise/stalker).
