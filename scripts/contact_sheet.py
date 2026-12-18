#!/usr/bin/env python3
import argparse, math
from PIL import Image
def contact_sheet(paths,out,cols=3,thumb=360):
    ims=[Image.open(p).convert("RGB") for p in paths]
    thumbs=[]
    for im in ims:
        r=thumb/im.width; thumbs.append(im.resize((thumb,max(1,int(im.height*r)))))
    rows=math.ceil(len(thumbs)/cols); cell_h=max(x.height for x in thumbs)
    sheet=Image.new("RGB",(cols*thumb,rows*cell_h),"white")
    for i,im in enumerate(thumbs): sheet.paste(im,((i%cols)*thumb,(i//cols)*cell_h))
    sheet.save(out); return out
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("out"); p.add_argument("images",nargs="+"); p.add_argument("--cols",type=int,default=3); a=p.parse_args(); print(contact_sheet(a.images,a.out,a.cols))
