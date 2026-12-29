#!/usr/bin/env python3
"""Render MooChrome's silent, schematic framing comparison (Pillow + FFmpeg).

Outputs framing-demo.gif and framing-demo.mp4 into the selected directory.
The landscape is an original illustration, not a photograph or device recording.
"""
from __future__ import annotations
import argparse
import math
import os
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 620
FPS, HOLD, MOVE = 24, 1.9, 0.7
X, Y, SW, SH = 36, 124, 660, 440
MODES = (("3:2", 3264, "Full frame", 2), ("65:24", 1808, "Wide panorama", 6), ("2.35:1", 2080, "Cinema framing", 26))
BG = "#101413"
PAPER = "#F2EDE1"
MUTED = "#A6B6AB"
ACC = "#FFAB69"
AQUA = "#62C7B4"

FONT_DIR = Path(os.environ.get("MOOCHROME_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))

def font(size: int, bold: bool = False, mono: bool = False):
    name = "DejaVuSansMono.ttf" if mono else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(str(FONT_DIR / name), size)

def label(d, xy, msg, size, fill=PAPER, bold=False, mono=False, **kwargs):
    d.text(xy, msg, fill=fill, font=font(size, bold, mono), **kwargs)

def polygon(d, pts, color):
    d.polygon([(round(x*SW), round(y*SH)) for x, y in pts], fill=color)

def landscape():
    # Deliberately flat illustration: limited palette for a clean and compact GIF.
    im = Image.new("RGB", (SW, SH), "#EAB687")
    d = ImageDraw.Draw(im)
    d.rectangle((0,0,SW,196),fill="#E7A378")
    d.rectangle((0,196,SW,SH),fill="#EDBC91")
    sx,sy=round(SW*.68),round(SH*.29)
    d.ellipse((sx-48,sy-48,sx+48,sy+48),fill="#F7DBA0")
    polygon(d,[(0,.39),(.08,.34),(.16,.37),(.24,.25),(.33,.42),(.43,.34),(.52,.42),(.62,.365),(.75,.44),(.87,.35),(1,.29),(1,.63),(0,.63)],"#B77468")
    polygon(d,[(0,.43),(.14,.49),(.23,.44),(.30,.47),(.39,.39),(.49,.49),(.59,.51),(.69,.49),(.78,.42),(.88,.43),(1,.47),(1,.66),(0,.66)],"#866560")
    polygon(d,[(0,.53),(.17,.57),(.25,.54),(.35,.58),(.47,.56),(.6,.58),(.68,.55),(.85,.57),(1,.50),(1,1),(0,1)],"#7DAEA5")
    # Reflections, deliberately stylized.
    for i,(cx,cy,ww) in enumerate([(.68,.60,.12),(.68,.63,.17),(.66,.66,.11),(.7,.69,.18),(.68,.73,.10),(.67,.78,.15),(.71,.81,.08),(.66,.86,.19)]):
        x=int(cx*SW); y=int(cy*SH); hx=int(ww*SW/2)
        d.rectangle((x-hx,y,x+hx,y+(3 if i<4 else 2)),fill="#E4C48A")
    polygon(d,[(0,.51),(.08,.54),(.14,.60),(.21,.57),(.30,.65),(.38,.69),(.46,.73),(0,.78)],"#426E6B")
    polygon(d,[(0,.58),(.095,.62),(.15,.69),(.24,.73),(.32,.77),(.39,.85),(.49,1),(0,1)],"#254E4E")
    polygon(d,[(1,.63),(.94,.69),(.87,.72),(.82,.79),(.72,.85),(.64,1),(1,1)],"#244949")
    # Birds in sky and reed silhouettes in the foreground emphasize the cropped material.
    for px,py in [(0.33,.19),(.365,.165),(.40,.205)]:
        xx,yy=px*SW,py*SH
        d.line([(xx-7,yy-3),(xx,yy),(xx+7,yy-4)],fill="#69565B",width=2)
    for i in range(12):
        xx=13+i*16; yy=SH-18-((i*29)%40); hh=22+(i*17)%30
        d.line((xx,SH,xx+5,yy-hh),fill="#173635",width=2)
    return im

SCENE=landscape()
DARK=Image.blend(SCENE,Image.new("RGB",SCENE.size,BG),.73)
total_per_mode=round((HOLD+MOVE)*FPS)
N=total_per_mode*len(MODES)
def smooth(x):
    return x*x*(3-2*x)

def state(frame):
    k=(frame//total_per_mode)%len(MODES)
    local=(frame%total_per_mode)/FPS
    if local<HOLD:
        return k,MODES[k][1],False
    q=smooth(min(1.0,(local-HOLD)/MOVE))
    j=(k+1)%len(MODES)
    return k if q<.5 else j,MODES[k][1]+(MODES[j][1]-MODES[k][1])*q,True

def draw(frame):
    k,height,moving=state(frame)
    ratio,pixels,desc,observed=MODES[k]
    im=Image.new("RGB",(W,H),BG)
    d=ImageDraw.Draw(im)
    for i,color in enumerate((AQUA,"#FFD291","#EF7951")):
        xx=38+i*13
        d.polygon([(xx+5,29),(xx+14,29),(xx+9,56),(xx,56)],fill=color)
    label(d,(88,25),"MooChrome",36,bold=True)
    label(d,(341,35),"X100T  /  FRAMING STUDY",16,fill=MUTED,mono=True)
    label(d,(36,88),"SAME WIDTH. DIFFERENT FRAMES.",20,bold=True)
    im.paste(DARK,(X,Y))
    h=min(SH,max(1,round(SH*(height/3264))))
    y0=(SH-h)//2
    im.paste(SCENE.crop((0,y0,SW,y0+h)),(X,Y+y0))
    t=Y+y0; b=t+h-1; l=X; r=X+SW-1
    d=ImageDraw.Draw(im)
    d.rectangle((X,Y,X+SW-1,Y+SH-1),outline="#667A70",width=1)
    # Orange crop boundary and corner guides; the dark bands show what lies outside.
    d.rectangle((l,t,r,b),outline=ACC,width=2)
    for xx,yy,sx,sy in [(l,t,1,1),(r,t,-1,1),(l,b,1,-1),(r,b,-1,-1)]:
        d.line([(xx,yy+sy*19),(xx,yy),(xx+sx*19,yy)],fill=PAPER,width=3)
    # One small status tag in the underlying illustration.
    d.rectangle((X+12,Y+12,X+196,Y+40),fill=BG)
    label(d,(X+22,Y+16),"ILLUSTRATED SCENE",13,fill=MUTED,bold=True)
    # Readout panel.
    rx=729
    label(d,(rx,123),"FRAME  /  "+str(k+1).zfill(2),15,fill=AQUA,mono=True)
    label(d,(rx,146),ratio,73,bold=True)
    label(d,(rx,238),desc,24,bold=True)
    label(d,(rx,283),"MAIN JPEG DIMENSIONS",16,fill=MUTED,mono=True)
    label(d,(rx,308),f"4896 × {pixels}",31,bold=True)
    label(d,(rx,355),f"{observed} observed JPEG"+("s" if observed!=1 else ""),18,fill=MUTED)
    for i,(rr,hh,_,_) in enumerate(MODES):
        yy=412+i*46
        ww=52; mh=round(ww*hh/4896)
        xx=rx+2
        ink=ACC if i==k else "#697B72"
        d.rectangle((xx,yy+(34-mh)//2,xx+ww,yy+(34+mh)//2),outline=ink,width=2)
        label(d,(rx+67,yy+2),rr,22,fill=PAPER if i==k else MUTED,bold=i==k)
        if i==k:
            label(d,(1046,yy+6),"CURRENT",12,fill=ACC,bold=True,anchor="ra")
    label(d,(36,591),"Framing illustration · not camera footage",16,fill=MUTED)
    label(d,(1046,591),"Observed with X100T-Custom v0.9.8",16,fill=MUTED,anchor="ra")
    return im

def run(out: Path):
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="moochrome-frames-") as tmp:
        p=Path(tmp)
        for i in range(N):
            draw(i).save(p/f"frame-{i:04d}.png")
        source=str(p/"frame-%04d.png")
        subprocess.run(["ffmpeg","-v","error","-y","-framerate",str(FPS),"-i",source,"-c:v","libx264","-pix_fmt","yuv420p","-crf","21","-movflags","+faststart","-an",str(out/"framing-demo.mp4")],check=True)
        # 10 fps and 810px wide limits download size without tiny unreadable type.
        filters="fps=10,scale=810:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4"
        subprocess.run(["ffmpeg","-v","error","-y","-framerate",str(FPS),"-i",source,"-filter_complex_threads","1","-filter_complex",filters,"-loop","0",str(out/"framing-demo.gif")],check=True)
        for mode in range(3):
            draw(mode*total_per_mode+30).save(out/f"preview-{mode+1}.png")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    run(parser.parse_args().out)
