"""Review a local KEY=value file without exposing stored values."""
import argparse
import json
import re
from pathlib import Path

def parse(lines):
    result={}; duplicates=set()
    for i,raw in enumerate(lines,1):
        line=raw.strip()
        if not line or line.startswith("#"): continue
        if "=" not in line: raise ValueError(f"invalid assignment at line {i}")
        key,val=line.split("=",1);key=key.strip()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*",key):
            raise ValueError(f"invalid key at line {i}")
        if key in result: duplicates.add(key)
        result[key]=val.strip().strip('"').strip("'")
    return result,duplicates

def audit(values,duplicates):
    issues=[]
    def add(key,message): issues.append({"key":key,"finding":message})
    for k in sorted(duplicates): add(k,"Duplicate assignment; verify effective value.")
    for k in ("DEBUG","FLASK_DEBUG","DJANGO_DEBUG"):
        if values.get(k,"").lower() in {"1","true","yes","on"}:
            add(k,"Debug mode enabled; review before production deployment.")
    if values.get("CORS_ALLOW_ORIGIN","")=="*":
        add("CORS_ALLOW_ORIGIN","Wildcard origin; validate against application requirements.")
    if values.get("COOKIE_SECURE","").lower() not in {"1","true","yes","on"}:
        add("COOKIE_SECURE","Missing or disabled secure-cookie setting; verify effective HTTPS configuration.")
    if values.get("COOKIE_HTTPONLY","").lower() not in {"1","true","yes","on"}:
        add("COOKIE_HTTPONLY","Missing or disabled HttpOnly setting; verify cookie requirements.")
    return issues

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("config");a=p.parse_args()
    try:
        with Path(a.config).open(encoding="utf-8") as f:
            print(json.dumps(audit(*parse(f)),indent=2))
    except (OSError,ValueError) as e: p.exit(2,f"error: {type(e).__name__}\n")
if __name__=="__main__": main()
