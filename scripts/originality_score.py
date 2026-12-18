#!/usr/bin/env python3
import argparse, json
CORE=["premise","world_rules","characters","visual","episode_engine"]
def score(data):
    vals=list(data.values()); avg=sum(vals)/len(vals) if vals else 0
    return {"average":round(avg,2),"core_below_5":[k for k in CORE if data.get(k,0)<5],"eight_plus":sum(v>=8 for v in vals),"pass":avg>=7 and all(data.get(k,0)>=5 for k in CORE) and sum(v>=8 for v in vals)>=3}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("path"); a=p.parse_args(); print(json.dumps(score(json.load(open(a.path))),indent=2))
