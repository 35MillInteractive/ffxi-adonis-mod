from pathlib import Path
import os,sys,tempfile,zipfile,json,shutil,sqlite3,ctypes as C
kit=Path(os.environ.get('ADONIS_FOREVER_KIT',r'C:\XIForeverOffline\XI Forever Offline'))
root=Path(__file__).resolve().parent
sys.path.insert(0,str(kit))
import launcher_mods,mod_runner
g=kit/'Game/SquareEnix/FINAL FANTASY XI'
with tempfile.TemporaryDirectory(dir=root) as tmp:
    t=Path(tmp)
    home=t/'mods/adonis'
    import launcher_hd, launcher_client
    assert launcher_mods.add_mod(str(t),str(root/'Adonis-0.3.7.zip'))=='adonis'
    assert not launcher_mods.check_manifest(json.loads((home/'mod.json').read_text()))
    a=mod_runner.load_script(str(home/'install.py'))
    ash=t/'Ashita'
    target=ash/'polplugins/DATs'
    ini=ash/'config/pivot/pivot.ini'
    ini.parent.mkdir(parents=True)
    ini.write_text('[settings]\n[overlays]\n0=lower\n')
    en,jp=a.EN,a.JP
    lower=target/'altonis/world'/en
    lower.parent.mkdir(parents=True)
    sample=bytearray((g/en).read_bytes())
    sample[a.offset(11265)+700]^=1
    lower.write_bytes(sample)
    db=sqlite3.connect(':memory:')
    for name,(cols,wanted) in a.rows().items():
        db.execute(f'CREATE TABLE {name} ({cols})')
    for name in ('char_inventory','delivery_box'):db.execute(f'CREATE TABLE {name} (itemId int)')
    def ctx(action):
        c=mod_runner.ModContext(dict(kit_dir=str(t),forever_version='v0.4.28',mod_id='adonis',action=action,mod_dir=str(home),backups=str(t/'journal'),server_dir=str(t/'server'),game_dir=str(g),ashita_dir=str(ash),database=True))
        c.roots=[str(t)]
        c.query=lambda sql:db.execute(sql).fetchall()
        c.sql=db.executescript
        return c
    def blocked(fn):
        try:fn()
        except ValueError:return
        raise AssertionError('Guard failed')
    def registry(state):
        if state!='absent':
            manifest=t/'mods/altonis/mod.json'
            manifest.parent.mkdir(exist_ok=True)
            manifest.write_text(json.dumps(dict(id='altonis',name='Altonis',version='6.3.5',supports=['v0.4.27' if state=='waiting' else 'v0.4.28'],install='install.py')))
            launcher_mods.save_registry(str(t),{'mods':{'altonis':dict(enabled=state!='off',applied_for='v0.4.28' if state!='pending' else 'v0.4.27',installed_version='6.3.5')}})
    def order(names):
        launcher_hd.write_overlays(str(ash),names)
    def check(names):
        assert launcher_hd.read_overlays(str(ash))==names
    for state in ('absent','off'):
        registry(state)
        c=ctx('install')
        a.install(c);c.finish()
        check(['Adonis','lower'])
        assert (target/'Adonis'/en).read_bytes()==a.table((g/en).read_bytes(),False)
        c=ctx('remove');a.remove(c);c.put_back_all()
        check(['lower'])
    # set aside by a Forever update: its armor table stays listed, Adonis builds on it instead of refusing
    order(['altonis/world','lower'])
    registry('waiting')
    c=ctx('install')
    a.install(c);c.finish()
    check(['Adonis','altonis/world','lower'])
    assert (target/'Adonis'/en).read_bytes()==a.table(bytes(sample),False)
    c=ctx('remove');a.remove(c);c.put_back_all()
    check(['altonis/world','lower'])
    order(['lower'])
    registry('pending')
    blocked(lambda:a.install(ctx('install')))
    registry('ok')
    blocked(lambda:a.install(ctx('install')))
    order(['altonis/world','lower'])
    registry('off')
    blocked(lambda:a.install(ctx('install')))
    registry('ok')
    bad=target/'higher'/en
    bad.parent.mkdir(parents=True)
    bad.write_bytes(sample)
    order(['higher','altonis/world','lower'])
    blocked(lambda:a.install(ctx('install')))
    order(['altonis/world','lower'])
    c=ctx('install')
    shade_path = 'ROM/145/40.DAT'
    order(['altonis/world', 'lower', 'conflict'])
    conflict = target / 'conflict' / shade_path
    conflict.parent.mkdir(parents=True)
    conflict.write_bytes(b'other pack')
    blocked(lambda: a.install(c))
    order(['altonis/world', 'lower'])
    db.execute('insert into item_equipment (itemId,slot,MId) values (5,32,218)')
    blocked(lambda:a.install(c))
    db.execute('delete from item_equipment')
    db.execute('insert into item_basic (itemid,name) values (10374,"foreign")')
    blocked(lambda:a.install(c))
    db.execute('delete from item_basic')
    # Forever's live world populates these slots beyond the base SQL dump.
    db.executemany("INSERT INTO item_equipment (itemId,name,slot,MId) VALUES (?, 'occupied',32,?)",
                   [(item,482+i) for i,item in enumerate([23863,23813,23818,23823,23828,23833,23866])])
    a.install(c);c.finish()
    assert db.execute("SELECT count(*) FROM item_equipment WHERE name='occupied' AND MId BETWEEN 482 AND 488").fetchone()==(7,)
    db.execute("DELETE FROM item_equipment WHERE name='occupied'")
    assert len(c.touched)==56 and str(ini) in c.touched
    check(['Adonis','altonis/world','lower'])
    assert lower.read_bytes()==sample
    for file,key in [(116,'chainmail'),(123,'royal_squire'),(124,'royal_knight'),(127,'beetle')]:
        installed=target/'Adonis'/f'ROM/56/{file}.DAT'
        assert installed.read_bytes()==(home/f'models/adonis_gl_{key}.DAT').read_bytes()
    mapping=a.paths(g)
    assert len(mapping)==52 and len(set(mapping.values()))==52
    for name,rel in mapping.items():
        assert (target/'Adonis'/rel).read_bytes()==(home/'models'/(name+'.DAT')).read_bytes()
    installed_shade = target / 'Adonis' / shade_path
    assert installed_shade.read_bytes() == (home / 'models/adonis_gl_shade.DAT').read_bytes()
    assert len(a.ITEMS) == 21
    protected=launcher_client.forever_files(str(kit),str(g))
    assert launcher_hd.hide_files(str(ash),protected,str(t))==0
    order(['altonis/world','Adonis','lower','extra'])
    sample[a.offset(11265)+701]^=1
    lower.write_bytes(sample)
    old=(target/'Adonis'/en).read_bytes()
    failing=ctx('reapply')
    finish=a.sync
    def fail_after_sync(*args):
        finish(*args)
        raise ValueError('simulated failure')
    a.sync=fail_after_sync
    try:
        a.reapply(failing)
        raise AssertionError('rollback was not exercised')
    except ValueError as e:
        assert str(e)=='simulated failure'
        failing.undo_run()
    finally:a.sync=finish
    assert (target/'Adonis'/en).read_bytes()==old
    check(['altonis/world','Adonis','lower','extra'])
    print('Rollback restored original table and pack order')
    # Simulate the previous release's unmasked equipment.
    assert db.execute('delete from item_mods where modId=276').rowcount==21
    c=ctx('reapply')
    a.reapply(c);c.finish()
    check(['Adonis','altonis/world','lower','extra'])
    assert lower.read_bytes()==sample
    for name,(cols,wanted) in a.rows().items():
        assert set(db.execute(f'select * from {name}'))==set(wanted)
    for rel,base in [(en,lower),(jp,g/jp)]:
        data=(target/'Adonis'/rel).read_bytes()
        assert data==a.table(base.read_bytes(),rel==jp)
        before=base.read_bytes()
        assert {10240+i//a.SIZE for i in range(0,len(data),a.SIZE) if data[i:i+a.SIZE]!=before[i:i+a.SIZE]}==set(a.IDS)
        blocked(lambda:a.table(data,rel==jp))
        for item in a.ITEMS:
            rec=a.record(data,item['id'])
            assert a.struct.unpack_from('<HHH',rec,16)==(1,32,1<<item['rid'])
            assert a.text(rec)==item['title'] and 'HP+5' in a.text(rec,1 if rel==jp else 4)
    order(['Adonis','extra','altonis/world','lower'])
    c=ctx('remove')
    db.execute('insert into char_inventory values(10375)')
    blocked(lambda:a.remove(c))
    db.execute('delete from char_inventory')
    a.remove(c);c.put_back_all()
    check(['extra','altonis/world','lower'])
    assert not list((target/'Adonis').rglob('*.DAT'))
    for name in a.rows():assert not db.execute('select * from '+name).fetchall()
    print('Install, reapply, removal, collisions, both languages and lower records passed')
    lib=C.CDLL(str(kit/'server/libluajit_64.dll'))
    lib.luaL_newstate.restype=C.c_void_p
    L=C.c_void_p(lib.luaL_newstate())
    lib.luaL_openlibs(L)
    code="""package.preload['modules/module_utils']=function()end
xi={module={registerCommand=function(n,c)assert(n=='adonis') cmd=c end},msg={channel={SYSTEM_3=1}}}
"""+(home/'wardrobe.lua').read_text()+"""
local p={getRace=function(s)return s.r end,hasItem=function(s,i)return s.id==i end,getFreeSlotsCount=function(s)return s.space end,printToPlayer=function()end,addItem=function(s,i,q)assert(q==1) s.id=i s.n=s.n+1 return true end}
for race=1,8 do
 p.r=race p.n=0 p.space=1 p.id=nil
 local base=ids[race]
 cmd.onTrigger(p,'bad')
 cmd.onTrigger(p)
 assert(p.n==0)
 for key,offset in pairs(looks) do
   p.space=0
   local old=p.n
   cmd.onTrigger(p,key)
   assert(p.n==old)
   p.space=1
   cmd.onTrigger(p,key)
   cmd.onTrigger(p,key)
   if base then assert(p.id==base[offset+1] and p.n==old+1) else assert(p.n==0) end
 end
 assert(p.n==(base and 7 or 0))
end
"""
    source=(kit/'server/modules/custom/lua/squad.lua').read_text(encoding='utf-8-sig')
    branch=source.split("    if action == 'gearlist' then",1)[1].split("    elseif action == 'equip' then",1)[0]
    race=source[source.index('function squadRaceOnly(info)'):source.index('function squadRaceWhy(info)')]
    masks=','.join(f'[{i}]={v}' for i,m,v in a.rows()['item_mods'][1] if m==276)
    code += (root/'test_squad.lua').read_text().replace('-- RACE_CODE',race).replace(
        '-- LIST_CODE',branch).replace('-- WARDROBE_CODE',(home/'wardrobe.lua').read_text()).replace('-- MASKS',masks)
    lab=(kit/'server/modules/custom/lua/squad_owned.lua').read_text(encoding='utf-8-sig')
    menu=(kit/'Ashita/addons/servermenu/squadkeep.lua').read_text(encoding='utf-8-sig')
    resources=[]
    overlay=a.table((g/en).read_bytes(),False)
    for item in a.ITEMS:
        rec=a.record(overlay,item['id'])
        level,slots,_,jobs=a.struct.unpack_from('<HHHxxI',rec,16)
        resources.append(f"[{item['id']}]={{Level={level},Slots={slots},Jobs={jobs},Name={{\"{item['title']}\"}}}}")
    code += (root/'test_cache.lua').read_text().replace('-- SERVER',lab).replace(
        '-- MENU',menu).replace('-- HOOK',(home/'wardrobe.lua').read_text()).replace('-- RESOURCES',','.join(resources))
    err=lib.luaL_loadstring(L,code.encode()) or lib.lua_pcall(L,0,0,0)
    lib.lua_tolstring.restype=C.c_char_p
    if err:raise ValueError(lib.lua_tolstring(L,-1,None))
    lib.lua_close(L)
    print('LuaJIT command checks passed on mock characters for all eight races')
