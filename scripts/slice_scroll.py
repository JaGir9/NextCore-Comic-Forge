#!/usr/bin/env python3
import argparse, os
from PIL import Image
def slice_scroll(src,out,height=1280):
    os.makedirs(out,exist_ok=True); im=Image.open(src); paths=[]
    for i,y in enumerate(range(0,im.height,height),1):
        path=os.path.join(out,f"slice-{i:03d}.png"); im.crop((0,y,im.width,min(y+height,im.height))).save(path); paths.append(path)
    return paths
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("src"); p.add_argument("out"); p.add_argument("--height",type=int,default=1280); a=p.parse_args(); print("\n".join(slice_scroll(a.src,a.out,a.height)))
