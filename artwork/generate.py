#!/usr/bin/env python3
"""Generate the new icon groups and animations from the included Lucide sources.
Requires Pillow and either macOS Swift/AppKit or CairoSVG.
"""
import colorsys
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "artwork/icon-sources.json").read_text())
S = 256
LANCZOS = Image.Resampling.LANCZOS
NEAREST = Image.Resampling.NEAREST

def rasterize(directory):
    src, dst = directory / "svg", directory / "png"
    src.mkdir(); dst.mkdir()
    for name, svg in DATA["icons"].items():
        (src / (name + ".svg")).write_text(svg.replace("currentColor", "#000000"))
    if sys.platform == "darwin" and shutil.which("swift"):
        subprocess.run(["swift", str(ROOT / "artwork/render-svg.swift"), str(src), str(dst)], check=True)
    else:
        import cairosvg
        for file in src.glob("*.svg"):
            cairosvg.svg2png(url=str(file), write_to=str(dst / (file.stem + ".png")),
                            output_width=S, output_height=S)
    return {p.stem: Image.open(p).convert("RGBA").getchannel("A").copy() for p in dst.glob("*.png")}

def rgb(h, s, v):
    return tuple(round(c * 255) for c in colorsys.hsv_to_rgb(h % 1, s, v))

def background(hue, pixel=False):
    if pixel:
        small = Image.new("RGBA", (32, 32))
        d = ImageDraw.Draw(small)
        d.rounded_rectangle((1, 1, 30, 30), radius=4, fill=rgb(hue, .65, .64),
                            outline=rgb(hue, .52, .9), width=1)
        d.rectangle((4, 3, 26, 10), fill=rgb(hue, .49, .85))
        d.rectangle((4, 11, 27, 16), fill=rgb(hue, .62, .76))
        return small.resize((S, S), NEAREST)
    im = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(im)
    for y in range(S):
        t = y / (S-1)
        d.line((0, y, S, y), fill=rgb(hue, .56 + .18*t, .94 - .31*t) + (255,))
    gloss = Image.new("RGBA", (S, S))
    gd = ImageDraw.Draw(gloss)
    curve = [(x, int(124 + 21*math.cos(x / S * math.pi) - 12*x/S)) for x in range(S)]
    gd.polygon([(0, 0), (S, 0)] + list(reversed(curve)), fill=(255, 255, 255, 42))
    im = Image.alpha_composite(im, gloss)
    mask = Image.new("L", (S, S))
    ImageDraw.Draw(mask).rounded_rectangle((5, 5, S-6, S-6), radius=47, fill=255)
    im.putalpha(mask)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, S-7, S-7), radius=46, outline=rgb(hue, .42, .95)+(210,), width=3)
    return im

def place_mask(base, mask, scale=160, dx=0, dy=0, rotation=0, pixel=False):
    if pixel:
        mask = mask.resize((16,16), LANCZOS).point(lambda v: 255 if v > 95 else 0)
    mask = mask.resize((max(1, int(scale)), max(1, int(scale))), NEAREST if pixel else LANCZOS)
    if rotation:
        mask = mask.rotate(rotation, resample=Image.Resampling.BICUBIC, expand=False)
    layer = Image.new("L", base.size)
    layer.paste(mask, ((S-mask.width)//2+int(dx), (S-mask.height)//2+int(dy)))
    return layer

def icon_layer(bg, mask, shine=0, hue=None):
    shadow = Image.new("L", bg.size)
    shadow.paste(mask, (2, 5))
    shadow = shadow.filter(ImageFilter.GaussianBlur(2)).point(lambda v: int(v*.42))
    shade = Image.new("RGBA", bg.size, (25, 30, 58, 255)); shade.putalpha(shadow)
    out = Image.alpha_composite(bg, shade)
    white = Image.new("RGBA", bg.size, (rgb(hue, .13, 1) if hue is not None else (247, 251, 255)) + (255,)); white.putalpha(mask)
    out = Image.alpha_composite(out, white)
    if shine:
        stripe = Image.new("L", bg.size)
        d = ImageDraw.Draw(stripe)
        x = int(-100 + 450 * shine)
        d.polygon([(x,0),(x+18,0),(x-85,S),(x-105,S)], fill=150)
        gleam = Image.new("RGBA", bg.size, (255,255,255,255))
        gleam.putalpha(ImageChops.multiply(stripe, mask))
        out = Image.alpha_composite(out, gleam)
    return out

def sparkle(d, x, y, r, color):
    d.polygon([(x,y-r),(x+r*.28,y-r*.28),(x+r,y),(x+r*.28,y+r*.28),
               (x,y+r),(x-r*.28,y+r*.28),(x-r,y),(x-r*.28,y-r*.28)], fill=color)

def scene():
    im = Image.new("RGBA", (S,S), (13,19,37,255))
    p = im.load()
    for y in range(S):
        for x in range(S):
            f = max(0, 1-math.hypot((x-127)/170, (y-129)/160))
            p[x,y] = (int(13+24*f), int(19+25*f), int(37+36*f), 255)
    return im

def coin_frame(t):
    # A dimensional, milled gold coin with a raised star on both faces.
    im = scene(); d = ImageDraw.Draw(im)
    a = 2*math.pi*t
    cx, cy = 128, 124
    rx = max(5, 65*abs(math.cos(a))); ry = 70
    edge = 11*math.sin(a)
    d.ellipse((48,199,208,218), fill=(18,22,39,255))
    for k in range(12, -1, -1):
        off = edge*k/12
        col = (143+int(35*k/12), 76+int(32*k/12), 20, 255)
        d.ellipse((cx-rx+off,cy-ry,cx+rx+off,cy+ry), fill=col,
                  outline=(99,54,18,255), width=2)
    if abs(edge)>3:
        for j in range(-60,61,9):
            y = cy+j
            w = rx*math.sqrt(max(0,1-(j/ry)**2))
            x = cx + (w if edge>0 else -w)
            d.line((x,y,x+edge,y),fill=(234,157,49,255),width=2)
    face = cx+edge
    d.ellipse((face-rx,cy-ry,face+rx,cy+ry),fill=(248,181,54,255),
              outline=(255,223,131,255),width=4)
    if rx>9:
        d.ellipse((face-rx*.82,cy-ry*.84,face+rx*.82,cy+ry*.84),
                  fill=(218,135,28,255),outline=(255,218,108,255),width=3)
        d.ellipse((face-rx*.69,cy-ry*.72,face+rx*.69,cy+ry*.72),
                  fill=(246,174,42,255),outline=(173,97,19,255),width=2)
        pts=[]
        for i in range(10):
            ang=-math.pi/2+i*math.pi/5
            r=1 if i%2==0 else .44
            pts.append((face+rx*.49*r*math.cos(ang),cy+40*r*math.sin(ang)))
        d.polygon(pts,fill=(255,223,112,255),outline=(153,82,17,255))
    if .08<t<.42:
        sparkle(d, 48+int(13*math.sin(t*math.pi)), 60, 7*math.sin((t-.08)/.34*math.pi), (255,231,155,255))
    return im

def chest_frame(t):
    # Original isometric wooden treasure chest. The lid rotates about its rear hinge.
    im = scene(); d = ImageDraw.Draw(im)
    phase = (1-math.cos(2*math.pi*t))/2
    openness = min(1, max(0, (phase-.07)/.83))
    angle = math.radians(104)*openness
    def proj(x,y,z):
        return (128 + 1.99*x - 1.43*y, 151 + .65*x + .81*y - 2.015*z)
    def poly(points, fill, outline=(58,32,28,255), width=3):
        q=[proj(*p) for p in points]
        d.polygon(q,fill=fill)
        d.line(q+[q[0]],fill=outline,width=width,joint="curve")
    def line(points, color, width=2):
        d.line([proj(*p) for p in points],fill=color,width=width,joint="curve")
    d.ellipse((34,207,222,235), fill=(13,16,30,255))
    # Front and side panels with wood grain and brass bands.
    poly([(-28,17,0),(28,17,0),(28,17,25),(-28,17,25)],(143,69,34,255))
    poly([(28,-17,0),(28,17,0),(28,17,25),(28,-17,25)],(103,46,26,255))
    for z in (7,14,21):
        line([(-27,17,z),(27,17,z)],(90,41,23,255),2)
        line([(28,-16,z),(28,16,z)],(75,35,23,255),2)
    for x in (-19,12):
        poly([(x,17.2,0),(x+5,17.2,0),(x+5,17.2,25),(x,17.2,25)],
             (209,139,46,255),width=2)
        for z in (4,20):
            px,py=proj(x+2,17,z)
            d.ellipse((px-2,py-2,px+2,py+2),fill=(255,211,109,255))
    poly([(-28,-17,25),(28,-17,25),(28,17,25),(-28,17,25)],(69,37,28,255))
    poly([(-24,-13,25.3),(24,-13,25.3),(24,13,25.3),(-24,13,25.3)],
         (48,28,23,255),width=2)
    if openness>.05:
        # Coins inside the chest, with individually outlined rims.
        for x,y,z in [(-18,-5,26),(-8,2,27),(3,-5,27),(13,3,27),(20,9,26),(-14,9,27),(0,9,28),(8,9,27)]:
            px,py=proj(x,y,z)
            d.ellipse((px-9,py-4,px+9,py+4),fill=(224,149,35,255),outline=(255,213,94,255),width=2)
    def lid(x,y,z):
        v=y+17
        return (x,-17+v*math.cos(angle)-z*math.sin(angle),
                25+v*math.sin(angle)+z*math.cos(angle))
    # Curved lid built from shaded wooden slats.
    sections=[(-17,0),(-14,7),(-8,11),(0,13),(8,11),(14,7),(17,0)]
    colors=[(112,53,28,255),(145,68,31,255),(172,88,38,255),
            (185,102,45,255),(151,72,32,255),(122,52,25,255)]
    order=range(6) if openness<.55 else reversed(range(6))
    for i in order:
        y1,z1=sections[i]; y2,z2=sections[i+1]
        poly([lid(-28,y1,z1),lid(28,y1,z1),lid(28,y2,z2),lid(-28,y2,z2)],colors[i],width=2)
        for x in (-20,13):
            poly([lid(x,y1,z1+.4),lid(x+5,y1,z1+.4),lid(x+5,y2,z2+.4),lid(x,y2,z2+.4)],
                 (222,155,55,255),width=1)
    poly([lid(28,y,z) for y,z in sections],(115,49,25,255),width=2)
    # Front brass latch stays attached to the chest body.
    poly([(-4,17.4,17),(4,17.4,17),(4,17.4,26),(-4,17.4,26)],(232,168,61,255),width=2)
    px,py=proj(0,17.7,20)
    d.ellipse((px-2,py-2,px+2,py+3),fill=(68,36,23,255))
    for i in range(5):
        f=(t*1.35+i*.19)%1
        power=openness*math.sin(math.pi*f)
        if power>.12:
            x=76+i*25+7*math.sin(i*2+t*6)
            y=112-75*f+(i%2)*12
            sparkle(d,x,y,5*power+2,(255,211,100,255))
    return im

def animated_frame(spec, masks, t, hue):
    mode=spec["mode"]
    if mode=="coin": return coin_frame(t)
    if mode=="chest": return chest_frame(t)
    bg=background(hue, spec["name"].startswith("pixel_"))
    mask=masks[spec["icon"]]
    wave=math.sin(2*math.pi*t)
    scale=160; dx=dy=rot=0
    if mode=="spin": rot=360*t
    elif mode=="pulse": scale=155+10*wave
    elif mode=="shake": dx=7*math.sin(6*math.pi*t)*math.sin(math.pi*t)
    elif mode=="bounce": dy=-10*abs(math.sin(math.pi*t))
    elif mode=="ring": rot=17*math.sin(4*math.pi*t)*math.sin(math.pi*t)
    elif mode=="wave": dx=6*wave; dy=3*math.cos(2*math.pi*t)
    elif mode=="roll": rot=360*t; scale=150+4*wave
    elif mode=="flip": scale=160
    m=place_mask(bg,mask,scale,dx,dy,rot,spec["name"].startswith("pixel_"))
    if mode=="flip":
        # Compress the face around its vertical axis.
        w=max(4,int(S*abs(math.cos(2*math.pi*t))))
        m=m.resize((w,S),LANCZOS)
        full=Image.new("L",(S,S)); full.paste(m,((S-w)//2,0)); m=full
    out=icon_layer(bg,m,(t*1.35)%1 if mode=="shine" else 0,hue)
    d=ImageDraw.Draw(out)
    if mode=="rain":
        for i in range(7):
            y=int(((t*1.6+i*.17)%1)*S)
            x=26+(i*37)%210
            d.ellipse((x-5,y-7,x+5,y+7),fill=(255,204,82,255),outline=(183,117,30,255),width=2)
    elif mode=="bars":
        for i in range(5):
            h=10+int(20*(1+math.sin(2*math.pi*t+i*.9))/2)
            x=75+i*22
            d.rounded_rectangle((x,226-h,x+10,226),radius=4,fill=(245,249,255,230))
    elif mode=="progress":
        d.rounded_rectangle((48,217,208,229),radius=6,fill=(30,42,78,180))
        w=8+int(144*(1-math.cos(2*math.pi*t))/2)
        d.rounded_rectangle((51,220,51+w,226),radius=3,fill=(244,250,255,255))
    elif mode=="sweep":
        overlay=Image.new("RGBA",(S,S)); od=ImageDraw.Draw(overlay)
        x=int(-50+360*t)
        od.polygon([(x,0),(x+12,0),(x-65,S),(x-77,S)],fill=(255,255,255,48))
        clip=Image.new("L",(S,S)); ImageDraw.Draw(clip).rounded_rectangle((8,8,248,248),radius=44,fill=255)
        overlay.putalpha(ImageChops.multiply(overlay.getchannel("A"),clip))
        out=Image.alpha_composite(out,overlay)
    return out

def save_gif(frames, path):
    frames=[f.convert("RGB").resize((128,128),LANCZOS) for f in frames]
    # One shared palette avoids color flicker between frames.
    sample=Image.new("RGB",(128*4,128*3))
    for i in range(12):
        sample.paste(frames[i*len(frames)//12],((i%4)*128,(i//4)*128))
    palette=sample.quantize(colors=192,method=Image.Quantize.MEDIANCUT)
    indexed=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    indexed[0].save(path,save_all=True,append_images=indexed[1:],duration=75,
                    loop=0,disposal=2,optimize=False)

def main():
    with tempfile.TemporaryDirectory() as temp:
        masks=rasterize(Path(temp))
    for index,(category,items) in enumerate(DATA["groups"].items()):
        folder=ROOT/category; folder.mkdir(exist_ok=True)
        for n,(name,icon) in enumerate(items.items()):
            # Spread colors across each category instead of assigning one hue per group.
            hue=(.57+index*.61803398875+n/len(items))%1
            bg=background(hue,category=="pixel_art")
            mask=place_mask(bg,masks[icon],164,pixel=category=="pixel_art")
            icon_layer(bg,mask,hue=hue).resize((128,128),LANCZOS).save(folder/(name+".png"),optimize=True)
    folder=ROOT/"animations"; folder.mkdir(exist_ok=True)
    for i,spec in enumerate(DATA["animations"]):
        frames=[animated_frame(spec,masks,j/24,(.54+i*.61803398875)%1) for j in range(24)]
        save_gif(frames,folder/(spec["name"]+".gif"))
    print("Generated",sum(map(len,DATA["groups"].values())),"PNG icons and",len(DATA["animations"]),"GIFs")

if __name__=="__main__":
    main()

