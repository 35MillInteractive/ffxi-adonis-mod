from pathlib import Path
import sys,json,hashlib,zipfile,struct
root=Path(__file__).resolve().parent
home=root/'adonis'
sys.path.insert(0,str(home))
from install import *
(home/'models').mkdir(exist_ok=True)
manifest={}
for a in ITEMS:
    race,color=a['race'],a['color']
    if race=='Galka':
        src=root.parent.parent/'KadeArmorMod/private/ElderGilet-V8/tank-colors'/(color+'.DAT')
        if color=='Bare':src=root.parent.parent/'KadeKitbashArmor/optional/DetailBake/Bare/XIPivot/KadeDetailBare/ROM/204/76.DAT'
    else:
        base=root.parent/('V13' if race=='Hume' else 'V11')
        entry=json.loads((base/race/'manifest.json').read_text())['variants'][color]
        src=base/entry['overlay']
        assert hashlib.sha256(src.read_bytes()).hexdigest()==entry['sha256']
    d=src.read_bytes()
    token=d[193:209]
    new=('tim     ad'+a['tag']+str(a['id'])[-4:]).encode()
    assert len(new)==16 and token.startswith(b'tim ') and d.count(token)>1 and new not in d
    assert d[:4]==('0'+a['tag']+'_').encode()
    model=d.replace(token,new)
    assert model.replace(new,token)==d
    pos=0;kinds=[]
    while pos<len(model):
        h=struct.unpack_from('<I',model,pos+4)[0]
        size=((h>>7)&0x7ffff)*16
        assert size>=16
        kinds.append(h&127)
        pos+=size
    assert pos==len(d) and kinds.count(32)==1 and 42 in kinds and kinds[-1]==0
    (home/'models'/(a['name']+'.DAT')).write_bytes(model)
    manifest[a['name']]=hashlib.sha256(model).hexdigest()
assert len(set(manifest.values()))==21
(home/'models.json').write_text(json.dumps(manifest,indent=2))
(root/'catalog.json').write_text(json.dumps(ITEMS,indent=2))
with zipfile.ZipFile(root/'Adonis-0.2.0.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(home.rglob('*')):
        if p.is_file() and p.suffix in ('.lua','.py','.md','.json','.DAT'):z.write(p,p.relative_to(home))
print('Packed',len(manifest))
