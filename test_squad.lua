local flags = {
-- MASKS
}
local all, granted, lines = true, {}, {}
xi.squad = {}
SQUAD_CAMPX = {GEAR_LIST_MAX=150}
function GetSquadItemInfo(id)
    return {valid=true, mods={[276]=flags[id]}, level=1, jobs=1, slot=32, name='item'..id}
end
function squadAllGear() return all end
function squadAllGearAllows(_,id) return all and id == 77 end
function squadOwnedFits() return {{id=77,level=1,name='owned'}} end
function GetSquadUnlocks() return granted end
function GetSquadGearChoices() error('unexpected fallback') end
function squadPoolSlotFits()
    local pool={}
    for i=1,180 do pool[i]={id=200+i,level=1,name='other'} end
    return pool
end
function levelsFor() return 1 end
function hasBit(value,n) return math.floor(value/2^n)%2==1 end
function say(_,msg) lines[#lines+1]=msg end
-- RACE_CODE
local delayed=GetSquadItemInfo
GetSquadItemInfo=nil
do
-- WARDROBE_CODE
end
GetSquadItemInfo=delayed
local function picker(mate,arg2)
    local player,charId=p,1
    lines={}
    -- LIST_CODE
end
p.r=8
for r=1,8 do
    local mate={slot=1,race=r,mjob=1}
    picker(mate,5)
    local seen,n={},0
    for _,line in ipairs(lines) do
        local id=tonumber(line:match('^squadpanel:gl|1|5|(%d+)|'))
        if id then
            assert(not seen[id])
            seen[id]=true
            if flags[id] then
                assert(flags[id]==2^(r-1) and squadAllGearAllows(p,id))
                assert(line:find('Tank') or line:find('Summer Style'))
                n=n+1
            end
        end
    end
    assert(seen[77] and squadAllGearAllows(p,77))
    assert(n==(ids[r] and 7 or 0))
    for id,mask in pairs(flags) do
        assert(squadRaceFitsId(id,r)==(mask==2^(r-1)))
        assert((seen[id] or false)==(mask==2^(r-1)))
    end
    assert(#squadOwnedFits(p,4,1,1)==1)
end
granted={[10859]=true,[10374]=true}
local galka={slot=1,race=8,mjob=1}
picker(galka,5)
local _,count=table.concat(lines):gsub('|10859|','')
assert(count==1)
all=false
picker(galka,5)
assert(#lines==2 and lines[1]:find('|10859|') and not squadAllGearAllows(p,10853))
xi.squad.bagGear={on=function() return true end,listFor=function() return {} end}
picker(galka,5)
assert(#lines==1)
print('Squad Gear picker passed for all eight races, capped pool, grants and bags')
