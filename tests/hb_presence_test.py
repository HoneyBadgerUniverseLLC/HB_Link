import pathlib,sys,secrets,threading,urllib.request
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"tools"))
from hb_relay import Relay,NODES
with Relay(("127.0.0.1",0),secrets.token_hex(8)) as relay:
    t=threading.Thread(target=relay.serve_forever,daemon=True);t.start()
    base=f"http://127.0.0.1:{relay.server_port}/h/{relay.room}/p/"
    def req(p):
        with urllib.request.urlopen(base+p,timeout=2) as r:return r.read().decode().strip()
    try:
        assert all(n+" unknown" in req("list") for n in NODES)
        for n in NODES:assert req(n+"/hello")=="HB HELLO "+n
        assert all(n+" seen" in req("list") for n in NODES)
        relay.presence["pico"]-=61
        assert "pico unknown" in req("list")
    finally:relay.shutdown();t.join()
print("PASS explicit four-node presence and expiry")
