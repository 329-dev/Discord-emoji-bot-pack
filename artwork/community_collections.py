#!/usr/bin/env python3
"""Draw original Discord community, event, feedback and bot icons."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
S = 3
INK = "#17243b"
WHITE = "#f4f7ff"
PALE = "#c8d7f0"
GROUPS = {
    "onboarding": {
        "welcome": "#ffb45f", "intro": "#70c8ff", "server_rules": "#a98cff", "role_picker": "#62d8bd",
        "verification": "#f3cf62", "first_steps": "#ff8b89", "approved": "#75dc9e", "orientation": "#d88dff",
    },
    "community_events": {
        "calendar": "#70c8ff", "rsvp_yes": "#75dc9e", "rsvp_no": "#ff858b", "maybe": "#f3cf62",
        "reminder": "#ffb45f", "speaker": "#d88dff", "attendee": "#62d8bd", "waitlist": "#a98cff",
    },
    "feedback": {
        "suggestion": "#f3cf62", "bug_report": "#ff858b", "feature_request": "#70c8ff", "vote": "#d88dff",
        "upvote": "#75dc9e", "downvote": "#ff9b80", "under_review": "#62d8bd", "resolved": "#77d9bd",
    },
    "bot_interactions": {
        "slash_command": "#70c8ff", "command_success": "#75dc9e", "command_error": "#ff858b", "cooldown": "#f3cf62",
        "bot_online": "#62d8bd", "bot_offline": "#a4b4d1", "permission_needed": "#ffb45f", "integration_linked": "#d88dff",
    },
}

def b(v): return tuple(round(x*S) for x in v)
def p(v): return [(round(x*S), round(y*S)) for x,y in v]

class Icon:
    def __init__(self, accent):
        self.im = Image.new("RGBA", (128*S,128*S), (0,0,0,0))
        d=ImageDraw.Draw(self.im)
        d.rounded_rectangle(b((4,4,124,124)),radius=23*S,fill="#131d34",outline="#344563",width=2*S)
        d.rounded_rectangle(b((7,7,121,119)),radius=20*S,fill=accent,outline="#202b48",width=2*S)
        d.rounded_rectangle(b((9,9,119,117)),radius=18*S,fill="#263553")
        self.a=accent
    def rect(self,box,fill=WHITE,outline=INK,w=3,r=7):
        ImageDraw.Draw(self.im).rounded_rectangle(b(box),radius=r*S,fill=fill,outline=outline,width=w*S if outline else 1)
    def ell(self,box,fill=WHITE,outline=INK,w=3):
        ImageDraw.Draw(self.im).ellipse(b(box),fill=fill,outline=outline,width=w*S if outline else 1)
    def poly(self,points,fill=WHITE,outline=INK,w=3):
        q=p(points); d=ImageDraw.Draw(self.im); d.polygon(q,fill=fill)
        if outline: d.line(q+[q[0]],fill=outline,width=w*S,joint="curve")
    def line(self,points,fill=WHITE,w=4): ImageDraw.Draw(self.im).line(p(points),fill=fill,width=w*S,joint="curve")
    def text(self,xy,t,size=24,fill=INK):
        try: f=ImageFont.truetype("DejaVuSans-Bold.ttf",size*S)
        except OSError: f=ImageFont.load_default(size=size*S)
        ImageDraw.Draw(self.im).text((xy[0]*S,xy[1]*S),t,font=f,anchor="mm",fill=fill)
    def star(self,x,y,r):
        self.poly([(x+math.sin(i*math.pi/4)*r*(1 if i%2==0 else .38),y-math.cos(i*math.pi/4)*r*(1 if i%2==0 else .38)) for i in range(8)],"#ffe27d",None)
    def done(self): return self.im.resize((128,128),Image.Resampling.LANCZOS)

def draw(group,name,color):
    a=Icon(color)
    if group=="onboarding":
        if name=="welcome":
            a.ell((35,23,71,59)); a.poly([(22,101),(27,78),(42,64),(64,64),(80,78),(84,101)])
            a.star(88,42,18); a.line([(81,82),(94,82),(94,94),(106,94)],color,4)
        elif name=="intro":
            a.ell((27,31,67,71)); a.poly([(18,102),(23,80),(38,70),(57,70),(73,84),(76,102)])
            a.rect((67,52,108,88),WHITE,color,2,7); a.poly([(78,86),(74,98),(89,86)],WHITE,INK,2); a.line([(78,63),(96,63)],color,3); a.line([(78,75),(91,75)],color,3)
        elif name=="server_rules":
            a.rect((29,21,99,106),WHITE,color,3,8); a.poly([(76,21),(99,43),(76,43)],"#dce8f8",color,2)
            for y in (54,69,84): a.ell((40,y-4,48,y+4),color,None); a.line([(56,y),(87,y)],"#8192ae",3)
        elif name=="role_picker":
            for x,y,c in ((40,42,"#ffcf6e"),(64,34,"#72caff"),(87,42,"#ef91c7")):
                a.ell((x-11,y-11,x+11,y+11),c,INK,2); a.poly([(x-20,y+28),(x-16,y+11),(x,y+3),(x+16,y+11),(x+20,y+28)],c,INK,2)
            a.ell((82,74,108,100),"#263553",color,3); a.line([(88,87),(94,93),(103,81)],WHITE,4)
        elif name=="verification":
            a.poly([(64,19),(99,32),(96,68),(83,88),(64,105),(45,88),(32,68),(29,32)],WHITE,color,3)
            a.line([(46,61),(59,74),(83,48)],color,6)
        elif name=="first_steps":
            a.line([(31,96),(31,39),(57,61),(83,39),(83,96)],color,5); a.poly([(77,84),(95,84),(95,102)],WHITE,color,3)
            a.star(96,34,13)
        elif name=="approved":
            a.ell((25,24,103,102),WHITE,color,3); a.line([(42,64),(57,79),(87,47)],color,8)
        else:
            a.rect((25,29,103,101),WHITE,color,3,9); a.line([(64,34),(64,82)],color,5); a.poly([(48,66),(64,84),(80,66)],color,None); a.line([(43,93),(85,93)],color,4)
    elif group=="community_events":
        if name=="calendar":
            a.rect((25,28,103,103),WHITE,color,3,9); a.rect((25,28,103,49),color,None,0,8)
            a.line([(43,20),(43,38)],WHITE,4); a.line([(85,20),(85,38)],WHITE,4)
            for x,y in ((43,64),(64,64),(85,64),(43,84),(64,84),(85,84)): a.ell((x-4,y-4,x+4,y+4),color,None)
        elif name in ("rsvp_yes","rsvp_no","maybe"):
            a.rect((25,28,103,101),WHITE,color,3,10); a.rect((25,28,103,49),color,None,0,8)
            a.line([(43,21),(43,37)],WHITE,4); a.line([(85,21),(85,37)],WHITE,4)
            if name=="rsvp_yes": a.line([(42,71),(57,84),(85,58)],color,7)
            elif name=="rsvp_no": a.line([(48,61),(80,89)],color,7); a.line([(80,61),(48,89)],color,7)
            else: a.text((64,75),"?",39,color)
        elif name=="reminder":
            a.poly([(39,82),(43,52),(52,38),(76,38),(85,52),(89,82),(99,90),(29,90)],WHITE,color,3)
            a.ell((55,91,73,109),color,INK,2); a.line([(51,28),(51,19)],color,4); a.line([(77,28),(77,19)],color,4)
        elif name=="speaker":
            a.ell((47,23,81,57),WHITE,color,3); a.poly([(31,101),(35,77),(47,62),(81,62),(94,77),(98,101)],WHITE,color,3)
            a.rect((56,70,72,89),color,None,0,4); a.line([(64,90),(64,105)],color,4); a.line([(48,105),(80,105)],color,4)
        elif name=="attendee":
            for x,y in ((45,48),(82,48),(64,34)): a.ell((x-10,y-10,x+10,y+10),WHITE,color,2)
            a.poly([(19,98),(23,78),(35,65),(53,65),(61,79),(69,65),(91,65),(104,79),(108,98)],WHITE,color,3)
        else:
            a.rect((34,23,94,105),WHITE,color,3,8)
            for y in (42,62,82): a.line([(48,y),(80,y)],color,5)
            a.ell((76,76,108,108),"#263553",color,3); a.text((92,91),"+",25,WHITE)
    elif group=="feedback":
        if name in ("upvote","downvote"):
            a.poly([(64,21),(98,57),(79,57),(79,103),(49,103),(49,57),(30,57)],WHITE,color,3)
            if name=="downvote": a.im=a.im.rotate(180,center=(64*S,64*S))
        elif name=="vote":
            a.rect((27,24,101,103),WHITE,color,3,8); a.ell((39,39,52,52),color,None); a.line([(61,46),(87,46)],"#8192ae",3); a.ell((39,62,52,75),color,None); a.line([(61,69),(87,69)],"#8192ae",3); a.ell((39,85,52,98),color,None); a.line([(61,92),(87,92)],"#8192ae",3)
        elif name=="bug_report":
            a.ell((45,39,83,77),WHITE,color,3); a.rect((47,57,81,92),WHITE,color,3,10)
            a.line([(40,55),(28,44)],color,4); a.line([(88,55),(100,44)],color,4); a.line([(43,71),(27,71)],color,4); a.line([(85,71),(101,71)],color,4); a.line([(51,37),(43,26)],color,4); a.line([(77,37),(85,26)],color,4)
            a.ell((57,51,63,57),color,None); a.ell((67,51,73,57),color,None)
        elif name=="suggestion":
            a.ell((25,23,101,91),WHITE,color,3); a.poly([(42,86),(37,104),(61,89)],WHITE,INK,2)
            a.line([(64,40),(64,67)],color,6); a.ell((60,75,68,83),color,None)
        elif name=="feature_request":
            a.rect((25,32,103,95),WHITE,color,3,9); a.line([(39,48),(89,48)],"#8192ae",3); a.line([(39,61),(75,61)],"#8192ae",3)
            a.ell((67,66,106,105),"#263553",color,3); a.line([(86,75),(86,96)],WHITE,4); a.line([(76,85),(96,85)],WHITE,4)
        elif name=="under_review":
            a.rect((26,27,79,98),WHITE,color,3,7); a.line([(38,44),(68,44)],"#8192ae",3); a.line([(38,56),(65,56)],"#8192ae",3); a.line([(38,68),(60,68)],"#8192ae",3)
            a.ell((64,59,105,100),"#263553",color,3); a.ell((75,70,91,86),None,WHITE,3); a.line([(89,87),(101,99)],WHITE,4)
        else:
            a.ell((25,24,103,102),WHITE,color,3); a.line([(42,65),(58,81),(87,47)],color,7)
    else:
        if name=="slash_command":
            a.rect((24,26,104,101),"#dce8f8",color,3,9); a.text((64,62),"/",57,color); a.line([(44,85),(84,85)],"#8294af",3)
        elif name in ("command_success","command_error"):
            a.ell((25,24,103,102),WHITE,color,3)
            if name=="command_success": a.line([(42,64),(57,79),(87,47)],color,7)
            else: a.line([(45,45),(83,83)],color,7); a.line([(83,45),(45,83)],color,7)
        elif name=="cooldown":
            a.ell((24,23,104,103),WHITE,color,3); a.line([(64,64),(64,39)],color,6); a.line([(64,64),(84,74)],color,6); a.line([(42,19),(48,29)],WHITE,4); a.line([(86,19),(80,29)],WHITE,4)
        elif name in ("bot_online","bot_offline"):
            a.rect((32,40,96,91),WHITE,color,3,12); a.line([(64,40),(64,28)],color,4); a.ell((59,20,69,30),color,None)
            a.ell((45,55,57,67),color,None); a.ell((71,55,83,67),color,None); a.line([(49,78),(79,78)],color,4)
            a.ell((79,76,107,104),"#263553",color,3)
            if name=="bot_online": a.line([(86,90),(92,96),(101,84)],WHITE,4)
            else: a.line([(86,84),(100,98)],WHITE,4); a.line([(100,84),(86,98)],WHITE,4)
        elif name=="permission_needed":
            a.rect((27,50,73,101),"#dce8f8",color,3,6); a.rect((63,58,103,91),color,INK,2,5); a.line([(72,58),(72,49),(80,40),(91,40),(98,49),(98,58)],WHITE,4); a.ell((79,68,86,75),WHITE,None); a.line([(82,75),(82,82)],WHITE,3)
        else:
            a.ell((20,42,60,82),WHITE,color,3); a.ell((68,42,108,82),WHITE,color,3); a.line([(49,50),(79,50)],color,4); a.line([(79,74),(49,74)],color,4); a.poly([(75,44),(88,50),(75,56)],color,None); a.poly([(53,68),(40,74),(53,80)],color,None)
    return a.done()

def main():
    count=0
    for group,items in GROUPS.items():
        folder=ROOT/group; folder.mkdir(parents=True,exist_ok=True)
        for name,color in items.items():
            draw(group,name,color).save(folder/(name+".png"),optimize=True); count+=1
    print(f"Generated {count} original PNG icons across {len(GROUPS)} collections")

if __name__=="__main__": main()
