-- Run from the extracted installer with gamedata/scripts/*.script as arguments.
local scripts = {...}
assert(#scripts > 0, "No packaged scripts found")
for _, path in ipairs(scripts) do
    assert(loadfile(path))
end
print("Parsed " .. #scripts .. " packaged scripts")

-- Exercise the packaged database and randomizer with synthetic game objects.
local options = {minimum = 0, enabled = true, tracking = true, stashes = true, include_boxes = true}
gar_mcm = {get = function(key) return options[key] end}
gar_catalogue = {
    get = function(section) return {v = section, name = section, group = "Weapons", family = section} end,
    cell = function(slot) return slot end,
    fits = function(_, slot) return slot == "Primary" end
}
gar_filters = {
    parse = function() return {} end,
    metadata = function() end,
    copy = function() end,
    status = function() return true end
}
local region = "jupiter"
level = {name = function() return region end}
gar_database = setmetatable({}, {__index = _G})
local dbPath = "gamedata/scripts/gar_database.script"
if setfenv then
    setfenv(assert(loadfile(dbPath)), gar_database)()
else
    assert(loadfile(dbPath, "t", gar_database))()
end
dofile("gamedata/scripts/gar_randomizer.script")
dofile("gamedata/scripts/gar_wheel.script")

math.randomseed(42)
local mode = "Equal variant"
local function candidates()
    return pool("Primary", {}, mode)
end
assert(draw(candidates(), mode, "Best condition") == nil, "Empty pool returned a weapon")
local D = gar_database
local stash = {id=6, name="Depot", included=true, online=true, map=region,
               token="inventory_box@depot", x=1, y=2, z=3}
D.data().boxes.b6 = stash
local function gun(i)
    local sec = "weapon_" .. i
    return {id=i, sec=sec, v=sec, token="copy_" .. i, cond=80}
end
local carried, stored = {items={}}, {items={}, summary={weapons=25, armor=0, other=0}}
for i = 1, 2 do table.insert(carried.items, gun(i)) end
for i = 3, 27 do table.insert(stored.items, gun(i)) end
D.merge({pack=carried, b6=stored}, "day")
assert(candidates().copies == 27 and candidates().cached == 0)
local serial = D.data().items["3"].uid
region = "pripyat"
D.restore(D.save())
stash = D.data().boxes.b6
assert(not stash.online and stash.included)
-- The tracker supplies this evidence only after checking the remote box.
D.merge({pack=carried, b6=false}, "day", {b6=stash})
local away = candidates()
assert(away.copies == 27 and away.cached == 25, "Cross-map reload lost stash copies")
assert(D.data().items["3"].uid == serial, "Reload changed the saved copy number")
assert(pool("Primary", {verifiedOnly=true}, mode).copies == 2)
for _, restricted in ipairs({"Daily", "Ironman"}) do
    assert(pool("Primary", {}, restricted).copies == 2)
end
local pick
for _, entry in ipairs(away.rows) do
    if entry.key == serial then pick = entry end
end
assert(pick and pick.cached and accept({pick}, mode, "Primary", "day"))
stash.included = false
assert(candidates().copies == 2 and not accept({pick}, mode, "Primary", "day"))
stash.included = true
stash.scan_failed = true
assert(candidates().copies == 2, "Failed scan left stale copies eligible")
stash.scan_failed = nil
region = "jupiter"
assert(candidates().copies == 2, "Local stash was used before verification")
stash.online = true
D.merge({pack=carried, b6=stored}, "day")
assert(candidates().copies == 27 and candidates().cached == 0 and D.data().items["3"].uid == serial)
print("Cross-map reload, restrictions, acceptance and return scan passed")

-- Expand to forty entries with one local stash copy for the display tests.
for i = 3, 39 do table.insert(carried.items, gun(i)) end
stored.items, stored.summary.weapons = {gun(40)}, 1
D.merge({pack=carried, b6=stored}, "day")
stash.online = false
assert(candidates().copies == 39, "Unavailable local stash entered the draw")
stash.online = true
D.data().items["40"].verified = false
assert(candidates().copies == 39, "Unverified item entered the draw")
D.data().items["40"].verified = true
local eligible = candidates()
assert(eligible.copies == 40, "Verified stash item failed to rejoin the pool")
assert(draw(eligible, mode, "Best condition"), "No winner for a valid pool")

-- Try every possible winner. A display must preserve the randomizer's choice.
for _, winner in ipairs(eligible.rows) do
    for _, style in ipairs({"Wheel", "Reel"}) do
        local spin = plan(eligible.rows, winner, 4, style)
        if style == "Wheel" then
            assert(spin.n == 40 and #spin.entries == 40, "Expected a single 40-sector wheel")
            local seen = {}
            for _, entry in ipairs(spin.entries) do
                assert(not seen[entry.key], "Duplicate wheel sector")
                seen[entry.key] = true
            end
        end
        local _, final, done = frame(spin, 4)
        assert(done and spin.entries[final] == winner, style .. " landed on the wrong weapon")
    end
end
print("Stash eligibility and all 40 winners passed on both displays")
