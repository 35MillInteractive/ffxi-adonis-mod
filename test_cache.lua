
local own
xi.module.registerCommand=function(n,c) if n=='squadown' then own=c end end
Module={new=function() return {addOverride=function()end} end}
local function server()
-- SERVER
end
server()
local function menu()
-- MENU
end
local B=menu()
ashita={events={register=function()end}}
B.init({S={},X={},now=os.clock,enqueue=function() end})
local res={
-- RESOURCES
}
AshitaCore={GetResourceManager=function() return {GetItemById=function(_,id) return res[id] end} end}
local function hook()
-- HOOK
end
hook()
hook()
xi.squad.bagGear=nil
all=true
granted={[10374]=true,[10375]=true,[10378]=true,[10379]=true,[10380]=true}
local mate={slot=1,race=8}
function GetSquad() return {mate} end
local player={getID=function() return 1 end,printToPlayer=function(_,line)
    if line:match('^squadown:') then B.line(line:sub(10)) end
end}
local L=SQUAD_GEARLAB
assert(#L.adonisOriginal(player)==5)
assert(#L.ownedIds(player)==21)
assert(L.checksum(L.adonisOriginal(player))~=L.checksum(L.ownedIds(player)))
for race=1,8 do
    mate.race=race
    own.onTrigger(player)
    assert(B.state.owned.count==21 and B.state.owned.mode=='all')
    for job=1,22 do
        local rows=B.list(1,job,job==1 and 26 or 1,5,true)
        assert(#rows==(ids[race] and 7 or 0))
        for _,row in ipairs(rows) do
            assert(flags[row.id]==2^(race-1) and row.level==1)
        end
    end
end
all=false
own.onTrigger(player)
assert(B.state.owned.count==5 and #B.list(1,1,26,5,false)==0)
print('Real squadown to squadkeep cache passed across 8 races and 22 jobs with overlay records')
