"""Check the project and create a fresh, reproducible MO2 archive. Python 3.10+."""
from pathlib import Path
import struct, re, sys, hashlib, zipfile, xml.etree.ElementTree as ET
from installer_files import DOCUMENTS as public, RUNTIME as runtime
root=Path(__file__).resolve().parents[1]
g=root/'gamedata'
version='0.1.0-beta.1'
if not __debug__:
    raise SystemExit("Package validation requires Python without -O")
# MO2's local filename fallback stops at the first hyphen. Keep the name stable across updates.
archive_name=f'Arsenal Roulette-{version}.zip'
out=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/archive_name
assert out.is_absolute() and out.suffix.lower()=='.zip' and not out.resolve().is_relative_to(root) and not out.exists(), "Use a fresh absolute ZIP path outside the source tree"
scripts=sorted((g/'scripts').glob('*.script'))
assert len(scripts)==18 and all(p.stem.startswith('gar_') or p.stem=='modxml_map_spots_gar' for p in scripts)
src={p.stem:p.read_text(encoding="ascii") for p in scripts}
text='\n'.join(src.values())
assert f'report("{version} ' in src['gar_debug']
for name in set(re.findall(r'\b(gar_[a-z_]+)\.',text)):
    # XML and LTX filenames can also appear inside string literals.
    assert name in src or name=='gar_manager', name
for method in ('alife_create','alife_release','alife_release_id','move_to_ruck','move_to_slot',
               'map_remove_all_object_spots','map_add_object_spot_ser','give_money','transfer_item','set_condition','se_save_var','execute_console_command','exec_console_cmd','io.open'):
    assert not re.search(r'\b'+re.escape(method)+r'\s*\(',text),method
xml=ET.parse(g/'configs/ui/gar_manager.xml').getroot()
assert xml.tag=='w'
for name in re.findall(r':Init(?:TextWnd|3tButton|EditBox|Static)\("(\w+)"',text):
    assert xml.find(name) is not None, name
for name in ('button','label','input','ownership_badge'):
    assert xml.find(name+'/text') is not None
for name in re.findall(r'\bcontrol\("[^"\n]+".*?,"(\w+)"\)',src['gar_ui']):
    assert xml.find(name+'/text') is not None, name
for name in ('slot_list','mode_list','copy_list'):
    assert xml.find(name+'/list_font') is not None and xml.find(name+'/text_color/e') is not None
    assert xml.find(name+'/text_color/d') is not None
for name in ('register','rename','toggle','remove','cancel','arsenal'):
    caption=xml.find(name+'/text')
    assert caption.get('align')=='c' and caption.get('vert_align')=='c'
assert xml.find('register').get('width')=='184'
assert ':OnStartGame(' not in text and 'Accept and start' not in text
assert 'remember_target' not in text and 'Register target' not in text
assert 'gar_stash_' in src['modxml_map_spots_gar'] and r'ui\gar\marker' in src['modxml_map_spots_gar']
assert (g/'textures/ui/gar/marker.dds').is_file()
for name in ('active','empty','excluded'):
    assert '"gar_stash_'+name+'"' in src['gar_map'] and name+'={' in src['modxml_map_spots_gar']
for name in ('README.md','CHANGELOG.md','LICENSE.txt'):
    assert version in (root/name).read_text(encoding="utf-8")[:180]
assert xml.find('ownership_badge/text') is not None, "Missing standalone ownership label"
assert ':ctxt' not in src['gar_ownership'] and 'cell:GetXML()' not in src['gar_ownership']
for name in re.findall(r':InitTextWnd\("(\w+)"',src['gar_ownership']):
    assert xml.find(name+'/text') is not None, name
for name in ('journey','shell','button','input','label','center','title','target','image','tick','reel','pointer','winner','dial','disc','socket','candidate','mount'):
    assert xml.find(name) is not None, name
for tag in xml.iter('texture'):
    if tag.text.startswith('ui\\gar\\'):
        assert (g/'textures'/Path(tag.text.replace('\\','/')+'.dds')).is_file()
loc=ET.parse(g/'configs/text/eng/st_gar.xml').getroot()
assert loc.findtext("string[@id='ui_mcm_menu_gar']/text")=="Arsenal Roulette"
keys=[i.attrib['id'] for i in loc]
assert len(keys)==len(set(keys)) and all(i.findtext('text') for i in loc)
group=None
opts,buttons=0,set()
for line in src['gar_mcm'].splitlines():
    heading=re.search(r'id="(gar_\w+)",sh=true',line)
    if heading:
        group=heading[1]
        assert 'ui_mcm_menu_'+group in keys
    option=re.search(r'id="(\w+)",type="(\w+)"',line)
    if option:
        if option[2]=='desc':
            assert re.search(r'text="(\w+)"',line)[1] in keys,line
            continue
        assert 'ui_mcm_gar_'+group+'_'+option[1] in keys,line
        if option[2]=='button':
            assert group=='gar_advanced' and 'functor_ui=' in line and 'def=' not in line
            buttons.add(option[1])
        else:
            opts+=1
assert opts==54 and buttons=={'rebuild','reset_statistics','reset_settings'}
for key in re.findall(r'\btr\("(\w+)"\)',text):
    assert 'gar_'+key in keys,key
for key in re.findall(r'\{"[^"]+","(gar_\w+)"\}',src['gar_mcm']):
    assert 'ui_mcm_lst_'+key in keys,key
rules=(g/'configs/arsenal_roulette/rules.ltx').read_text(encoding="ascii")
for name in ('family','variant','category','include','exclude','repair','factions','exclude_factions'):
    assert '['+name+']' in rules
dds=sorted((g/'textures/ui/gar').glob('*.dds'))
assert len(dds)==9
for f in dds:
    b=f.read_bytes()
    assert b[:4]==b'DDS ' and struct.unpack_from('<I',b,4)[0]==124
    h,w=struct.unpack_from('<II',b,12)
    assert h>0 and w>0 and len(b)==128+w*h*4
# Both the builder and ModDB preparation use the same installer manifest.
actual={p.relative_to(g).as_posix() for p in g.rglob('*') if p.is_file()}
assert actual==runtime,('Review unexpected or missing runtime files',actual^runtime)
paths=[root/n for n in public]+[g/n for n in runtime]
assert all(p.is_file() and p.resolve().is_relative_to(root) for p in paths)
files={p.relative_to(root).as_posix():p.read_bytes() for p in sorted(paths)}
assert 'gamedata/scripts/gar_main.script' in files and len(files)==len(paths)
for key in files:
    assert not key.startswith('/') and '..' not in key and '\\' not in key
    if key in public:
        body=files[key].decode('utf-8')
        assert not re.search(r'[\x00-\x08\x0b-\x1f\ufffd]',body),key
        assert not re.search(r'(?i)private playtest|GAMMA Arsenal Roulette|[A-Z]:[\\/](?!/)',body),key
        for link in re.findall(r'\]\(([^)]+)\)',body):
            if link.startswith('https://'): continue
            assert (Path(key).parent/link).as_posix() in files,link
with zipfile.ZipFile(out,'x') as z:
    for name,b in files.items():
        rec=zipfile.ZipInfo(name,(2026,12,24,12,0,0))
        rec.create_system=0
        rec.external_attr=0x20
        z.writestr(rec,b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert z.namelist()==list(files)
    for n,b in files.items(): assert z.read(n)==b,n
print(f'{len(scripts)} scripts, {opts} MCM settings, {len(buttons)} MCM actions, {len(keys)} English strings, {len(dds)} textures, {len(files)} verified archive files')
print(out, out.stat().st_size, hashlib.sha256(out.read_bytes()).hexdigest())
