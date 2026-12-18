#!/usr/bin/env python3
import argparse, json
def lum(hexcolor):
    h=hexcolor.lstrip('#'); rgb=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    rgb=[c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4 for c in rgb]
    return .2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2]
def ratio(fg,bg):
    a,b=sorted([lum(fg),lum(bg)],reverse=True); return round((a+.05)/(b+.05),2)
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("fg"); p.add_argument("bg"); a=p.parse_args(); r=ratio(a.fg,a.bg); print(json.dumps({"ratio":r,"aa_normal":r>=4.5,"aa_large":r>=3},indent=2))
