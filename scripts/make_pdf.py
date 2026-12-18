#!/usr/bin/env python3
import argparse
from PIL import Image
def make_pdf(paths,out):
    ims=[Image.open(p).convert("RGB") for p in paths]
    ims[0].save(out,save_all=True,append_images=ims[1:]); return out
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("out"); p.add_argument("images",nargs="+"); a=p.parse_args(); print(make_pdf(a.images,a.out))
