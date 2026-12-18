#!/usr/bin/env python3
import argparse, json
from PIL import Image
def check(path,width=None,height=None):
    im=Image.open(path); ok=(width is None or im.width==width) and (height is None or im.height==height)
    return {"path":path,"width":im.width,"height":im.height,"format":im.format,"valid":ok}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("path"); p.add_argument("--width",type=int); p.add_argument("--height",type=int); a=p.parse_args(); print(json.dumps(check(a.path,a.width,a.height),indent=2))
