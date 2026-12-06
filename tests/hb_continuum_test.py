import json,pathlib,sys,tempfile
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"tools"))
from hb_continuum import export_snapshot
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)/"snapshot.jsonl"
    assert export_snapshot(p,{"mac":1,"pico":0,"gizmo":2,"mellivora":0})==4
    rows=[json.loads(s) for s in p.read_text().splitlines()]
    assert "_mapping" in rows[0] and len(rows)==5
    assert all(set(r)=={"timestamp","text","title","actor","kind","tags"} for r in rows[1:])
    assert p.stat().st_mode&0o777==0o600
    try:export_snapshot(p,{"mac":0})
    except FileExistsError:pass
    else:raise AssertionError("overwrite")
print("PASS Continuum metadata schema, permissions, no overwrite")
