# Arsenal Roulette player guide

**v0.1.0-beta.1 | Public beta | GAMMA | English**

## Inspect and collect

Press **F8** in the world or click **Arsenal Manager** below your personal inventory grid. The button closes the inventory and opens the Manager. It stays hidden during trade, repair and looting. To change the key, open **MCM / Arsenal Roulette / General**, select **Arsenal Manager hotkey (default F8)**, press the new key and apply. The inventory button has its own switch there.

The Manager uses a nine-row page. Click an entry to inspect it. Use the arrow keys to navigate tabs and rows, Enter to select, Space for the first action and Escape to close when the search field has no focus. **Guide** displays filter help.

Long descriptions have **Prev detail** and **Next detail** on either side of the page count at the bottom of the right panel. They cycle through the details of the selected item. For example, on **Detail 1 / 2**, click **Next detail** to see the remaining parts. Use the buttons below the left list to move between groups of entries.

**Overview** separates verified copies, last-known copies and distinct variants. Cycle **Group by** to see progress by group, configuration category, repair label, caliber and family. The percentage is an estimate based on valid catalogue sections. Items actually observed can appear in the browser even when excluded from that denominator.

Weapons includes melee equipment. Armor, Helmets and Backpacks have their own tabs. Collection includes missing and previously owned variants. **Next copy** cycles through the physical instances, showing location, acquisition time, part readings, installed upgrades and attachments. The detail panel shows item and component names from the game. **Condition** measures the whole item. **Weakest part** shows the lowest recorded part condition. Unknown means the reading is unavailable. The copy number distinguishes identical items, including two guns with the same condition in one stash. The carried ammo count is compatible loose reserve ammunition. It excludes loaded rounds and remote storage.

## Ownership display

| Symbol | Default | Meaning |
| --- | --- | --- |
| N | Green | No known copy |
| = | Blue | Verified exact variant |
| + | Yellow | Higher overall condition than every known copy, with no pending offline copies |
| V | Orange | A different variant in the same configured family is verified |
| ? | Gray | Data unavailable or only last known |

The description reports the best overall condition and the best lowest part reading separately. A part improvement is marked [+]. Differences use the copy with the highest overall condition as the comparison. The addon reads existing part data without generating it. A higher condition value alone can be misleading on this profile.

## Stashes

### Register at the container

1. Open a nearby backpack stash, supported furniture stash or ordinary inventory box you control. The header above the left item grid shows **Register with Arsenal**. Opening or placing a box alone leaves it unregistered.
2. Click once. The entry starts included in Roulette. An empty box qualifies. A native player marker can supply the name. Otherwise Arsenal Roulette uses the region and object number.
3. Choose **Rename Stash**, edit the name and press **Save name**. Names are limited to 38 bytes. **Cancel** abandons the edit. The label belongs to Arsenal and leaves the original game marker unchanged.
4. **Exclude from Roulette** keeps the stash in the collection. **Include in Roulette** restores participation. **Unregister Stash / Confirm** removes only the Arsenal entry and pin.

The game can pack up a deployed bag when its last item is removed. An empty box that still exists stays registered. A confirmed lost box remains listed as missing. Check the original location before unregistering it. Register only world containers you trust. Registration gives you no control over who can use or remove them.

### F8 / Stashes

Select a row to see its region, name, availability, item breakdown and tracked equipment. Use **Sort** to cycle name, region and descending item count. Edit the top field and choose **Rename** or **Save**. You can also change participation, unregister or **Show on PDA Map**. **Reconcile** checks carried items and registered boxes currently available to the game.

- **Stored** sums last observations, including cached counts. One physical inventory object counts once. An ammo box counts as one object. Weapons include melee, armor includes helmets, and other includes backpacks and supplies. A question mark means no complete reading. A plus sign marks a lower bound from an older save.
- **Included** counts participation switches even when a box is offline. **Eligible** counts distinct copies under the current mode, equipped suit and global rules before slot and search filters. The header breaks eligible copies down by verification status. A full loadout may have different restrictions after selecting a new suit.
- **Verified** means a live scan saw the box. Individual items that could not be inspected stay **Last known** and cannot be drawn. **Needs a scan** means the box needs a successful local scan. **Missing** indicates confirmed retirement or a conflicting identity.

### Drawing from another map

The Randomizer starts with **Cached gear** checked. If you leave Jupiter, save in Pripyat and restart the game, ordinary draws still use qualifying equipment saved in included Jupiter stashes. The Manager lists **[Cached]** next to each remote location. Eligible counts refer to copies. Equal variant can show fewer segments when you own duplicates.

The saved readings can be out of date. Look in **Details** for the stash name and region. Visit the stash and use **Overview / Reconcile** to verify its contents. A successful scan replaces the saved list, even if the stash is now empty. Keep using normal inventory controls to collect the item.

Uncheck **Cached gear** to restrict draws to verified copies until the Manager closes. **Daily** and **Ironman** always use verified gear. Other modes apply their usual rules to the saved readings. A copy on the current map that cannot be inspected stays out until a live scan succeeds. A summary or pin alone never supplies a candidate.

### PDA

Green backpack pins mark participating stashes, yellow pins mark excluded ones and grey pins take precedence for confirmed empty boxes. Hover for the Arsenal name, region, participation, counts and cache status. A missing object cannot hold a reliable pin. A remote box can still show a pin if its server identity matches.

**Show on PDA Map** requires a charged personal PDA. It opens the native map and requests the saved region and position. With the 3D PDA, allow the draw animation to finish and raise the screen if needed. If exact centering is unavailable, look for the backpack pin in the named region. Focus does not turn hidden markers back on.

Under **MCM / Arsenal Roulette / Stashes and PDA**, all five options default to on. Toggle all Arsenal markers, tooltip contents, excluded pins, empty pins or registration notices independently. The Randomizer setting **Include eligible stash contents** controls both local and remote stash candidates. Use **where=stash** in the Randomizer to limit a draw to eligible stored gear.

## Search and filtering

Use **Pick filters**, click values, then **Next field** or **Show matches**. A second click clears a value. Terms within a field are alternatives. Separate fields must all match. You can also type a name or query in the top field and press **Apply**. Use **Clear** to remove the query. Use underscores for spaces.

| Query | Effect |
| --- | --- |
| kind=smg,shotgun kit=A,B min=75 part=80 where=stash eq=no | Two categories, either repair class, condition and part floors, eligible storage, exclude equipped |
| state=missing,previous | Catalogue entries with no currently recorded copy |
| state=duplicates | Variants with multiple records |
| state=old | Variants with last-known records in the browser, qualifying cached copies in the Randomizer |
| state=owned | Verified copies in the Randomizer, variants with a verified copy in the browser |
| state=repair | Below a readiness threshold or missing required part readings |
| where=pack max=65 | Carried copies at or below 65 percent |
| up=yes att=yes picked=no | Modified items with attachments and no recorded accepted draw for that variant |
| ammo=yes used=no | Compatible carried reserves and no recorded firing events for this copy |
| cost=350 | A maximum price of 350 starting points in Journey |

Other fields include group, cal, family, variant and state=ready or state=owned. The picker and detail panel show readable labels. The search box keeps editable filter syntax such as kind=w_rifle or kit=rifle_5. Gun classes match the inventory repair badge. You can also use kit=C. Map codes such as where=l09_deadcity still work. Some filters cannot match a slot with no parts, ammunition or other required information.

## Draw equipment

1. Choose **Randomizer** and use the **Slot**, **Mode** and **Copy policy** dropdowns. Daily and Expedition lock the slot to **Full**. For a full kit, open **Choose slots**. Sidearm and Melee share a cell. A suit can block a helmet or backpack.
2. Open **Gun classes**. The letters match the repair badges on your inventory icons. To spin only B and C, press **Deselect all**, tick **B** and **C**, then press **Show matches**. **No badge** appears when you have guns with an unknown or missing repair type. Counts include all tracked guns, even those excluded from a draw. Class choices leave other gear available in a full kit. To narrow by weapon type as well, use **Pick filters** and select a **Category**.
3. Review eligible rows and exclusion reasons. Highlight a copy and press **Exclude copy** to omit it. **Clear exclusions** restores manually excluded copies. **Select all** inside Gun classes restores every class. **Clear** above the list clears both search and class filters. Class choices last until cleared or the Manager closes.
4. Click **Spin**. The first segment is at the top. Follow the gold pointer clockwise or watch the centre for the current icon, name and repair class. The selected segment and winning close-up stay visible until you act. A full kit shows the first successful slot, then **Details** lists all picks and skipped slots.
5. Choose **Accept result**, **Reroll**, **To filters** or **Next slot** where available. The **Choose** copy policy exposes **Next copy** for a single-slot variant draw. Accepting logs your choice. Retrieve or equip items through the usual game menus.

Every eligible entry has its own segment. With 40 weapons, all 40 icons and names are visible at once during the spin. Above 40, the list follows the pointer in groups of 40. Above 48, the centre and the list show the numbers while the ring uses the extra space for icons. Narrow the pool with filters if the icons get too small.

**Equal variant** shows one segment per variant. Choose **Equal item** for a separate segment per physical copy. The chosen mode sets the odds, even when segments have the same size.

| Inventory badge | Color | Example from the target profile |
| --- | --- | --- |
| A | Blue | PM |
| B | Green | Mosin |
| C | Red | AK-74 |
| D | Yellow | AKM |

The repair class depends on the individual weapon. Two rifles can have different letters. Equipment mods can change those assignments.

| Mode | Rule |
| --- | --- |
| Equal variant | One ticket per exact variant. The default chooses the best overall copy with minimum part condition as a tiebreaker. |
| Equal item | One ticket per physical copy. |
| Forgotten Arsenal | Variant weight decreases with recorded firing events. |
| Repair Challenge | Favors lower readings and picks the weakest qualifying copy per variant. |
| Combat Ready | Uses the overall and part thresholds in MCM. Unknown required parts fail the check. |
| Ironman | Accepting seals that slot's Ironman draw for this save. Other modes and normal gameplay remain available. |
| Daily | Reserves the full loadout at draw time, once per in-game calendar day. Closing without acceptance consumes the draw. |
| Expedition | Accept a full loadout to keep a retrieval list in Statistics until a map transition. |

Reroll limits apply to the current draw sequence. Changing tabs or modes starts a separate sequence. Ironman and Daily restrictions are stored in the save. Returning to an earlier save restores that save's restrictions and history.

## Randomize My Journey

Enter a name and choose the normal difficulty and economy first. On the character creator, select **Randomize My Journey**. The draw uses unlocked faction controls. Click rows to include or exclude factions. **Eligible defaults** restores the configured exclusions. For a manual pick highlight the row and ensure it is checked, clicking again if necessary, then use **Use selected**. You can always return to the ordinary creator.

Accepting a different faction invokes GAMMA's rebuild of the starting shop and inventory. This resets the previous faction's starting selections, including manual choices. Use **Continue** to skip a stage.

**Weapon** pools primary and secondary choices from the current faction's shop in one draw. Each eligible choice appears once. Use **Pick filters** to narrow the list by category, kit, caliber, variant or cost. Accepting one result spends the displayed points and advances to Armor or the next enabled stage. The in-game Arsenal Manager still offers separate Primary and Secondary slots.

The default sequence is **Faction / Weapon / Armor / Helmet / Summary**. Under **MCM / Arsenal Roulette / New game**, enable **Starting backpack**, **Starting melee weapon** or **Starting supplies and items** individually to add those stages. **Starting helmet** has its own switch.

Equipment stages read visible, priced choices only. Free kit stays in the starting inventory. Empty stages are normal. Supplies may be repeated while points and stock remain.

**Summary** shows the faction, character, difficulty, points, and the complete paged inventory. Reroll controls refund affected choices from this Journey session using GAMMA's own controls. Choose **Return to creator** to keep your selections. Review your kit, name and starting location, then press the creator's **Start** button. Closing the overlay keeps accepted choices.

## Settings and logs

MCM holds the defaults for all seven groups. Set indicator RGB values as comma-separated integers from 0 to 255. High contrast and monochrome override individual colors. The Manager and Journey share **MCM / Arsenal Roulette / Randomizer**.

- **Draw style** defaults to **Wheel**. Choose **Horizontal reel** to return to the scrolling cards with a fixed centre arrow. **Result only (no animation or sound)** opens the selected item or loadout directly in the details panel. Acceptance, reroll limits and eligibility rules still apply.
- **Spin duration in seconds** ranges from 1 to 10 and defaults to 4. Try a slower spin for a large collection.
- **Reduced motion** and draws with only one eligible entry show the result immediately. Sounds use installed inventory cues in the world. Journey is silent.

Spin and Reroll write short diagnostic entries marked `[GAR] spin=` to the X-Ray log automatically. The General logging switch adds details about inventory scans.

In the Arsenal Manager, choose **Overview / Reconcile** to rescan your inventory and available registered boxes. Open **Stashes** to inspect each box. **Statistics / Export to log** writes counters, equipment records and draw history to the X-Ray log.

Open **MCM / Arsenal Roulette / Advanced** for the three maintenance actions.

- **Rebuild catalogue** refreshes equipment definitions and the index of owned items immediately.
- **Reset statistics for this save** asks for confirmation. **Yes** immediately clears counters, usage, selection totals, draw history and the Journey summary. This resets the usage weights for Forgotten Arsenal. Your items, known variants, registered stashes and challenge locks remain. Cancelling MCM afterwards does not undo this action.
- **Reset Arsenal Roulette settings** asks for confirmation before replacing pending Arsenal edits with defaults across all seven pages, including the F8 hotkey. Choose **Apply** to save. **Cancel** and discard to abandon all pending MCM edits, including pending edits for other mods. Choose **No** at the confirmation prompt to keep your pending edits.

The first two buttons appear only with a supported save loaded. You can restore profile settings from the main menu.
