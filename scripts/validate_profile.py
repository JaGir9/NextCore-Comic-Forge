#!/usr/bin/env python3
import argparse, json, sys
REQ=["id","title","language","format","mode","mix","signature","continuity_watch"]
def validate(data):
    errors=[f"missing:{k}" for k in REQ if k not in data]
    total=sum(x.get("percent",0) for x in data.get("mix",[]))
    if total!=100: errors.append(f"mix_total:{total}")
    if data.get("mode") not in ("focus","mix"): errors.append("mode_invalid")
    return errors
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("path"); a=p.parse_args()
    data=json.load(open(a.path,encoding="utf-8")); errors=validate(data)
    print(json.dumps({"valid":not errors,"errors":errors},indent=2)); sys.exit(1 if errors else 0)
