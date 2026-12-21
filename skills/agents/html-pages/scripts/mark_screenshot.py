"""Crop, zoom and outline a screenshot for html-pages proof and compare pages.

Usage:
  python3 mark_screenshot.py SRC DST X0 Y0 X1 Y1 [--max-width 1000] \
      [--mark X0 Y0 X1 Y1 "label"]...

Box and marks use source-image pixel coordinates. Each mark gets a 3px red
outline and an optional red label below it; the crop is enlarged by
--zoom (capped at --max-width), and space is added below or to the right
when a label won't fit, so the whole label is always visible. Needs Pillow.
"""
import argparse
import math, os
from PIL import Image, ImageDraw, ImageFont
RED=(220,0,0)
def font(px):
    try: return ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', px)
    except Exception: return ImageFont.load_default()
def crop(src, box, bg):
    im=Image.open(src).convert('RGB'); x0,y0,x1,y1=box
    out=Image.new('RGB',(x1-x0,y1-y0),bg); out.paste(im.crop((max(x0,0),max(y0,0),min(x1,im.width),min(y1,im.height))),(max(0,-x0),max(0,-y0)))
    return out
def make(src, dst, box, marks, maxw=1000, bg=(255,255,255), zoom=2.0):
    """marks: list of (x0,y0,x1,y1,label|None) in source-image coordinates.

    The crop is scaled up by `zoom`, capped so it is at most `maxw` wide.
    When a label does not fit inside the crop, white space is added below.
    """
    im=crop(src,box,bg)
    scale=min(zoom, maxw/im.width)
    if scale!=1: im=im.resize((round(im.width*scale),round(im.height*scale)),Image.LANCZOS)
    f=font(15); probe=ImageDraw.Draw(im)
    need=0; wide=im.width
    for m in marks:
        if m[4]:
            wide=max(wide, round(probe.textlength(m[4],font=f))+12)
            bottom=(m[3]-box[1])*scale+3+20
            top=(m[1]-box[1])*scale-23
            if bottom>im.height and top<0: need=max(need, round(bottom-im.height)+2)
    if need or wide>im.width:
        grown=Image.new('RGB',(wide,im.height+need),bg); grown.paste(im,(0,0)); im=grown
    d=ImageDraw.Draw(im)
    for m in marks:
        a,b,c,e,label=m[:5]; pos=m[5] if len(m)>5 else 'below'
        r=[(a-box[0])*scale,(b-box[1])*scale,(c-box[0])*scale,(e-box[1])*scale]
        d.rectangle(r,outline=RED,width=3)
        if label:
            tw=d.textlength(label,font=f)
            if pos=='above-right': x=min(r[2],im.width-2)-tw-10; y=r[1]-23
            elif pos=='right': x=r[2]+6; y=r[1]+3
            elif pos=='right-up': x=r[2]+6; y=r[1]-24
            else:
                x=max(2,min(r[0],im.width-tw-10)); y=r[3]+3
                if y+22>im.height: y=r[1]-23
            d.rectangle([x,y,x+tw+8,y+20],fill=RED); d.text((x+4,y+2),label,fill=(255,255,255),font=f)
    im.save(dst,optimize=True); print(dst, im.size)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Crop, zoom and outline a screenshot.')
    ap.add_argument('src'); ap.add_argument('dst')
    ap.add_argument('box', nargs=4, type=int, metavar=('X0', 'Y0', 'X1', 'Y1'))
    ap.add_argument('--max-width', type=int, default=1000)
    ap.add_argument('--zoom', type=float, default=2.0, help='scale factor, capped by --max-width (default 2)')
    ap.add_argument('--mark', nargs=5, action='append', default=[], metavar=('X0', 'Y0', 'X1', 'Y1', 'LABEL'))
    a = ap.parse_args()
    marks = [(int(m[0]), int(m[1]), int(m[2]), int(m[3]), m[4] or None) for m in a.mark]
    make(a.src, a.dst, tuple(a.box), marks, maxw=a.max_width, zoom=a.zoom)
