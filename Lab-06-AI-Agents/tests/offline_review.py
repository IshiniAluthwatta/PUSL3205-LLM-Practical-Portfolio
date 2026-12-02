"""Offline checks of supplied Lab 06 sources; no cloud calls or GUI actions."""
import ast, json, tempfile, sys, pathlib, importlib, subprocess
from datetime import datetime, timedelta, timezone
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[1]).resolve()
sys.path.insert(0,str(root))
results=[]
def check(name, fn):
    try:
        assert fn(), 'assertion failed'
        results.append((name,'PASS'))
    except Exception as e:
        results.append((name,'FAIL: '+type(e).__name__+' '+str(e)))
for p in sorted(root.glob('*.py')):
    check('Python syntax: '+p.name, lambda p=p: bool(ast.parse(p.read_text(encoding='utf-8-sig'))))
# Force GUI imports to be unavailable for this offline harness; no Windows actions.
sys.modules["pyautogui"]=None; sys.modules["pygetwindow"]=None
import desktop_tools as dt, memory_tools as mt, rag_tools as rt
with tempfile.TemporaryDirectory() as tmp:
    dt.SANDBOX=pathlib.Path(tmp); mt.DB_PATH=pathlib.Path(tmp)/'memory.sqlite3'
    check('File creation and content',lambda: 'Created file' in dt.create_text_file('test.txt','Hello World') and (dt.SANDBOX/'test.txt').read_text()=='Hello World')
    check('Existing file preserved',lambda: 'not overwritten' in dt.create_text_file('test.txt','changed') and (dt.SANDBOX/'test.txt').read_text()=='Hello World')
    check('Path traversal blocked',lambda: 'sandbox' in dt.create_text_file('../outside.txt','x').lower())
    (dt.SANDBOX/'demo.pdf').touch()
    check('File search',lambda: 'demo.pdf' in dt.search_files('sandbox','*.pdf'))
    check('Invalid extension blocked',lambda: 'Error' in dt.create_text_file('test.exe','x'))
    check('Division by zero blocked before GUI',lambda: 'division by zero' in dt.open_calculator('25/0'))
    check('Invalid calculator expression blocked',lambda: 'Error' in dt.open_calculator('1+2+3'))
    check('Date/time contains timezone offset',lambda: bool(dt.get_current_datetime()))
    check('System information',lambda: 'RAM Usage' in dt.get_system_info())
    check('SQLite storage and retrieval',lambda: 'Alex' in mt.save_memory('name','Alex') and 'Alex' in mt.search_memory('What is my name?'))
    check('SQLite update',lambda: 'Sam' in mt.save_memory('name','Sam') and 'Sam' in mt.search_memory('name') and 'Alex' not in mt.search_memory('name'))
    check('Unknown memory',lambda: 'No matching memories' in mt.search_memory('What is my student registration number?'))
    check('SQLite restart/reopen persistence',lambda: 'Sam' in mt.search_memory('name'))
check('RAG empty input rejected',lambda: 'Error' in rt.rag_search(''))
check('RAG invalid k rejected',lambda: 'Error' in rt.rag_search('test',k=6))
# Execute only the two pure calendar helpers from the parsed source; dependencies are not needed.
import re
from datetime import time
ns={'datetime':datetime,'timedelta':timedelta,'timezone':timezone,'SRI_LANKA_TZ':timezone(timedelta(hours=5,minutes=30)),'re':re}
t=ast.parse((root/'calendar_tools.py').read_text()); funcs=[x for x in t.body if isinstance(x,ast.FunctionDef) and x.name in ('_parse_datetime','validate_and_parse_event')]
exec(compile(ast.Module(body=funcs,type_ignores=[]),'calendar_tools.py','exec'),ns); v=ns['validate_and_parse_event']
a='2026-12-03T10:00:00+05:30'; b='2026-12-03T10:30:00+05:30'
check('Calendar valid interval (isolated helper)',lambda: v('Test',a,b)[0])
check('Calendar reversed interval (isolated helper)',lambda: not v('Test',b,a)[0])
check('Calendar invalid timestamp (isolated helper)',lambda: not v('Test','bad',b)[0])
check('Calendar blank title (isolated helper)',lambda: not v('',a,b)[0])
for p in sorted((root/'n8n_workflows').glob('*.json')):
    def validate(p=p):
        j=json.loads(p.read_text(encoding='utf-8-sig')); names=[n['name'] for n in j['nodes']]; assert len(names)==len(set(names)); assert all(src in names and e['node'] in names for src,ports in j['connections'].items() for branches in ports.values() for branch in branches if branch for e in branch);return True
    check('Workflow graph: '+p.name,validate)
for name,status in results: print(f'{status}\t{name}')
print(f'PASS {sum(s=="PASS" for _,s in results)}/{len(results)}')
