require('modules/module_utils')
local ids = {
    [1]={10374,10375,10376,10377,10378,10379,10380},
    [3]={10381,10386,10387,10388,10389,10390,10391},
    [8]={10853,10854,10855,10856,10857,10858,10859},
}
local looks = { sandy=0, windy=1, bastok=2, jeuno=3, worker=4, ranger=5, summer=6 }
xi.module.registerCommand('adonis', {
    cmdprops = { permission = 0, parameters = 's' },
    onTrigger = function(player, word)
        local function say(msg) player:printToPlayer('[Adonis] '..msg, xi.msg.channel.SYSTEM_3) end
        local items = ids[player:getRace()]
        if not items then return say('For Hume men, Elvaan men and Galka only.') end
        local style = looks[string.lower(word or '')]
        if not style then
            say('Choose one with !adonis followed by a style name.')
            say('sandy (red), windy (green), bastok (navy), jeuno (beige)')
            return say('worker (grey), ranger (olive), summer (bare)')
        end
        local id = items[style+1]
        if player:hasItem(id) then return say('You already own this style.') end
        if player:getFreeSlotsCount() < 1 then return say('Free one inventory slot first.') end
        if player:addItem(id, 1) then
            say('Added to your inventory. Equip it in the body slot.')
        else
            say('Could not add this style. Check inventory and installation.')
        end
    end,
})


-- Forever 0.4.28 fills the capped Body list before checking the mate's race.
-- Supply these ahead of the era pool. The picker and save use mod 276.
local titles = {"San d'Orian Tank","Windurst Tank","Bastok Tank","Jeuno Tank","Worker's Tank","Ranger's Tank","Summer Style"}
local masks = {}
for race, group in pairs(ids) do
    for _, id in ipairs(group) do masks[id] = 2 ^ (race - 1) end
end

local function available(id)
    if type(GetSquadItemInfo) ~= 'function' then return false end
    local info = GetSquadItemInfo(id)
    return info and info.valid and tonumber(info.slot) == 32 and info.mods and tonumber(info.mods[276]) == masks[id]
end

if type(squadOwnedFits) == 'function' and type(squadAllGearAllows) == 'function'
    and type(squadAllGear) == 'function' then
    local owned, allows = squadOwnedFits, squadAllGearAllows
    local prev = xi.adonisGear
    if prev and owned == prev.list then owned = prev.owned end
    if prev and allows == prev.check then allows = prev.allows end

    local function list(player, eq, job, level)
        local base = owned(player, eq, job, level)
        if eq ~= 5 or level < 1 or not squadAllGear() then return base end
        local out, seen = {}, {}
        for _, race in ipairs({1,3,8}) do
            for index, id in ipairs(ids[race]) do
                if available(id) then
                    out[#out+1] = {id=id, level=1, name=titles[index]}
                    seen[id] = true
                end
            end
        end
        for _, entry in ipairs(base) do
            if not seen[entry.id] then out[#out+1] = entry end
        end
        return out
    end

    local function check(player, id)
        if masks[id] and squadAllGear() then return available(id) end
        return allows(player, id)
    end
    xi.adonisGear = {list=list, check=check, owned=owned, allows=allows}
    squadOwnedFits, squadAllGearAllows = list, check
end

-- The fast menu requests !squadown, bypassing gearlist entirely. Include
-- virtual choices in its sorted snapshot so the stamp changes and triggers
-- a new race map even on clients with a saved pre-update cache.
local lab = SQUAD_GEARLAB
if lab and type(lab.ownedIds) == 'function' then
    local original = lab.ownedIds
    if original == lab.adonisSnapshot then original = lab.adonisOriginal end
    local function snapshot(player)
        local base = original(player)
        if lab.mode(player) ~= 'all' then return base end
        local out, seen = {}, {}
        for _, id in ipairs(base) do
            out[#out+1] = id
            seen[id] = true
        end
        for id in pairs(masks) do
            if not seen[id] and available(id) then out[#out+1] = id end
        end
        table.sort(out)
        return out
    end
    lab.adonisOriginal, lab.adonisSnapshot = original, snapshot
    lab.ownedIds = snapshot
end
