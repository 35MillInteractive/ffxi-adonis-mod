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

