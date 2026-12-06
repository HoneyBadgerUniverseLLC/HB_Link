"""Explicit local export of HB Link operational metadata to Continuum."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

NODES=("mac","pico","gizmo","mellivora")

def export_snapshot(destination, counts):
    records=[]
    for node,count in counts.items():
        if node not in NODES or type(count) is not int or not 0<=count<=8:
            raise ValueError("invalid inbox count")
        records.append(dict(timestamp=datetime.now(timezone.utc).isoformat(),
                            text=f"HB Link inbox occupancy: {count} of 8",
                            title=f"HB Link snapshot: {node}",actor=node,
                            kind="device-status",tags="hb-link,operational-metadata"))
    if not records:raise ValueError("empty snapshot")
    destination=Path(destination)
    if destination.suffix!=".jsonl":raise ValueError("choose a JSONL destination")
    fd=os.open(destination,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as f:
        f.write(json.dumps({"_mapping":{k:k for k in records[0]}})+"\n")
        for record in records:f.write(json.dumps(record)+"\n")
    return len(records)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--continuum",type=Path,required=True)
    p.add_argument("--archive",type=Path,required=True)
    p.add_argument("--apply",action="store_true",help="import explicitly; default preview")
    p.add_argument("source",type=Path)
    a=p.parse_args()
    checkout=a.continuum.expanduser().resolve(strict=True)
    archive=a.archive.expanduser().resolve(strict=True)
    source=a.source.expanduser().resolve(strict=True)
    if not archive.is_dir() or not source.is_file() or source.suffix!=".jsonl":p.error("explicit archive directory and JSONL file required")
    cli=checkout/"dispatch.py"
    if not cli.is_file():p.error("Continuum checkout required")
    args=[sys.executable,str(cli),"--archive",str(archive),"import-auto",str(source),"--only","log"]
    if not a.apply:args.append("--preview")
    subprocess.run(args,cwd=checkout,check=True,timeout=120)
if __name__=="__main__":main()
