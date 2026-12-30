"""Adonis private build. Only the Forever launcher calls install/remove."""
from pathlib import Path
import hashlib, json, struct, tempfile, configparser
from collections import Counter

IDS=[*range(10374,10381),10381,*range(10386,10392),*range(10853,10860)]
SIZE=0x1400
DEC=bytes(((x<<3)|(x>>5))&255 for x in range(256))
ENC=bytes(((x>>3)|(x<<5))&255 for x in range(256))
STYLES=[
 ("sandy","San d'Orian Tank","LightRed"),
 ("windy","Windurst Tank","ArmyGreen"),
 ("bastok","Bastok Tank","NavyBlue"),
 ("jeuno","Jeuno Tank","Beige"),
 ("worker","Worker's Tank","DarkGrey"),
 ("ranger","Ranger's Tank","Olive"),
 ("summer","Summer Style","Bare")]
RACES=[('Hume','hm',1,0),('Elvaan','em',3,2),('Galka','gl',8,6)]
STATS={1:5,2:5,5:5,**dict.fromkeys(range(8,15),1)}
BODY_MODELS = (218, 474, 513, 514, 515, 516, 517)
EARLY_BODY_BASES = {'hm': 7368, 'em': 13720, 'gl': 26648}

def catalog():
    for index,(race,tag,rid,rom) in enumerate(RACES):
        for k,(key,title,color) in enumerate(STYLES):
            yield dict(id=IDS[7*index+k],race=race,tag=tag,rid=rid,rom=rom,key=key,title=title,
                       color=color,model=BODY_MODELS[k],name=f'adonis_{tag}_{key}')
ITEMS=list(catalog())
def require(ok,msg):
    if not ok:raise ValueError(msg)
def paths(game, legacy=False):
    v=(game/'VTABLE.DAT').read_bytes()
    f=(game/'FTABLE.DAT').read_bytes()
    counts=Counter(struct.unpack_from('<H',f,i*2)[0] for i,b in enumerate(v) if b==1)
    result={}
    for index, a in enumerate(ITEMS):
        model = 482 + index % 7 if legacy else a['model']
        if model < 320:
            i = EARLY_BODY_BASES[a['tag']] + model
        else:
            i = 70927 + a['rom'] * 1536 + 256 + model
        x=struct.unpack_from('<H',f,2*i)[0]
        rel=f'ROM/{x>>7}/{x&127}.DAT'
        require(v[i]==1 and counts[x]==1 and (game/rel).read_bytes()[:4]==('0'+a['tag']+'_').encode(),'Model conflict '+rel)
        result[a['name']]=rel
    require(len(set(result.values()))==21,'Shared model path')
    if legacy:
        return result
    # Galka visual replacements only. Protect both vanilla mappings and other overlays.
    for mid,label,folder,file in [
        (129,'shade',145,40),
        (5, 'chainmail', 56, 116),
        (12, 'royal_squire', 56, 123),
        (13, 'royal_knight', 56, 124),
        (14, 'darksteel', 56, 125),
        (15, 'bronze', 56, 126),
        (16, 'beetle', 56, 127),
        (26, 'coral_scale', 57, 9),
        (27, 'gavial', 57, 10),
        (28, 'scale', 57, 11),
        (34, 'scorpion', 57, 16),
        (35, 'demon', 57, 17),
        (40, 'haubergeon', 57, 22),
        (41, 'byrnie', 57, 23),
        (52, 'iron_scale', 119, 43),
        (53, 'steel_scale', 121, 115),
        (56, 'coral_harness', 121, 118),
        (58, 'hauberk', 121, 120),
        (60, 'dragon_mail', 121, 122),
        (62, 'crimson_scale', 125, 17),
        (63, 'adaman', 125, 18),
        (100, 'hecatomb', 127, 94),
        (110, 'dragon_harness', 130, 36),
        (128, 'hydra_harness', 145, 39),
        (150, 'alumine', 154, 89),
        (164, 'hydra_haubert', 154, 31),
        (219, 'cobra', 199, 70),
        (221, 'iron_ram', 201, 52),
        (239, 'perle', 249, 13),
        (328, 'fulad', 272, 20),
        (336, 'dux', 282, 94),
    ]:
        fid=26648+mid if mid<256 else 80719+mid-320
        x=struct.unpack_from('<H',f,2*fid)[0]
        rel=f'ROM/{folder}/{file}.DAT'
        require(v[fid]==1 and x==folder*128+file and counts[x]==1 and rel not in result.values(),
                'Unexpected Galka mapping '+label)
        require((game/rel).read_bytes()[:4]==b'0gl_', 'Galka armor data mismatch '+label)
        result['adonis_gl_'+label]=rel
    return result
def offset(i):return (i-10240)*SIZE
def record(data,i):
    r=data[offset(i):offset(i)+SIZE].translate(DEC)
    require(len(r)==SIZE and int.from_bytes(r[:4],'little')==i,'Invalid record '+str(i))
    return r
def text(r,j=0):
    off,kind=struct.unpack_from('<II',r,52+8*j)
    require(kind==0 and 20<=off<512,'Invalid string')
    return r[76+off:640].split(b'\0')[0].decode('cp932')
def table(data,jp):
    base=record(data,11265)
    require(text(base)==('カスタムジレ' if jp else 'Custom Gilet'),'Wrong armor table')
    out=bytearray(data)
    for a in ITEMS:
        i=a['id']
        old=record(data,i)
        require(text(old)=='.',f'Armor slot {i} is occupied')
        rec=bytearray(base)
        struct.pack_into('<II',rec,0,i,0xf840)
        struct.pack_into('<HHH',rec,16,1,32,1<<a['rid'])
        struct.pack_into('<I',rec,24,0x7ffffe)
        desc='DEF:5 HP+5 MP+5\nSTR+1 DEX+1 VIT+1 AGI+1\nINT+1 MND+1 CHR+1'
        title=a['title']
        log=a['race']+' '+title
        fields=[title,desc.replace('DEF:','防')] if jp else [title,0,log,log+'s',desc]
        heads=bytearray(struct.pack('<I',len(fields)));body=bytearray()
        for s in fields:
            heads+=struct.pack('<II',4+8*len(fields)+len(body),int(s==0))
            body+=bytes(4) if s==0 else struct.pack('<I',1)+bytes(24)+s.encode('cp932')+b'\0'
            body+=bytes(-len(body)%4)
        require(len(heads+body)<=592,'Item text too long')
        rec[48:640]=(heads+body).ljust(592,b'\0')
        out[offset(i):offset(i)+SIZE]=rec.translate(ENC)
        require(text(record(out,i))==title,'Name mismatch')
    return out
EN='ROM/118/109.DAT'
JP='ROM/0/7.DAT'
def pivot(ash):
    ini=ash/'config/pivot/pivot.ini'
    original=ini.read_bytes() if ini.exists() else b''
    cfg=configparser.ConfigParser(interpolation=None)
    cfg.read_string(original.decode('utf-8-sig'))
    root=ash/'polplugins/DATs'
    require(Path(cfg.get('settings','root_path',fallback=str(root))).resolve()==root.resolve(),'Unexpected Pivot root')
    layers=[]
    for n in range(len(cfg['overlays']) if 'overlays' in cfg else 0):
        name=cfg['overlays'][str(n)].strip()
        if name.lower()=='adonis':continue
        p=(root/name).resolve()
        require(name and p.is_relative_to(root.resolve()) and p!=root.resolve() and p not in layers,'Invalid overlay path')
        layers.append(p)
    return original,root,layers

def inspect_altonis(ctx,root,layers):
    import launcher_mods as lm
    info=lm.find_mods(ctx.kit_dir).get('altonis')
    entry=lm.load_registry(ctx.kit_dir)['mods'].get('altonis',{})
    state=lm.status(ctx.kit_dir,ctx.server_dir,'altonis',info,version=ctx.forever_version) if info else 'absent'
    version=entry.get('installed_version') or (info or {}).get('manifest',{}).get('version','')
    ctx.log(f'Adonis detected Altonis {version} ({state})')
    require(state in ('off','absent','ok','waiting') and not (state=='absent' and entry.get('enabled')),
            'Finish installing or reapplying Altonis first. Then reapply Adonis.')
    active=[p for p in layers if p.is_relative_to((root/'altonis').resolve())]
    if state=='ok':
        require(len(active)==1 and (active[0]/EN).is_file(),'Altonis is enabled but its world armor table is missing. Reapply Altonis first.')
        require(next(p for p in layers if (p/EN).is_file())==active[0],'A different HD pack masks Altonis armor. Put Altonis above that pack and retry.')
    elif state!='waiting':   # set aside by a Forever update: read whatever armor table the game sees until it returns
        require(not active,'Altonis is inactive but its HD pack is still enabled. Resolve that mismatch first.')
    return dict(status=state,version=version)

def sync(ctx,ash,expected,enable):
    # Back up for this run only. On removal edit the current list instead
    # of reverting any other mod or user changes made since installation.
    import launcher_hd
    path=ash/'config/pivot/pivot.ini'
    require(path.absolute()==path.resolve(),'Linked Pivot settings')
    require((path.read_bytes() if path.exists() else b'')==expected,'Pack order changed. Please retry.')
    names=launcher_hd.read_overlays(str(ash))
    wanted=(['Adonis'] if enable else [])+[n for n in names if n.casefold()!='adonis']
    if wanted!=names:
        ctx.backup_file(str(path))
        launcher_hd.write_overlays(str(ash),wanted)
        require(launcher_hd.read_overlays(str(ash))==wanted,'Unable to verify HD order')
    ctx.journal.pop(str(path.absolute()),None)

def plan(game,ash,ctx):
    original,root,layers=pivot(ash)
    report=inspect_altonis(ctx,root,layers)
    mapping=paths(game)
    for rel in mapping.values():
        require(not any((l/rel).exists() for l in layers),'Another overlay uses '+rel)
    tables={}
    for rel in (EN,JP):
        src=next(l/rel for l in layers+[game] if (l/rel).is_file())
        data=src.read_bytes()
        report[rel]=[str(src),hashlib.sha256(data).hexdigest()]
        tables[rel]=table(data,rel==JP)
        ctx.log('Adonis armor source '+str(src))
    return root/'Adonis',mapping,tables,original,report

def rows():
    return {
    'item_basic':('itemid,subid,name,sortname,name_jp,type,stackSize,flags,aH,BaseSell',
     [(a['id'],0,a['name'],a['name'],a['title'],6,1,0xf840,0,0) for a in ITEMS]),
    'item_equipment':('itemId,name,level,ilevel,jobs,MId,shieldSize,scriptType,slot,rslot,rslotlook,su_level',
     [(a['id'],a['name'],1,0,4194303,a['model'],0,0,32,0,0,0) for a in ITEMS]),
    'item_mods':('itemId,modId,value',[(a['id'],m,v) for a in ITEMS for m,v in STATS.items()] +
        # Forever's EQUIPMENT_ONLY_RACE uses bit zero for Hume male, unlike the client record.
        [(a['id'],276,1 << (a['rid']-1)) for a in ITEMS])}
def val(x):return "'"+x.replace("'","''")+"'" if isinstance(x,str) else str(x)
def db(ctx,remove=False):
    where='itemId IN ('+','.join(map(str,IDS))+')'
    sql=[]
    if not remove:
        models = ','.join(map(str, BODY_MODELS))
        conflicts = ctx.query(
            'SELECT itemId, name, MId FROM item_equipment WHERE (slot & 32)<>0 '
            f'AND MId IN ({models}) AND NOT ({where}) ORDER BY MId LIMIT 7')
        if conflicts:
            details = ', '.join(f'{model} ({name}, item {item})' for item, name, model in conflicts)
            raise ValueError('Occupied Adonis body models: ' + details)
    for name,(cols,wanted) in rows().items():
        columns=','.join(chr(96)+c+chr(96) for c in cols.split(','))
        got={tuple(map(str,row)) for row in ctx.query(f'SELECT {columns} FROM {name} WHERE {where}')}
        if name == 'item_equipment':
            # Altonis also lets Time Mage wear all-job gear. Same item, one more job.
            for row in wanted:
                shared = tuple(map(str, (*row[:4], row[4] | 1 << 23, *row[5:])))
                if shared in got:
                    got.remove(shared)
                    got.add(tuple(map(str, row)))
            for index, row in enumerate(wanted):
                old_model = 482 + index % 7
                old = tuple(map(str, (*row[:5], old_model, *row[6:])))
                if old in got:
                    got.remove(old)
                    got.add(tuple(map(str, row)))
                    if not remove:
                        sql.append(f"UPDATE item_equipment SET MId={row[5]} WHERE itemId={row[0]} "
                                   f"AND name={val(row[1])} AND MId={old_model};")
        require(got<={tuple(map(str,row)) for row in wanted},'Unrelated records in '+name)
        if remove:
            if got:sql.insert(0,f'DELETE FROM {name} WHERE {where};')
        else:
            add=['('+','.join(map(val,row))+')' for row in wanted if tuple(map(str,row)) not in got]
            if add:sql.append(f'INSERT INTO {name} ({columns}) VALUES '+','.join(add)+';')
    if remove:
        for t in ('char_inventory','delivery_box'):
            require(not ctx.query('SELECT itemId FROM '+t+' WHERE '+where+' LIMIT 1'),'Discard all Adonis items before removal')
    return '\n'.join(sql)
def install(ctx):
    home=Path(ctx.mod_dir)
    ash=Path(ctx.ashita_dir)
    require(ctx.old_version!='0.1.0' and not any(k.replace(chr(92),'/').lower().endswith('/adonis/rom/286/73.dat') for k in ctx.state if k in ctx.journal),'Remove Adonis 0.1.0 first. Its item IDs changed.')
    dest,models,tables,original,report=plan(Path(ctx.game_dir),ash,ctx)
    sql=db(ctx)
    manifest=json.loads((home/'models.json').read_text())
    pending={}
    def place(src,target):
        require(target.resolve()==target.absolute(),'Linked target '+str(target))
        if target.exists():
            require(ctx.state.get(str(target))==hashlib.sha256(target.read_bytes()).hexdigest(),'File conflict '+str(target))
        ctx.install_file(str(src),str(target))
        pending[str(target)]=hashlib.sha256(target.read_bytes()).hexdigest()
    # Retire only the previously installed Adonis files under our own overlay.
    if ctx.state.get('compatibility') and not ctx.state.get('remapped'):
        for rel in paths(Path(ctx.game_dir), legacy=True).values():
            old = dest / rel
            if str(old) in ctx.journal and old.exists():
                require(old.resolve() == old.absolute() and
                        ctx.state.get(str(old)) == hashlib.sha256(old.read_bytes()).hexdigest(),
                        'Edited legacy overlay file: ' + str(old))
                ctx.backup_file(str(old))
                old.unlink()
    for key,rel in models.items():
        src=home/'models'/(key+'.DAT')
        require(hashlib.sha256(src.read_bytes()).hexdigest()==manifest[key],'Model damaged '+key)
        place(src,dest/rel)
    with tempfile.TemporaryDirectory() as tmp:
        for rel,data in tables.items():
            p=Path(tmp)/Path(rel).name
            p.write_bytes(data)
            place(p,dest/rel)
    place(home/'wardrobe.lua',Path(ctx.server_dir)/'modules/adonis/lua/wardrobe.lua')
    if sql:ctx.sql(sql)
    for rel in (EN,JP):
        source,stamp=report[rel]
        require(hashlib.sha256(Path(source).read_bytes()).hexdigest()==stamp,'Armor changed during install. Please retry.')
    sync(ctx,ash,original,True)
    ctx.state.update(pending,compatibility=report,remapped=True)
    # PLAY updates waiting mods alphabetically, then processes reapply requests.
    # Let Adonis itself rebuild its tables after Altonis, preserving runner ownership.
    if report['status']=='waiting' and ctx.action in ('update','install'):
        marker=home/'reapply.request'
        require(marker.resolve()==marker.absolute(),'Linked Adonis reapply request')
        marker.touch(exist_ok=True)
        ctx.log('Adonis will recheck armor after the other automatic updates.')
    ctx.log('Adonis verified and enabled. Reapply Adonis last after any Altonis or armor pack change.')
update=reapply=install
def remove(ctx):
    ash=Path(ctx.ashita_dir)
    original,_,_=pivot(ash)
    sql=db(ctx,True)
    sync(ctx,ash,original,False)
    if sql:ctx.sql(sql)
