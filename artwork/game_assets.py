#!/usr/bin/env python3
"""Draw original game, pet, farming, chest and combat emoji and animations."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageChops

ROOT = Path(__file__).resolve().parents[1]
S = 3
SIZE = 128
L = Image.Resampling.LANCZOS
INK = '#18243b'
WHITE = '#f5f8ff'

# Each icon has its own color. State variants use nearby shades so that
# related artwork remains recognizable.
COLORS={
 'board_games':dict(cross='#a55ae1',circle='#20c997',disc_red='#e44b49',disc_yellow='#e8bd28',
     empty='#647bb7',revealed='#97a8c0',bomb='#7959c9',flag='#e34d9b',
     number_1='#328bdf',number_2='#49ad65',number_3='#e65d43',number_4='#8d54de',
     number_5='#b06b39',number_6='#19a9ac',number_7='#59677f',number_8='#a681ba'),
 'slots':dict(cherry='#e64160',lemon='#e7c52b',bell='#e59a32',seven='#bd3f78',bar='#7951ba',diamond='#20aedd'),
 'hand_games':dict(rock='#6c84a8',paper='#a4cfe4',scissors='#e75380',heads='#dfa32e',tails='#d87833'),
 'virtual_pets':dict(egg='#8661d5',cracked_egg='#b66add',hungry='#e59236',sleeping='#517fdb',
     happy='#e96083',adult='#39b58c'),
 'farming':dict(soil='#9a6241',seed='#d7a23e',sprout='#55b951',mature='#1caa83',dry='#c29b55'),
 'vitals':dict(heart_full='#e63c62',heart_half='#ec8644',heart_empty='#985c92',
     mana_full='#329eea',mana_half='#26adac',mana_empty='#7974a9'),
 'hangman':dict(stage_0='#7287a5',stage_1='#708cc5',stage_2='#7c72d2',stage_3='#a266ca',
     stage_4='#cb669f',stage_5='#dc796a',stage_6='#e59447'),
 'chests':{}
}
for rarity,closed,opened in [
 ('common','#788da8','#91a9c2'),('uncommon','#38a366','#62c484'),
 ('rare','#347ce0','#55a6ed'),('epic','#9250d8','#b977ed'),
 ('legendary','#d59725','#efbb48'),('mythic','#d44791','#ef78ae')]:
 COLORS['chests'][rarity+'_closed']=closed
 COLORS['chests'][rarity+'_open']=opened

def tint(image,color):
    import colorsys
    target=tuple(int(color[i:i+2],16)/255 for i in (1,3,5))
    hue,ts,_=colorsys.rgb_to_hsv(*target)
    out=Image.new('RGBA',image.size)
    pixels=[]
    for r,g,b,alpha in image.convert('RGBA').getdata():
        if alpha==0:
            pixels.append((r,g,b,alpha)); continue
        r0,g0,b0=r/255,g/255,b/255
        h,s,v=colorsys.rgb_to_hsv(r0,g0,b0)
        # Keep outlines and the dark tile intact. Tint the illuminated artwork.
        weight=max(0,min(1,(v-.34)/.16))
        if not weight:
            pixels.append((r,g,b,alpha)); continue
        sat=max(.38, min(.90,ts*.55+s*.45))
        sat*=max(.20,1-max(0,v-.82)*3.1)
        nr,ng,nb=colorsys.hsv_to_rgb(hue,sat,v)
        pixels.append((round(r+(nr*255-r)*weight),round(g+(ng*255-g)*weight),
                       round(b+(nb*255-b)*weight),alpha))
    out.putdata(pixels)
    return out


def rgb(c):
    if isinstance(c, tuple): return c
    c=c.lstrip('#')
    return tuple(int(c[i:i+2],16) for i in (0,2,4))

def blend(a,b,t):
    return tuple(round(x+(y-x)*t) for x,y in zip(rgb(a)[:3],rgb(b)[:3]))

def cubic(a,b,c,d,n=18):
    return [tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in range(2))
            for t in (j/n for j in range(n+1))]

def heart_points(x,y,w,h):
    return (cubic((x+w/2,y+h*.94),(x-w*.12,y+h*.53),(x-w*.06,y+h*.04),(x+w*.25,y+h*.04))
          + cubic((x+w*.25,y+h*.04),(x+w*.39,y+h*.04),(x+w*.48,y+h*.14),(x+w/2,y+h*.23))
          + cubic((x+w/2,y+h*.23),(x+w*.61,y-h*.09),(x+w*.98,y-h*.03),(x+w*.99,y+h*.29))
          + cubic((x+w*.99,y+h*.29),(x+w*1.04,y+h*.55),(x+w*.75,y+h*.81),(x+w/2,y+h*.94)))

class Art:
    def __init__(self):
        self.im=Image.new('RGBA',(SIZE*S,SIZE*S))
    def pts(self,p): return [(round(x*S),round(y*S)) for x,y in p]
    def box(self,b): return tuple(round(v*S) for v in b)
    def shape(self,kind,coords,top,bottom=None,outline=None,width=2,radius=0):
        mask=Image.new('L',self.im.size)
        d=ImageDraw.Draw(mask)
        if kind=='poly': d.polygon(self.pts(coords),fill=255)
        elif kind=='ellipse': d.ellipse(self.box(coords),fill=255)
        else: d.rounded_rectangle(self.box(coords),radius=round(radius*S),fill=255)
        layer=Image.new('RGBA',self.im.size)
        ld=ImageDraw.Draw(layer)
        if bottom:
            bounds=mask.getbbox()
            if bounds:
                for y in range(bounds[1],bounds[3]):
                    t=(y-bounds[1])/max(1,bounds[3]-bounds[1]-1)
                    ld.line((bounds[0],y,bounds[2],y),fill=blend(top,bottom,t)+(255,))
        else: ld.rectangle((0,0,SIZE*S,SIZE*S),fill=rgb(top)+(255,))
        layer.putalpha(mask)
        self.im=Image.alpha_composite(self.im,layer)
        if outline:
            d=ImageDraw.Draw(self.im)
            if kind=='poly':
                p=self.pts(coords); d.line(p+[p[0]],fill=outline,width=round(width*S),joint='curve')
            elif kind=='ellipse': d.ellipse(self.box(coords),outline=outline,width=round(width*S))
            else: d.rounded_rectangle(self.box(coords),radius=round(radius*S),outline=outline,width=round(width*S))
    def poly(self,p,a,b=None,o=None,w=2): self.shape('poly',p,a,b,o,w)
    def ell(self,b,a,c=None,o=None,w=2): self.shape('ellipse',b,a,c,o,w)
    def rect(self,b,a,c=None,o=None,w=2,r=8): self.shape('rect',b,a,c,o,w,r)
    def line(self,p,c,w=3):
        d=ImageDraw.Draw(self.im); d.line(self.pts(p),fill=c,width=round(w*S),joint='curve')
    def text(self,xy,t,size,c,stroke=None):
        d=ImageDraw.Draw(self.im)
        try: f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',size*S)
        except OSError:
            try: f=ImageFont.truetype('DejaVuSans-Bold.ttf',size*S)
            except OSError: f=ImageFont.load_default(size=size*S)
        d.text((xy[0]*S,xy[1]*S),t,font=f,anchor='mm',fill=c,stroke_width=S if stroke else 0,stroke_fill=stroke)
    def star(self,x,y,r,c='#ffe280'):
        self.poly([(x+math.sin(i*math.pi/4)*r*(1 if i%2==0 else .30),
                    y-math.cos(i*math.pi/4)*r*(1 if i%2==0 else .30)) for i in range(8)],c)
    def plate(self,accent='#5064a2'):
        self.rect((4,4,124,124),'#25324f','#131b30','#344563',2,23)
        self.rect((7,7,121,119),accent,'#202b48',None,r=20)
        self.rect((9,9,119,117),'#263553','#19243d',None,r=18)
    def finish(self): return self.im.resize((SIZE,SIZE),L)

def tile(kind):
    a=Art()
    if kind=='empty':
        a.rect((14,14,114,114),'#4a6081','#263752','#7186aa',3,17)
        a.rect((24,24,104,104),'#1c2a42','#24344e','#172239',2,11)
    elif kind=='revealed':
        a.rect((14,14,114,114),'#a6b9d1','#7185a4','#c7d8ed',3,17)
        a.rect((23,23,105,105),'#7188a5','#607694',None,r=12)
    return a

def board(name):
    if name in ('empty','revealed'): return tile(name).finish()
    a=Art(); a.plate()
    if name=='cross':
        for p,q in [((36,36),(92,92)),((92,36),(36,92))]:
            a.line([(p[0],p[1]+4),(q[0],q[1]+4)],'#121d34',20)
            a.line([p,q],'#ee596c',16); a.line([(p[0],p[1]-3),(q[0],q[1]-3)],'#ff9ca2',3)
    elif name=='circle':
        a.ell((27,27,101,101),'#59e8c1','#159978','#123f49',3)
        a.ell((43,43,85,85),'#273653','#1b2944','#198b79',2)
        a.line([(40,39),(48,34),(59,32)],'#a5ffe6',3)
    elif name.startswith('disc_'):
        top,bot=('#ff9a83','#cb394b') if name.endswith('red') else ('#ffe687','#e59a24')
        a.ell((22,27,106,109),'#762c42' if name.endswith('red') else '#93531b',o=INK,w=3)
        a.ell((22,20,106,103),top,bot,INK,3)
        a.ell((34,32,94,92),top,bot,'#ffffff',1)
        a.line([(43,40),(54,35),(65,34)],'#fff0d6',3)
    elif name=='bomb':
        a.line([(75,39),(87,26),(98,30)],'#c19061',6)
        a.star(101,26,10,'#ffc252')
        a.rect((54,32,76,48),'#778ca7','#40516c',INK,2,4)
        a.ell((28,42,99,112),'#6b819d','#202d48',INK,3)
        a.ell((39,51,59,61),'#aec7dd')
    elif name=='flag':
        a.line([(43,104),(43,25)],'#c7d6e8',5)
        a.poly([(45,26),(92,35),(77,51),(93,65),(45,56)],'#ff7b78','#c33d59',INK,2)
        a.ell((29,99,58,108),'#9eafc6','#566d89',INK,2)
    elif name.startswith('number_'):
        a=tile('revealed')
        colors=['#2672eb','#1b9b65','#e65149','#6745cb','#a64a35','#078e9b','#30384c','#69758a']
        n=int(name[-1]); a.text((64,64),str(n),57,colors[n-1])
    return a.finish()

def slot(name):
    a=Art(); a.plate('#724d9e')
    if name=='cherry':
        a.line([(48,66),(54,40),(72,22),(82,50),(88,72)],'#69c184',5)
        a.poly([(70,25),(91,21),(100,31),(80,38)],'#a4e992','#3f9f68',INK,2)
        for x,y in [(47,78),(83,83)]:
            a.ell((x-20,y-20,x+20,y+20),'#ff8197','#bc234b',INK,2)
            a.ell((x-11,y-13,x-2,y-7),'#ffd0d5')
    elif name=='lemon':
        a.poly([(20,72),(26,60),(37,46),(55,37),(77,36),(97,46),(108,59),(103,78),(87,94),(65,101),(42,96),(27,86)],'#fff48a','#e8a82d',INK,3)
        a.line([(39,57),(50,49),(64,45)],'#fffcc1',4)
        a.poly([(77,36),(83,22),(105,22),(95,35)],'#a6e389','#39985b',INK,2)
    elif name=='bell':
        a.ell((52,91,76,111),'#ffe481','#bc7820',INK,2)
        a.ell((55,19,73,36),'#ffe889','#c17a21',INK,2)
        a.poly([(30,83),(37,67),(40,47),(49,34),(64,30),(79,34),(88,47),(91,67),(99,83),(104,91),(24,91)],'#fff5a2','#e9a323',INK,3)
        a.line([(45,63),(48,48),(54,42)],'#fffbd3',4)
        a.line([(29,87),(99,87)],'#b77820',3)
    elif name=='seven':
        a.text((64,65),'7',83,'#ff5773','#ffbd5b')
        a.star(95,29,8)
    elif name=='bar':
        a.rect((19,43,109,88),'#586785','#1a263e','#f3c768',3,7)
        a.text((64,65),'BAR',26,'#ffe7a0')
    elif name=='diamond':
        a.poly([(20,50),(37,30),(90,30),(108,50),(64,105)],'#3dd6fb','#3473d8',INK,3)
        a.poly([(20,50),(37,30),(50,50)],'#a6f6ff','#55d5f7',INK,1)
        a.poly([(50,50),(64,30),(78,50)],'#c7faff','#69d9ff',INK,1)
        a.poly([(78,50),(90,30),(108,50)],'#7fe6ff','#2199e2',INK,1)
        a.poly([(50,50),(78,50),(64,105)],'#73e7ff','#2672d5',INK,1)
        a.star(97,26,7,WHITE)
    return a.finish()

def hand(name):
    a=Art(); a.plate('#477b83')
    if name=='rock':
        a.poly([(23,77),(29,48),(48,31),(73,27),(97,42),(108,74),(97,96),(62,104),(34,95)],'#c4d2e3','#667d9d',INK,3)
        a.poly([(29,48),(48,31),(73,27),(65,51),(43,63)],'#e5eff8','#a6b8ce',INK,1)
        a.line([(65,51),(83,65),(97,42)],'#576b89',2)
        a.line([(43,63),(52,82),(34,95)],'#576b89',2)
    elif name=='paper':
        a.poly([(33,20),(81,20),(99,39),(99,106),(33,106)],'#ffffff','#a6c7df',INK,3)
        a.poly([(81,20),(81,40),(99,40)],'#a4d5ef','#6e9fc0',INK,2)
        for y in (54,66,78,90): a.line([(44,y),(86,y)],'#668fac',2)
    elif name=='scissors':
        a.poly([(42,73),(75,26),(83,19),(78,46),(58,82)],'#e4f4ff','#829cb7',INK,2)
        a.poly([(69,78),(46,33),(40,24),(42,49),(55,85)],'#e4f4ff','#829cb7',INK,2)
        for x in (24,65):
            a.ell((x,73,x+36,108),'#ff9997','#db4d62',INK,2)
            a.ell((x+9,82,x+27,99),'#263553','#19243d',INK,1)
        a.ell((52,60,67,75),'#fce397','#cd9336',INK,2)
    elif name in ('heads','tails'):
        a.ell((23,25,105,109),'#a66c20','#754619',INK,3)
        a.ell((23,18,105,102),'#fff0a1','#e9a42b',INK,3)
        a.ell((32,27,96,93),'#ffe584','#edaf3a','#b87924',2)
        if name=='heads':
            a.ell((51,37,77,64),'#fff1ad','#d89930','#ae7422',2)
            a.poly([(42,79),(48,64),(59,60),(69,60),(81,66),(87,79)],'#fff1ad','#dc9a2c','#ae7422',2)
        else:
            a.star(64,59,22,'#fff0a1'); a.ell((59,54,69,64),'#d9982a')
    return a.finish()

def egg(crack=0):
    a=Art(); a.plate('#7063a0')
    p=cubic((64,19),(45,19),(31,48),(30,70))+cubic((30,70),(26,111),(102,111),(98,70))+cubic((98,70),(97,48),(83,19),(64,19))
    a.poly(p,'#e1d8ff','#9875db',INK,3)
    a.ell((39,46,49,57),'#f3edff')
    for x,y,r in [(72,39,4),(81,64,5),(48,77,4),(69,88,5)]: a.ell((x-r,y-r,x+r,y+r),'#a181e4','#7853b8')
    if crack>0:
        a.line([(32,69),(45,63),(52,73),(64,58),(75,69),(86,57),(97,65)],'#584281',3)
    return a

def pet(name,t=0):
    if name=='egg': return egg().finish()
    if name=='cracked_egg': return egg(1).finish()
    a=Art(); a.plate('#548c87')
    a.ell((30,95,98,108),'#14243a')
    a.poly([(34,55),(34,28),(53,44),(72,42),(94,28),(93,59)],'#ffd79b','#d68b55',INK,3)
    a.ell((30,39,98,103),'#ffdd9e','#e79b61',INK,3)
    a.ell((40,68,88,99),'#fff0c8','#f7c68e',None)
    if name=='sleeping':
        a.line([(43,63),(49,67),(55,63)],INK,3); a.line([(72,63),(78,67),(84,63)],INK,3)
        a.text((100,30),'Z',17,'#b7d9ff')
    else:
        for x in (49,79):
            a.ell((x-5,56,x+5,68),INK); a.ell((x-2,57,x+1,60),WHITE)
        a.line([(58,72),(64,76),(70,72)],'#99515a',2)
    if name=='hungry':
        a.ell((45,83,83,108),'#91d9ef','#4d97b9',INK,2)
        a.ell((50,85,78,93),'#a86438','#72452e',None)
    elif name=='happy':
        a.ell((36,70,46,76),'#f79588'); a.ell((82,70,92,76),'#f79588')
        a.star(104,43,8)
    elif name=='adult':
        a.star(64,41,9); a.star(105,60,7)
    return a.finish()

def plant(stage):
    a=Art(); a.plate('#58846b')
    a.ell((20,87,108,109),'#613e32','#382c2a',INK,2)
    a.ell((22,82,106,101),'#a7754a','#684431',INK,2)
    for x,y in [(34,92),(48,87),(78,94),(92,88)]: a.ell((x,y,x+4,y+3),'#d29c68')
    if stage=='seed':
        a.ell((52,68,77,91),'#f5cb73','#b77935',INK,2)
        a.line([(60,73),(67,86)],'#98642e',2)
    elif stage in ('sprout','mature','dry'):
        dry=stage=='dry'; mature=stage!='sprout'
        top=35 if mature else 61
        stem='#aa8247' if dry else '#65b665'
        leaf1,leaf2=('#e2bd65','#98713c') if dry else ('#a8ec76','#3d9d53')
        a.line([(64,88),(63,top)],stem,5)
        a.poly(cubic((63,72),(45,75),(34,61),(32,51))+cubic((32,51),(52,48),(63,55),(63,72)),leaf1,leaf2,INK,2)
        a.poly(cubic((64,65),(67,48),(83,46),(96,45))+cubic((96,45),(93,61),(78,69),(64,65)),leaf1,leaf2,INK,2)
        if mature:
            a.poly(cubic((63,49),(52,45),(47,35),(47,26))+cubic((47,26),(61,28),(68,36),(63,49)),leaf1,leaf2,INK,2)
            if not dry:
                for x,y in [(50,56),(77,48),(67,33)]:
                    a.ell((x-9,y-9,x+9,y+9),'#ffbc63','#e25443',INK,2)
            else: a.line([(63,47),(76,37),(82,42)],stem,3)
    return a.finish()

def vitals(name):
    a=Art(); a.plate('#715d99' if name.startswith('mana') else '#8d5367')
    mana=name.startswith('mana'); state=name.split('_')[-1]
    if mana:
        points=cubic((64,18),(57,42),(34,53),(34,76))+cubic((34,76),(33,114),(95,114),(94,76))+cubic((94,76),(94,53),(71,42),(64,18))
        top,bot='#9beeff','#3874e9'
    else:
        points=heart_points(23,26,82,78); top,bot='#ff95a4','#d92f59'
    a.poly(points,'#52637f','#29364d',INK,3)
    if state!='empty':
        mask=Image.new('L',a.im.size); d=ImageDraw.Draw(mask);d.polygon(a.pts(points),fill=255)
        if state=='half': ImageDraw.Draw(mask).rectangle((64*S,0,128*S,128*S),fill=0)
        layer=Art();layer.poly(points,top,bot,INK,3)
        a.im=Image.composite(layer.im,a.im,mask)
    a.line([(44,49),(47,44),(52,42)],'#e2f5ff' if mana else '#ffd6dc',3)
    return a.finish()

def hangman(n):
    a=Art(); a.plate('#6c718b')
    a.line([(23,106),(105,106)],'#b8c5d6',5)
    a.line([(40,105),(40,20),(84,20),(84,31)],'#b8c5d6',5)
    a.line([(40,39),(59,20)],'#8d9cb3',3)
    if n>=1: a.ell((72,31,96,55),'#ffda9d','#cf915e',INK,2)
    if n>=2: a.line([(84,55),(84,79)],'#f4ad76',4)
    if n>=3: a.line([(84,61),(69,72)],'#f4ad76',4)
    if n>=4: a.line([(84,61),(99,72)],'#f4ad76',4)
    if n>=5: a.line([(84,79),(71,96)],'#f4ad76',4)
    if n>=6: a.line([(84,79),(97,96)],'#f4ad76',4)
    return a.finish()

RARITIES={
 'common':('#aab7ca','#53647e','#dbe7f6'),
 'uncommon':('#77d69c','#247651','#b5f5c2'),
 'rare':('#6db7ff','#2957b6','#a8e8ff'),
 'epic':('#cf91ff','#7836aa','#efc4ff'),
 'legendary':('#ffce67','#b87521','#fff0ad'),
 'mythic':('#ff88be','#a02d79','#ffc5ec')}

def chest(rarity,opened):
    return chest_pose(rarity,1 if opened else 0)

def chest_pose(rarity,opening):
    a=Art(); light,dark,gem=RARITIES[rarity]
    a.ell((12,102,117,119),'#20273b')
    a.poly([(18,68),(77,77),(109,62),(50,54)],'#603d34','#321f2a',INK,2)
    a.poly([(18,68),(77,77),(77,108),(18,97)],'#b97742','#704126',INK,2)
    a.poly([(77,77),(109,62),(109,92),(77,108)],'#8d542f','#4c3028',INK,2)
    for y in (80,90):
        a.line([(20,y),(76,y+10)],'#704329',1)
        a.line([(79,y+10),(107,y-4)],'#493027',1)
    if opening>.12:
        for x,y in [(38,63),(50,61),(64,67),(77,64),(88,59),(55,68)]:
            a.ell((x-7,y-3,x+7,y+3),'#fff0a0','#d39428','#805222',1)
    theta=opening*math.radians(100)
    # Rotate the domed lid about its rear hinge. Depth and height are
    # transformed in the chest's own coordinate system before projection.
    def project(x,d,z):
        depth=d*math.cos(theta)-(z/38)*math.sin(theta)
        height=d*38*math.sin(theta)+z*math.cos(theta)
        return (50+59*x-32*depth,54+8*x+14*depth-height)
    def roof(x,d):
        return project(x,d,13*math.sin(math.pi*d))
    # Curved end cap and the roof are drawn in strips.
    edge=[roof(1,i/16) for i in range(17)]
    a.poly(edge+[project(1,1,0),project(1,0,0)],dark,light,INK,2)
    for i in range(16):
        d0=i/16; d1=(i+1)/16
        col=blend(light,dark,.24+.48*d0)
        a.poly([roof(0,d0),roof(1,d0),roof(1,d1),roof(0,d1)],col)
    a.line([roof(0,i/16) for i in range(17)],INK,2)
    a.line([roof(1,i/16) for i in range(17)],INK,2)
    for x in (.12,.76):
        band=[roof(x,i/16) for i in range(17)]+[roof(x+.10,i/16) for i in range(16,-1,-1)]
        a.poly(band,light,dark,INK,1)
    if opening>.48:
        # The inside of the raised lid faces the viewer.
        a.poly([project(0,0,0),project(1,0,0),project(1,1,0),project(0,1,0)],
               '#a86d42','#603923',INK,2)
        a.poly([project(.06,.10,0),project(.94,.10,0),project(.94,.90,0),project(.06,.90,0)],
               '#805035','#4b2e26',dark,2)
        for d in (.33,.65):
            a.line([project(.08,d,0),project(.92,d,0)],'#a86e46',1)
        for x in (.12,.76):
            a.poly([project(x,0,0),project(x+.10,0,0),project(x+.10,1,0),project(x,1,0)],
                   light,dark,INK,1)
    a.line([roof(0,1),roof(1,1)],light,3)
    for x in (28,62):
        y=70+(x-18)*.15
        a.poly([(x,y),(x+8,y+1),(x+8,y+30),(x,y+28)],light,dark,INK,1)
        for yy in (y+5,y+22): a.ell((x+2,yy,x+5,yy+3),gem)
    a.poly([(42,70),(54,72),(54,86),(48,90),(42,85)],light,dark,INK,2)
    a.ell((46,76,50,82),gem)
    if opening>.65:
        for x,y,r in [(13,43,5),(106,24,6),(90,13,4)]:
            a.star(x,y,r*opening,gem)
    return a.finish()

def save_gif(frames,path,color):
    frames=[tint(f,color).convert('RGB') for f in frames]
    sample=Image.new('RGB',(SIZE*4,SIZE*3))
    for i in range(12): sample.paste(frames[i*len(frames)//12],((i%4)*SIZE,(i//4)*SIZE))
    palette=sample.quantize(colors=192)
    f=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
    f[0].save(path,save_all=True,append_images=f[1:],duration=85,loop=0,disposal=2,optimize=False)

def animated_chest(rarity,phase):
    opening=(1-math.cos(2*math.pi*phase))/2
    return chest_pose(rarity,opening)

def hatch(phase):
    opening=(1-math.cos(2*math.pi*phase))/2
    a=Art();a.plate('#7063a0')
    if opening<.08: return egg(1).finish()
    a.ell((39,90,90,106),'#14243a')
    # A small creature rises between the two pieces of shell.
    y=12*(1-opening)
    a.poly([(37,59+y),(35,37+y),(51,48+y),(76,48+y),(92,37+y),(91,61+y)],'#ffd79b','#d68b55',INK,2)
    a.ell((35,43+y,93,91+y),'#ffdd9e','#e79b61',INK,2)
    for x in (49,76):
        a.ell((x-4,56+y,x+4,66+y),INK)
        a.ell((x-2,57+y,x,60+y),WHITE)
    a.line([(58,70+y),(64,73+y),(70,70+y)],'#99515a',2)
    a.poly([(30,72),(43,67),(51,76),(62,68),(73,77),(85,68),(98,73),(96,87),(86,101),(65,107),(43,101),(32,87)],'#e1d8ff','#9875db',INK,3)
    lift=25*opening
    a.poly([(32,62-lift),(39,40-lift),(51,24-lift*.65),(64,18-lift*.45),
            (79,24-lift*.65),(91,42-lift),(97,61-lift),(85,55-lift),
            (74,67-lift),(64,58-lift),(52,68-lift),(43,59-lift)],
           '#e1d8ff','#9875db',INK,2)
    if opening>.65: a.star(104,35,6)
    return a.finish()

def main():
    groups={
        'board_games': (['cross','circle','disc_red','disc_yellow','empty','revealed','bomb','flag']+['number_'+str(i) for i in range(1,9)],board),
        'slots': (['cherry','lemon','bell','seven','bar','diamond'],slot),
        'hand_games': (['rock','paper','scissors','heads','tails'],hand),
        'virtual_pets': (['egg','cracked_egg','hungry','sleeping','happy','adult'],pet),
        'farming': (['soil','seed','sprout','mature','dry'],plant),
        'vitals': ([k+'_'+v for k in ('heart','mana') for v in ('full','half','empty')],vitals),
        'hangman': (['stage_'+str(i) for i in range(7)],lambda n:hangman(int(n[-1]))),
    }
    for group,(names,render) in groups.items():
        folder=ROOT/group;folder.mkdir(exist_ok=True)
        for name in names: tint(render(name),COLORS[group][name]).save(folder/(name+'.png'),optimize=True)
    folder=ROOT/'chests';folder.mkdir(exist_ok=True)
    anim=ROOT/'animations';anim.mkdir(exist_ok=True)
    for rarity in RARITIES:
        for state in ('closed','open'):
            name=rarity+'_'+state
            tint(chest(rarity,state=='open'),COLORS['chests'][name]).save(folder/(name+'.png'),optimize=True)
        save_gif([animated_chest(rarity,i/24) for i in range(24)],anim/('chest_'+rarity+'_open.gif'),COLORS['chests'][rarity+'_open'])
    save_gif([hatch(i/24) for i in range(24)],anim/'pet_hatch.gif',COLORS['virtual_pets']['cracked_egg'])
    save_gif([plant(['soil','seed','sprout','mature','dry'][min(4,i//5)]) for i in range(25)],anim/'crop_growth.gif',COLORS['farming']['sprout'])
    print('Game artwork generated')

if __name__=='__main__': main()
