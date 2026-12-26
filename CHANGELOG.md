# Arsenal Roulette changelog

## v0.1.0-beta.1 | First public beta

### In this release

- Browse tracked firearms, melee weapons, armor, helmets and backpacks in Arsenal Manager. Compare copies, weakest parts, modifications and storage locations.
- Register stashes from the loot window. Rename them, control which ones take part in draws and find them on your PDA.
- Keep eligible gear from distant stashes in ordinary draws across map changes and restarts. The Manager marks cached copies and lets you switch to verified gear only. Daily and Ironman always require verification.
- Roll one slot or a full kit with eight modes, repair-class filters, copy policies and configurable rerolls. Choose the wheel, horizontal reel or a silent result.
- Use Randomize My Journey for a faction and starting kit within the character creator's budget.
- Review your history and statistics, export a report to the X-Ray log and customize the addon in MCM.

### Stability and upgrades

- Spin and Reroll wait for the next UI update. An engine warning during the final result screen now blocks further actions on that draw until the window closes.
- A warning during a spin's inventory scan stops the incomplete scan from replacing the index. The engine's emergency save skips an extra inventory scan, even if the warning originated elsewhere.
- When a tracked item cannot be inspected, its matching record stays unverified and out of draws until a successful scan. A temporary read error no longer assigns it a new copy number.
- Corrected spin and Statistics log fields carry over from alpha.13. New spin entries include the beta version.
- The save format, MCM settings and defaults carry over from alpha.13. Stash exclusions still apply. The addon checks the selected copy again when you accept a result. No new game or settings reset is required by the addon.

The original Busy Hands trigger remains unconfirmed. Keep a backup and report any recurrence with the X-Ray log.
