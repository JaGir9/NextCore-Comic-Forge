#!/usr/bin/env python3
import argparse, json
GENRES={"hunter":"hunter-system","dungeon":"hunter-system","system":"system","kultivasi":"cultivation","cultivation":"cultivation","murim":"murim","ceo":"ceo-business","bisnis":"business","investor":"business","regression":"regression","masa depan":"future-knowledge","sekolah":"school","horror":"horror","romance":"romance","istana":"palace","wuxia":"wuxia","manhwa":"manhwa","manhua":"manhua"}
STAGES={"qc":"qc","perbaiki":"repair","repair":"repair","export":"export","lettering":"lettering","gelembung":"lettering","episode":"episode","segmen":"segment","lanjutkan":"continue"}
def route(text):
    t=text.lower(); genres=sorted({v for k,v in GENRES.items() if k in t})
    stage=next((v for k,v in STAGES.items() if k in t),"create")
    mode="mix" if ("mix" in t or "%" in t or len(genres)>1) else "focus"
    return {"mode":mode,"genres":genres,"stage":stage,"modules":["router-and-lanes","signature-engine","production-qc-repair"]}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("text"); a=p.parse_args(); print(json.dumps(route(a.text),ensure_ascii=False,indent=2))
