#!/usr/bin/env python3
import argparse, json, os, sys
REQ=["SKILL.md","skill.yaml","README.md","LICENSE","NOTICE.md","references/router-and-lanes.md","references/manhwa-manhua.md","references/genre-focus-packs.md","references/mix-recipes.md","references/signature-engine.md","references/dialogue-and-lettering.md","references/production-qc-repair.md","profiles/sembilan-menit.json","profiles/guru-tanpa-nama.json","profiles/pintu-terakhir.json","scripts/route_request.py","scripts/slice_scroll.py","scripts/contact_sheet.py","scripts/make_pdf.py"]
def validate(root):
    missing=[p for p in REQ if not os.path.isfile(os.path.join(root,p))]
    return {"valid":not missing,"missing":missing,"required":len(REQ)}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("root",nargs="?",default="."); a=p.parse_args(); r=validate(a.root); print(json.dumps(r,indent=2)); sys.exit(0 if r["valid"] else 1)
