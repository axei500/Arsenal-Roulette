# Arsenal Roulette

**v0.1.0-beta.1 | Public beta | GAMMA only | English**

Find the best copy of a weapon, remember which stash holds it and let the wheel choose what you take out next. The Arsenal Manager recommends equipment you own. You collect and equip it yourself.

[Report a bug](https://github.com/axei500/Arsenal-Roulette/issues/new?template=bug-report.yml) | [Request a feature](https://github.com/axei500/Arsenal-Roulette/issues/new?template=feature-request.yml) | [Browse issues](https://github.com/axei500/Arsenal-Roulette/issues)

## Install with Mod Organizer 2

Get the **Arsenal Roulette** installer ZIP from [GitHub Releases](https://github.com/axei500/Arsenal-Roulette/releases). Choose the MO2 asset under **Assets**. The automatic source archives include repository files.

1. Close the game. Back up the matching **.scop and .scoc** files for your save together. Use a copy of your working GAMMA profile for the beta. A copied profile can still share saves or mod files with the original.
2. In your GAMMA instance of MO2, choose **Install a new mod from an archive** and select the **v0.1.0-beta.1** installer. Use **Arsenal Roulette** for the mod name. If asked for the data directory, select the level containing **gamedata**.
3. Enable one copy in the left pane. Place it below GAMMA's UI and Mod Configuration Menu (MCM) entries. Keep the existing GAMMA components enabled. Launch through this profile.
4. Look under **A** in **MCM / Arsenal Roulette**. Load a copied save and wait for the first update. Press **F8** in the world or click **Arsenal Manager** in personal inventory. Rebind the key in **General** if another addon uses it.

## Your first draw

- Open **Overview / Reconcile**. In **Weapons**, select a variant and use **Next copy** to compare locations and weakest parts.
- Open a stash you trust. Click **Register with Arsenal**. Under **Stashes**, name it, check its contents or select **Show on PDA Map** with a charged PDA.
- Open **Randomizer**, choose **Primary** and **Equal variant**, then **Spin**. Check **Details** for the location. **Accept result** records your choice. Pick up the chosen weapon and equip it manually.
- Starting a new character? **Randomize My Journey** uses the creator's current shop and points. Return to the creator to review the kit and press **Start** there.

## Stashes across maps

Leave a rifle in Jupiter and it can still come up on a draw in Pripyat, even after restarting the game. Keep **Cached gear** checked in the Randomizer to include eligible equipment from registered stashes on other maps.

**[Cached]** shows the last recorded location and condition. Contents can change while you are away. Visit the stash and use **Overview / Reconcile** to refresh it. Uncheck **Cached gear** for verified copies only until the Manager closes. **Daily** and **Ironman** always require verification.

## Upgrade from a previous build

1. Keep the original save pair and old mod archive. Back up any changes to `gamedata/configs/arsenal_roulette/rules.ltx` and your profile's MCM configuration.
2. With the game closed, install the complete ZIP. To retain an old installation for rollback, give the beta a separate MO2 entry and disable the older one in the test profile. Otherwise choose **Replace** only on the correct Arsenal Roulette entry. Avoid Merge. Check for older copies installed under a different name.
3. Reapply custom rule entries to the new rules file if needed. Leave MCM settings in place. Check your key, draw style and stash options before playing. There is no reset step.
4. On a copied save, reconcile and check a known stash, a duplicate, history and challenge locks. Save to a **new slot**, exit the game, relaunch and reload that slot. Keep your original pair until everything matches.

The beta uses the same save format as alpha.3 through alpha.13 and the same setting keys and defaults as alpha.13. It reads recognized older records from formats 1 and 2. Visit older stashes to verify partial counts. A save without an Arsenal record starts tracking from the first scan. Earlier sales and dismantling cannot be reconstructed. A newer unsupported format suspends tracking to protect its data.

## Compatibility and limits

- **GAMMA is the only supported modpack.** The reference profile used definition 920, Anomaly 1.5.3 and Modded Exes 20261127 with GAMMA support. This identifies the reference setup. Other pack versions and additional overrides need testing. Standalone Anomaly and other modpacks are unverified.
- Use GAMMA's bundled MCM, inventory, game callbacks, storage system and character creator. PDA pins use DXML. Other addons that replace these interfaces can hide controls or markers and change available gear. Only English is covered.
- The catalogue estimates what can be collected. Overall condition can hide a damaged part. Firing counts reflect events the game reports. A missing reading stays unknown.
- Failed inspections, unavailable local stashes and missing or replaced boxes stay out of draws. Stash registration gives no protection against removal or replacement. Markers may overlap. A lost box can remain listed for review.
- A full kit can have gaps because slots share space or a suit rules out a helmet or backpack. Large wheels can be slow or hard to read. Try a narrower filter or **Result only (no animation or sound)**.

## Warnings and rollback

If a **Busy Hands** warning appears, choose **Return to Main Menu** and exit. Before restarting, copy the latest X-Ray log from `Anomaly/appdata/logs`. Keep your last known-good save pair. Avoid continuing from the emergency save. See the [FAQ](docs/FAQ.md) and [bug report template](docs/BUG-REPORT.txt).

To remove the addon, close the game and disable its MO2 entry. To roll back, restore your previous mod configuration and matching pre-beta save pair. A later save may retain unused tracking data. Leave the binary sidecar intact.

## Bugs and feature requests

Search [GitHub Issues](https://github.com/axei500/Arsenal-Roulette/issues) first. Add new details to a matching issue or open a separate issue for each problem or idea.

- For a bug, include the addon version, GAMMA build, steps and expected result. If the game shows Busy Hands, preserve the log before restarting. Share only relevant excerpts with names and personal paths removed. Keep your save files private.
- For a feature request, describe the situation in game, what you want to do and how the change would help.

## Credits and further reading

**Huax** created Arsenal Roulette. **OpenAI Codex** assisted with development, debugging, automated testing and release preparation.

Thanks to GSC Game World for S.T.A.L.K.E.R., the Anomaly and Modded Exes teams, Grokitach and the GAMMA contributors, RavenAscendant for MCM, Alundaio for the storage manager, the DXML contributors and the GAMMA addon authors whose interfaces this project uses.

Arsenal Roulette is an unofficial fan-made derivative of the S.T.A.L.K.E.R. games developed and owned by GSC Game World. It has no affiliation with or endorsement from GSC Game World, the Anomaly team or the GAMMA team. [Support the original games](https://store.steampowered.com/franchise/stalker).

[Player guide](docs/USER-GUIDE.md) · [Changelog](CHANGELOG.md) · [Permissions](LICENSE.txt)
