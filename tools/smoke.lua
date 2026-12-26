-- Run from the extracted installer with gamedata/scripts/*.script as arguments.
local scripts = {...}
assert(#scripts > 0, "No packaged scripts found")
for _, path in ipairs(scripts) do
    assert(loadfile(path))
end
print("Parsed " .. #scripts .. " packaged scripts")

-- Supply just the game state the real randomizer needs for a primary draw.
local options = {minimum = 0, stashes = true, include_boxes = true}
local stash = {included = true, online = true, map = "test"}
local state = {items = {}, boxes = {stash = stash}}
gar_mcm = {get = function(key) return options[key] end}
gar_database = {
    data = function() return state end,
    copies = function() return {} end
}
gar_catalogue = {
    get = function(section) return {v = section, name = section} end,
    fits = function(_, slot) return slot == "Primary" end
}
gar_filters = {
    metadata = function() end,
    copy = function() end,
    status = function() return true end
}
level = {name = function() return "test" end}
dofile("gamedata/scripts/gar_randomizer.script")
dofile("gamedata/scripts/gar_wheel.script")

math.randomseed(42)
local mode = "Equal variant"
local function candidates()
    return pool("Primary", {}, mode)
end
assert(draw(candidates(), mode, "Best condition") == nil, "Empty pool returned a weapon")
for i = 1, 40 do
    state.items[i] = {uid = i, sec = "weapon_" .. i, cond = 80, verified = true,
                      loc = i == 40 and "stash" or "pack"}
end
stash.online = false
assert(candidates().copies == 39, "Offline stash entered the draw")
stash.online = true
state.items[40].verified = false
assert(candidates().copies == 39, "Unverified item entered the draw")
state.items[40].verified = true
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
