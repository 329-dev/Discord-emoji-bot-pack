#!/usr/bin/env python3
"""Draw original Discord bot emoji for accessibility, streaming, workflow and privacy."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
S = 3
INK = "#17243b"
WHITE = "#f4f7ff"
PALE = "#c8d7f0"
GROUPS = {
    "accessibility": {
        "assistive_listening": "#50d5c9", "captions": "#75b7ff", "color_contrast": "#f5c45b", "keyboard_access": "#ae91ff",
        "reduced_motion": "#63d6a5", "screen_reader": "#ff9b80", "sign_language": "#e98ac7", "text_alternative": "#7ec8e8",
    },
    "streaming": {
        "clip": "#9e8cff", "live": "#ff7186", "raid": "#ffad62", "schedule": "#69c6ff",
        "stream_chat": "#60dfc3", "subscriber": "#f3c45f", "viewer_count": "#d88dff", "offline": "#a4b4d1",
    },
    "developer_workflow": {
        "deploy": "#57d7c6", "environment": "#71bbff", "feature_flag": "#f2c65d", "incident": "#ff7186",
        "pipeline": "#a98cff", "pull_request": "#7edc9e", "release": "#ffae67", "rollback": "#63c7e9",
    },
    "privacy_controls": {
        "consent": "#65d6a6", "data_export": "#6fc5ff", "data_retention": "#f0c45a", "delete_data": "#ff7b82",
        "opt_out": "#b19aff", "private": "#61d6d1", "pseudonymize": "#e794c6", "restricted_access": "#ffad66",
    },
}

def box(v): return tuple(round(x*S) for x in v)
def pts(v): return [(round(x*S), round(y*S)) for x,y in v]

class Icon:
    def __init__(self, accent):
        self.im = Image.new("RGBA", (128*S,128*S), (0,0,0,0))
        d = ImageDraw.Draw(self.im)
        d.rounded_rectangle(box((4,4,124,124)), radius=23*S, fill="#131d34", outline="#344563", width=2*S)
        d.rounded_rectangle(box((7,7,121,119)), radius=20*S, fill=accent, outline="#202b48", width=2*S)
        d.rounded_rectangle(box((9,9,119,117)), radius=18*S, fill="#263553")
        self.accent = accent
    def poly(self, p, fill, outline=INK, width=2):
        d=ImageDraw.Draw(self.im); q=pts(p); d.polygon(q,fill=fill)
        if outline: d.line(q+[q[0]], fill=outline, width=width*S, joint="curve")
    def rect(self, b, fill, outline=INK, width=2, radius=5):
        ImageDraw.Draw(self.im).rounded_rectangle(box(b),radius=radius*S,fill=fill,outline=outline,width=width*S if outline else 1)
    def ell(self, b, fill, outline=INK, width=2):
        ImageDraw.Draw(self.im).ellipse(box(b),fill=fill,outline=outline,width=width*S if outline else 1)
    def line(self, p, fill=WHITE, width=3):
        ImageDraw.Draw(self.im).line(pts(p),fill=fill,width=width*S,joint="curve")
    def text(self, xy, text, size, fill=INK, outline=None):
        d=ImageDraw.Draw(self.im)
        try: font=ImageFont.truetype("DejaVuSans-Bold.ttf",size*S)
        except OSError: font=ImageFont.load_default(size=size*S)
        d.text((round(xy[0]*S),round(xy[1]*S)),text,font=font,anchor="mm",fill=fill,
               stroke_width=1*S if outline else 0,stroke_fill=outline)
    def star(self,x,y,r,color="#ffe27d"):
        self.poly([(x+math.sin(i*math.pi/4)*r*(1 if i%2==0 else .35),y-math.cos(i*math.pi/4)*r*(1 if i%2==0 else .35)) for i in range(8)],color,None)
    def finish(self): return self.im.resize((128,128),Image.Resampling.LANCZOS)

def draw(category,name,color):
    a=Icon(color)
    if category=="accessibility":
        if name=="assistive_listening":
            a.ell((37,28,76,80),WHITE,color,3); a.ell((49,42,66,61),"#263553",None)
            a.line([(61,57),(61,70),(55,78)],color,5)
            for r in (42,52): a.line([(82,54-r/3),(82+r*.3,54),(82,54+r/3)],color,3)
            a.ell((50,75,61,86),"#f0bd64",INK,2)
        elif name=="captions":
            a.rounded = None
            a.rect((22,28,106,88),WHITE,color,3,11); a.poly([(45,86),(39,101),(62,88)],WHITE,INK,2)
            a.text((64,58),"CC",29,color)
            a.line([(36,72),(47,72)],"#7184a5",2); a.line([(82,72),(94,72)],"#7184a5",2)
        elif name=="color_contrast":
            a.ell((25,25,103,103),"#f4f7ff",color,3); a.poly([(64,27),(64,101),(44,96),(30,83),(25,64),(31,45),(45,32)],"#263553",None)
            a.ell((49,49,79,79),color,None); a.line([(64,27),(64,101)],"#f4f7ff",2)
        elif name=="keyboard_access":
            a.rect((19,37,109,91),"#dbe6f5",color,3,9)
            for y in (48,63,78):
                for x in (29,43,57,71,85): a.rect((x,y,x+9,y+8),"#263553",None,0,2)
            a.rect((37,80,89,87),color,None,0,2); a.poly([(56,28),(45,38),(53,38),(53,51),(61,51),(61,38),(69,38)],WHITE,color,2)
        elif name=="reduced_motion":
            a.ell((40,39,88,87),WHITE,color,3); a.rect((52,50,59,76),color,None,0,2); a.rect((69,50,76,76),color,None,0,2)
            for y in (41,57,73): a.line([(20,y),(32,y)],"#9db0cc",3)
            a.line([(93,38),(108,23)],"#9db0cc",3); a.line([(99,57),(112,57)],"#9db0cc",3)
        elif name=="screen_reader":
            a.ell((47,35,81,69),WHITE,color,3); a.poly([(34,101),(38,78),(49,68),(79,68),(91,78),(95,101)],WHITE,color,3)
            a.line([(36,35),(36,55),(45,67)],color,4); a.line([(92,35),(92,55),(83,67)],color,4)
            a.line([(37,34),(40,23),(48,17)],color,3); a.line([(91,34),(88,23),(80,17)],color,3)
        elif name=="sign_language":
            a.poly([(38,100),(30,79),(32,64),(39,62),(44,73),(45,39),(52,34),(59,39),(60,66),(64,27),(72,25),(77,31),(76,66),(82,37),(90,36),(95,43),(89,73),(94,61),(102,63),(104,73),(95,94),(80,105)],WHITE,color,3)
            a.line([(49,78),(78,78)],"#d7e3f6",2)
        else:
            a.rect((23,26,91,89),"#dce8f8",color,3,8); a.poly([(35,70),(48,56),(59,67),(72,48),(84,70)],"#68d2a4","#426d6a",2)
            a.ell((36,38,47,49),"#ffcf6e",None); a.ell((74,32,106,64),WHITE,color,3); a.text((90,48),"T",21,color)
    elif category=="streaming":
        if name=="clip":
            a.rect((22,30,106,92),"#dce8f8",color,3,8)
            for x in range(31,103,12): a.line([(x,30),(x,37)],color,2); a.line([(x,85),(x,92)],color,2)
            a.poly([(54,45),(54,77),(80,61)],color,INK,2); a.line([(35,101),(93,25)],WHITE,6); a.ell((28,93,42,107),color,INK,2); a.ell((86,19,100,33),color,INK,2)
        elif name=="live":
            a.rect((20,30,108,93),"#dce8f8",color,3,9); a.rect((28,38,100,82),"#263553",None,0,5)
            a.ell((37,49,47,59),"#ff647c",None); a.text((68,64),"LIVE",21,WHITE); a.line([(51,102),(77,102)],color,4)
        elif name=="raid":
            for x,y in ((39,58),(62,48),(84,58)): a.ell((x-9,y-9,x+9,y+9),WHITE,color,2)
            a.poly([(24,98),(28,78),(38,69),(48,71),(54,82),(62,71),(74,71),(80,82),(88,70),(99,72),(106,98)],WHITE,color,3)
            a.line([(26,39),(51,25),(70,25)],color,5); a.poly([(70,18),(85,25),(70,32)],color,None)
        elif name=="schedule":
            a.rect((24,27,104,101),WHITE,color,3,9); a.rect((24,27,104,45),color,None,0,8)
            for x in (43,83): a.line([(x,20),(x,36)],WHITE,4)
            a.ell((47,53,81,87),"#263553",color,2); a.line([(64,58),(64,70),(72,76)],WHITE,3)
        elif name=="stream_chat":
            a.rect((20,28,108,86),WHITE,color,3,12); a.poly([(39,84),(34,101),(58,86)],WHITE,INK,2)
            for x in (43,58,73): a.ell((x,52,x+9,61),color,None)
        elif name=="subscriber":
            a.ell((35,30,74,69),WHITE,color,3); a.poly([(23,103),(29,77),(40,67),(68,67),(81,78),(86,103)],WHITE,color,3)
            a.ell((73,62,107,96),"#263553",color,3); a.star(90,79,12,"#ffd56d")
        elif name=="viewer_count":
            a.poly([(18,63),(31,45),(48,38),(64,35),(80,38),(97,45),(110,63),(97,81),(80,88),(64,91),(48,88),(31,81)],WHITE,color,3)
            a.ell((49,48,79,78),"#263553",color,2); a.ell((58,57,70,69),color,None)
            a.ell((31,85,49,103),"#dce8f8",color,2); a.ell((48,90,64,106),"#dce8f8",color,2)
        else:
            a.rect((22,30,106,94),"#dce8f8",color,3,8); a.rect((31,40,97,82),"#263553",None,0,4)
            a.ell((51,53,77,79),"#99a9c5",None); a.line([(58,66),(70,66)],"#263553",3); a.line([(64,59),(64,73)],"#263553",3)
            a.line([(47,102),(81,102)],color,4); a.line([(64,94),(64,101)],color,3)
    elif category=="developer_workflow":
        if name=="deploy":
            a.poly([(64,18),(82,38),(87,65),(75,76),(53,76),(41,65),(46,38)],WHITE,color,3)
            a.ell((55,39,73,57),"#263553",color,2); a.poly([(52,72),(39,92),(58,84)],color,INK,2); a.poly([(76,72),(89,92),(70,84)],color,INK,2)
            a.line([(64,88),(64,105)],WHITE,4); a.poly([(55,98),(64,110),(73,98)],WHITE,None)
        elif name=="environment":
            a.rect((30,24,98,105),"#dce8f8",color,3,9)
            for i,y in enumerate((40,64,88)):
                a.ell((40,y-7,54,y+7),color,None); a.line([(64,y),(86,y)],"#7689a8",3)
                a.rect((79,y-4,89,y+4),WHITE,color,1,2)
            a.line([(38,112),(90,112)],WHITE,3)
        elif name=="feature_flag":
            a.line([(34,106),(34,24)],WHITE,5); a.poly([(38,27),(99,27),(89,49),(99,71),(38,71)],WHITE,color,3)
            a.ell((57,36,73,52),color,None); a.line([(46,89),(96,89)],"#8395b2",4); a.ell((58,80,76,98),"#263553",color,3)
        elif name=="incident":
            a.poly([(64,18),(110,99),(18,99)],WHITE,color,3); a.line([(64,44),(64,68)],color,6); a.ell((60,79,68,87),color,None)
            a.line([(28,29),(37,38)],"#ffd56d",3); a.line([(100,30),(91,39)],"#ffd56d",3)
        elif name=="pipeline":
            a.line([(36,38),(64,64),(92,38)],"#a7bad5",5); a.line([(64,64),(64,94)],"#a7bad5",5)
            for x,y in ((36,38),(92,38),(64,64),(64,94)):
                a.ell((x-12,y-12,x+12,y+12),WHITE,color,3)
            a.ell((57,87,71,101),"#263553",None); a.line([(60,94),(64,98),(70,89)],"#6fe1a2",3)
        elif name=="pull_request":
            a.line([(37,31),(37,94)],color,5); a.line([(37,48),(82,48),(82,91)],"#a7bad5",5)
            a.ell((27,22,47,42),WHITE,color,3); a.ell((72,38,92,58),WHITE,color,3); a.ell((72,82,92,102),WHITE,color,3)
            a.poly([(62,38),(75,48),(62,58)],color,None)
        elif name=="release":
            a.poly([(24,42),(64,22),(104,42),(64,62)],WHITE,color,3); a.poly([(24,42),(64,62),(64,105),(24,84)],"#dce8f8",color,3); a.poly([(104,42),(64,62),(64,105),(104,84)],color,INK,3)
            a.ell((79,50,88,59),"#263553",None)
        else:
            a.ell((29,29,99,99),"#dce8f8",color,3)
            a.poly([(83,42),(101,44),(101,62)],color,None)
            a.line([(89,48),(99,57),(101,69),(96,81),(84,89),(69,91),(54,86)],color,5)
            a.poly([(53,76),(39,86),(54,94)],color,None)
            a.line([(64,43),(64,64),(78,71)],"#263553",4)
    else:
        if name=="consent":
            a.rect((29,21,99,106),WHITE,color,3,8); a.line([(43,40),(84,40)],"#8597b3",3); a.line([(43,53),(69,53)],"#8597b3",3)
            a.ell((52,62,86,96),color,INK,2); a.line([(59,79),(67,87),(80,71)],WHITE,4)
        elif name=="data_export":
            for y in (75,63,51):
                a.ell((29,y,96,y+23),"#dce8f8",color,3); a.rect((29,y+11,96,y+17),"#dce8f8",None,0,1)
            a.line([(64,66),(64,31)],color,6); a.poly([(49,44),(64,28),(79,44)],color,None)
        elif name=="data_retention":
            a.rect((22,30,88,96),WHITE,color,3,8); a.rect((22,30,88,47),color,None,0,7)
            for x in (39,71): a.line([(x,23),(x,38)],WHITE,4)
            a.ell((66,65,108,107),"#263553",color,3); a.line([(87,73),(87,86),(97,92)],WHITE,3)
        elif name=="delete_data":
            a.rect((32,39,92,101),"#dce8f8",color,3,6); a.rect((27,29,97,41),color,INK,2,4)
            a.line([(48,51),(48,89)],"#7184a5",3); a.line([(64,51),(64,89)],"#7184a5",3); a.line([(80,51),(80,89)],"#7184a5",3)
            a.line([(48,21),(80,21)],WHITE,4)
        elif name=="opt_out":
            a.rect((22,45,106,83),"#344563",WHITE,3,19); a.ell((28,49,64,79),"#dce8f8",color,3)
            a.line([(75,61),(94,61)],"#95a7c3",4); a.line([(85,52),(85,70)],"#95a7c3",4)
            a.text((64,103),"OFF",14,WHITE)
        elif name=="private":
            a.rect((26,30,101,83),WHITE,color,3,11); a.poly([(45,82),(40,98),(62,83)],WHITE,INK,2)
            a.rect((47,58,82,87),color,INK,2,5); a.line([(53,58),(53,48),(58,39),(71,39),(77,48),(77,58)],color,4)
            a.ell((61,67,68,74),WHITE,None); a.line([(64,73),(64,80)],WHITE,3)
        elif name=="pseudonymize":
            a.ell((42,24,86,68),WHITE,color,3); a.poly([(25,104),(30,78),(45,67),(82,67),(98,78),(103,104)],WHITE,color,3)
            a.rect((41,48,88,74),"#263553",None,0,7); a.ell((52,57,61,66),color,None); a.ell((68,57,77,66),color,None)
            a.line([(56,89),(72,89)],"#263553",3)
        else:
            a.rect((27,28,67,103),"#dce8f8",color,3,7); a.line([(49,63),(62,63)],color,3)
            a.rect((61,55,98,86),color,INK,2,5); a.line([(71,55),(71,46),(78,38),(88,38),(95,46),(95,55)],WHITE,4)
            a.ell((77,65,84,72),WHITE,None); a.line([(81,72),(81,79)],WHITE,3)
    return a.finish()

def main():
    total=0
    for category, items in GROUPS.items():
        folder=ROOT/category; folder.mkdir(parents=True,exist_ok=True)
        for name,color in items.items():
            draw(category,name,color).save(folder/(name+".png"),optimize=True)
            total+=1
    print(f"Generated {total} original PNG icons across {len(GROUPS)} collections")

if __name__=="__main__": main()
