#!/usr/bin/env python3
"""Original illustrations and animated emoji for ten adventure categories."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFilter
from game_assets import Art, cubic, heart_points, rgb, INK, WHITE

ROOT=Path(__file__).resolve().parents[1]
TAU=math.tau

def leaf(a,x,y,scale=1):
    a.poly(cubic((x,y),(x-18*scale,y-18*scale),(x+3*scale,y-26*scale),(x+20*scale,y-24*scale))
         +cubic((x+20*scale,y-24*scale),(x+17*scale,y-7*scale),(x+5*scale,y),(x,y)),
         '#a5e77d','#379561',INK,2)
    a.line([(x,y),(x+13*scale,y-17*scale)],'#347951',2)

def glow(a,x,y,r,color):
    im=Image.new('RGBA',a.im.size);d=ImageDraw.Draw(im)
    d.ellipse(a.box((x-r,y-r,x+r,y+r)),fill=rgb(color)+(125,))
    a.im=Image.alpha_composite(a.im,im.filter(ImageFilter.GaussianBlur(12)))

def base(style,color='#4978ae'):
    a=Art()
    if style in ('neon','space'):
        a.rect((5,5,123,123),'#182241','#0d1630','#4c5681',2,22)
        glow(a,64,62,38,color)
        a.rect((8,8,120,120),'#000000',r=20) if False else None
    elif style=='cartoon':
        a.rect((5,5,123,123),'#f8e9be','#d5a77e','#8d665a',2,22)
        a.rect((9,9,119,119),'#fff4d7','#eac5a0',None,r=19)
    return a

def finish(a):return a.finish()

def fish(a,kind,t=0):
    colors={'trout':('#8bd9ce','#318fa5'),'carp':('#ffc56c','#e57a3e'),
            'koi':('#ffe9a8','#ec8854'),'puffer':('#ffe384','#d39437'),
            'rare_fish':('#a890ff','#4d51b8')}
    top,bot=colors[kind]
    y=3*math.sin(TAU*t)
    a.poly([(30,58+y),(13,42+y),(17,65+y),(13,83+y),(32,72+y)],top,bot,INK,2)
    a.poly([(47,48+y),(52,30+y),(72,45+y)],top,bot,INK,2)
    a.ell((24,42+y,107,88+y),top,bot,INK,3)
    a.poly([(54,67+y),(69,74+y),(52,84+y)],bot,top,INK,2)
    a.ell((85,52+y,99,66+y),'#fbf2cc',o=INK,w=2)
    a.ell((91,55+y,97,62+y),INK)
    a.line([(100,72+y),(105,70+y)],INK,2)
    if kind=='koi':
        for x,yy in [(42,52),(65,48),(73,69)]:a.ell((x,yy+y,x+14,yy+9+y),'#ec5d44')
    elif kind=='puffer':
        for x in range(40,85,11): a.ell((x,48+y,x+4,52+y),'#a76d30')
    else:
        for x in range(39,81,12): a.line([(x,53+y),(x+4,58+y)],bot,2)

def fishing(n,t=0):
    a=base('plain')
    if n in ('trout','carp','koi','puffer','rare_fish'):fish(a,n,t)
    elif n=='rod':
        a.line([(23,105),(48,66),(71,37),(96,22)],'#815431',7)
        a.line([(26,100),(46,70)],'#d39a55',4)
        a.line(cubic((96,22),(110,40),(101,63),(99,82)), '#88adc4',2)
        a.ell((91,79,106,94),'#f46165','#d13d48',INK,2)
        a.line([(92,87),(105,87)],WHITE,3)
        a.ell((40,72,54,86),'#ecd599','#af7e41',INK,2)
    elif n=='bobber':
        y=3*math.sin(TAU*t)
        a.line([(64,16+y),(64,40+y)],'#617a91',4)
        a.ell((37,35+y,91,93+y),'#fff3db','#d6e0e5',INK,3)
        a.poly(cubic((38,63+y),(42,105+y),(88,105+y),(90,63+y)),
               '#ff7570','#c83248',INK,2)
        a.line([(28,101),(49,105),(81,105),(101,100)],'#56b6dd',3)
    elif n=='lure':
        a.line(cubic((69,27),(97,19),(105,39),(85,44)), '#879eae',3)
        a.poly([(24,61),(44,43),(83,48),(99,63),(78,78),(42,76)],'#65d5ba','#167ca3',INK,2)
        a.ell((77,53,88,64),WHITE,o=INK,w=1);a.ell((82,55,87,61),INK)
        a.line(cubic((65,77),(65,99),(82,102),(87,87)), '#a6b8c5',3)
    elif n=='net':
        a.line([(23,104),(69,58)],'#95643d',8)
        a.ell((51,20,109,77),'#729bb0','#43657f',INK,3)
        a.ell((57,26,103,71),'#a6c4ce','#6c93a4',INK,2)
        for x in (65,75,85,95):a.line([(x,32),(x-6,64)],'#507b92',1)
        for y in (38,48,58):a.line([(61,y),(99,y)],'#507b92',1)
    else:
        a.line([(36,22),(67,38),(77,71)],'#8b6042',6)
        a.line(cubic((77,71),(111,88),(77,110),(66,91)), '#a9bdc6',4)
        a.star(88,40,9)
    return finish(a)

# Pixel art is drawn at the same coordinate scale, then reduced to a 32px grid.
def ore(a,n,t=0):
    colors={'coal':('#728093','#303947'),'iron':('#b8c8d0','#637b8b'),
            'gold':('#ffe27c','#b97621'),'ruby':('#ff7594','#a82e62'),
            'emerald':('#72e89c','#218558'),'diamond':('#8cefff','#2578c6'),
            'amethyst':('#cf9aff','#7240bb')}
    if n in colors:
        top,bot=colors[n]
        a.poly([(18,74),(30,45),(55,32),(92,39),(111,68),(102,95),(53,107),(24,94)],
               '#718198','#354761',INK,3)
        a.poly([(18,74),(55,61),(91,65),(111,68),(92,39),(55,32),(30,45)],'#9baabd','#596d86',INK,2)
        for x,y in [(38,63),(64,47),(79,72),(47,85)]:
            a.poly([(x-7,y),(x-3,y-9),(x+9,y-7),(x+13,y+3),(x+1,y+9)],top,bot,INK,2)
        if n in ('diamond','ruby','emerald','amethyst'):a.star(96,34,6,top)
    elif n in ('wood_pick','iron_pick','gold_pick'):
        col={'wood_pick':'#b77a43','iron_pick':'#a9c5d5','gold_pick':'#e9b64d'}[n]
        a.line([(27,105),(81,42)],'#352d32',11)
        a.line([(27,105),(81,42)],'#a56e3c',7)
        a.poly([(39,33),(62,25),(87,33),(105,51),(112,69),(90,55),(69,43),(48,44)],col,'#596675',INK,3)
    elif n=='cart':
        a.poly([(20,44),(104,44),(94,83),(33,83)],'#a7bdcb','#536b82',INK,3)
        for x in (40,80):a.ell((x-9,78,x+10,99),'#768da3','#35445a',INK,2)
        a.line([(26,55),(99,55)],'#d6e6e9',3)
        a.poly([(34,44),(43,30),(62,36),(74,24),(93,43)],'#8195ab','#425870',INK,2)
    else:
        a.poly([(30,100),(41,43),(64,17),(80,44),(77,100)],'#b9a2ff','#7043bf',INK,3)
        a.poly([(64,17),(80,44),(68,95),(58,48)],'#e5d4ff','#9568dc',INK,2)
        a.poly([(67,102),(83,59),(101,44),(109,77),(92,104)],'#b392ff','#653aac',INK,2)
    if n=='cart':
        # Move the cart along pixel rails in the animated version.
        cart=a.im.copy()
        track=Art()
        track.line([(17,106),(112,106)],'#72533e',7)
        for x in range(24,113,16):track.line([(x,101),(x-4,112)],'#a8774d',4)
        track.line([(16,101),(112,101)],'#aab9c5',3)
        dx=round(8*math.sin(TAU*t));dy=-round(2*abs(math.sin(TAU*2*t)))
        moved=Image.new('RGBA',cart.size);moved.paste(cart,(dx,dy))
        track.im=Image.alpha_composite(track.im,moved)
        a=track
    im=a.finish().resize((32,32),Image.Resampling.NEAREST).resize((128,128),Image.Resampling.NEAREST)
    return im

def bottle(a,liquid,kind,t):
    top,bot=liquid
    a.rect((50,17,78,33),'#d5a672','#8b603f',INK,2,4)
    a.poly([(49,30),(79,30),(78,47),(96,60),(100,87),(91,102),(37,102),(28,87),(32,60),(50,47)],
           '#cbe5e8','#6b9fac',INK,3)
    wave=3*math.sin(TAU*t)
    a.poly([(35,65+wave),(49,61-wave),(64,65+wave),(82,61-wave),(94,65+wave),(96,87),(87,97),(41,97),(32,86)],top,bot,INK,2)
    a.line([(39,60),(37,73),(37,81)],'#f5ffff',3)
    a.line([(54,37),(54,46)],'#efffff',3)
    for i in range(3):
        y=86-((t*28+i*11)%25);x=52+i*12
        a.ell((x,y,x+4,y+4),'#f4f3d9')
    if kind=='health':a.poly(heart_points(51,66,26,24),'#fff1c8')
    elif kind=='antidote':a.star(64,78,10,'#dcff9b')
    elif kind=='fire':a.poly([(56,88),(51,77),(63,65),(64,75),(72,71),(76,83),(68,91)],'#fff0a0')
    elif kind=='lightning':a.poly([(66,66),(53,81),(63,81),(59,93),(76,75),(65,75)],'#fff4ae')
    else:a.star(64,78,9,'#efffff')

def alchemy(n,t=0):
    a=base('plain')
    liquids={'health':('#ff8293','#c8335d'),'mana':('#7bdcff','#3271d0'),
      'antidote':('#a7ed72','#3c9c4c'),'invisibility':('#dab3ff','#854ac5'),
      'fire':('#ffba50','#e54934'),'frost':('#b4f7ff','#45a7d6'),
      'lightning':('#ffe971','#b68b28'),'elixir':('#f5a2e3','#aa47a5')}
    if n in liquids:bottle(a,liquids[n],n,t)
    elif n=='cauldron':
        a.ell((23,46,105,66),'#98a9ba','#43576e',INK,3)
        a.poly([(26,56),(102,56),(96,90),(82,106),(46,106),(31,90)],'#647992','#25384f',INK,3)
        a.ell((28,44,100,62),'#98f19c','#35ac80',INK,2)
        for i in range(4):
            x=40+i*15;y=49-((t*22+i*6)%20)
            a.ell((x,y,x+7,y+7),'#abf7ac','#4dbb8b',INK,1)
    else:
        leaf(a,59,80,1.3);leaf(a,48,66,.85)
        for x,y in [(63,58),(72,68),(54,48)]:a.ell((x-7,y-7,x+7,y+7),'#e593ff','#944bbb',INK,2)
    return finish(a)

def casino(n,t=0):
    a=base('neon','#6e43b7')
    if n.startswith('chip_'):
        top,bot={'chip_red':('#ff8390','#ba2858'),'chip_blue':('#7bdcff','#2968c2'),
                 'chip_green':('#80f6bd','#1c9a72'),'chip_gold':('#ffe294','#bb7929')}[n]
        a.ell((23,29,105,109),bot,'#442d66',INK,2)
        a.ell((23,19,105,99),top,bot,INK,3)
        for i in range(8):
            q=TAU*i/8;x=64+34*math.cos(q);y=59+33*math.sin(q)
            a.ell((x-5,y-5,x+5,y+5),'#f8ebca')
        a.ell((39,34,89,84),top,bot,'#f8ebca',2);a.star(64,59,12,'#fff0c1')
    elif n=='roulette':
        a.ell((17,20,111,113),'#c99a59','#714525',INK,3)
        a.ell((23,26,105,108),'#452b44','#211b39',INK,2)
        for i in range(16):
            p=[]
            for j in range(4):
                q=TAU*(i+j/3)/16;p.append((64+37*math.cos(q),67+37*math.sin(q)))
            p.append((64,67));a.poly(p,'#e34d67' if i%2 else '#3d4565')
        a.ell((43,46,85,88),'#ebbd76','#9b632d',INK,2)
        a.line([(64,67),(64+14*math.cos(TAU*t),67+14*math.sin(TAU*t))],'#f8e4ae',4)
        x=64+33*math.cos(TAU*t*2);y=67+33*math.sin(TAU*t*2)
        a.ell((x-3,y-3,x+3,y+3),WHITE)
    elif n in ('ace_spade','ace_heart'):
        a.rect((34,16,96,109),'#ffffff','#cbd7ec',INK,3,7)
        c='#d83962' if n=='ace_heart' else '#30334d'
        a.text((45,31),'A',14,c)
        if n=='ace_heart':a.poly(heart_points(46,45,38,38),c)
        else:
            a.poly([(65,42),(43,66),(48,78),(60,78),(65,72),(70,78),(83,77),(86,65)],c)
            a.poly([(62,70),(68,70),(73,85),(57,85)],c)
    elif n=='dice':
        a.poly([(25,45),(66,24),(103,43),(64,65)],'#fff0d6','#e4c4a4',INK,2)
        a.poly([(25,45),(64,65),(64,105),(25,84)],'#fdf0e2','#cda98e',INK,2)
        a.poly([(64,65),(103,43),(103,83),(64,105)],'#e4c1a8','#a77c75',INK,2)
        for x,y in [(52,43),(74,40),(66,50),(35,61),(52,72),(35,79),(52,90),(82,69),(94,77)]:
            a.ell((x-3,y-3,x+3,y+3),'#592f59')
    elif n=='slot_machine':
        a.line([(99,66),(109,36)],'#c7b4e6',5);a.ell((102,25,116,39),'#ff74a1','#b93072',INK,2)
        a.rect((22,20,100,105),'#d957a3','#7c3da9',INK,3,12)
        a.rect((28,40,94,77),'#fff0cb','#d8b8b2',INK,2,4)
        for i,x in enumerate((39,60,81)):
            a.text((x,59+2*math.sin(TAU*t+i)),'7',19,'#cf376a')
        a.rect((35,86,86,94),'#ffda79','#bd8136',INK,1,3)
        a.star(61,29,7)
    else:
        a.rect((19,43,109,84),'#d34a9a','#702c91','#ef99dc',2,9)
        a.text((64,63),'JACKPOT',16,'#ffe9a7')
        a.star(26,31,9);a.star(100,94,10)
    return finish(a)

def cooking(n,t=0):
    a=base('cartoon')
    if n=='egg':
        a.poly(cubic((64,22),(46,23),(34,57),(34,74))+cubic((34,74),(30,115),(97,114),(94,74))
               +cubic((94,74),(93,55),(80,22),(64,22)),'#fff5dc','#dfb384',INK,3)
        a.ell((45,44,55,57),'#fff9e6')
    elif n=='fried_egg':
        a.poly(cubic((25,57),(28,34),(47,35),(57,42))+cubic((57,42),(76,27),(99,41),(99,59))
               +cubic((99,59),(119,82),(94,99),(79,96))+cubic((79,96),(55,108),(18,87),(25,57)),
               '#fffdf0','#e7d5ad',INK,2)
        a.ell((43,47,82,86),'#ffe873','#ed9d2a','#c7812a',2)
        a.ell((50,52,61,58),'#fff5a2')
    elif n=='pan':
        a.line([(76,79),(109,105)],'#373850',12)
        a.ell((18,33,90,94),'#707487','#30374e',INK,3)
        a.ell((25,39,83,83),'#a2a3a2','#5a6276',INK,2)
        a.ell((37,45,70,75),'#fff4c9','#e4cf9e',INK,1)
        a.ell((44,49,63,68),'#ffda53','#e8952f')
    elif n=='soup':
        a.ell((23,46,105,74),'#b2d8d0','#619b9c',INK,2)
        a.poly([(25,60),(103,60),(92,91),(76,104),(48,104),(33,90)],'#a5d5c8','#5f9992',INK,3)
        a.ell((28,48,100,69),'#e7a44d','#b56c36',INK,2)
        for x,y in [(42,55),(62,61),(80,54)]:a.ell((x,y,x+8,y+5),'#80bd64')
        for x in (47,65,81):a.line(cubic((x,43),(x-8,33),(x+8,28),(x,19-3*math.sin(TAU*t))), '#bc8e70',2)
    elif n=='burger':
        a.rect((22,81,106,98),'#e7aa56','#bf7536',INK,2,8)
        a.rect((21,72,107,87),'#85513a','#59392d',INK,2,7)
        a.poly([(20,68),(35,63),(48,69),(61,63),(76,68),(92,62),(107,68),(100,77),(81,73),(62,79),(44,74),(30,79)],'#80c662','#399a53',INK,2)
        a.poly([(23,62),(30,45),(44,32),(64,27),(84,32),(98,45),(105,62)],'#ffda83','#e5a448',INK,2)
        for x,y in [(44,43),(58,37),(72,42),(84,47)]:a.line([(x,y),(x+4,y-2)],'#fff2b5',2)
    elif n=='pizza':
        a.poly([(25,32),(106,40),(47,109)],'#d28847','#9e5e34',INK,3)
        a.poly([(30,42),(98,47),(48,99)],'#ffe284','#e5ae4d',INK,1)
        for x,y in [(46,53),(70,56),(53,76)]:a.ell((x-6,y-6,x+6,y+6),'#ed6d51','#b9433a',INK,1)
    elif n=='sushi':
        a.ell((24,57,104,96),'#345a4b','#223f38',INK,2)
        a.rect((24,44,104,79),'#578166','#294a3d',INK,2,10)
        a.ell((24,29,104,68),'#f5e8ce','#d7c6a9',INK,2)
        a.ell((39,37,90,61),'#fc8d75','#d85549',INK,2)
        for x in (50,62,74):a.line([(x,40),(x-5,57)],'#ffc0a0',2)
    elif n=='cake':
        a.poly([(24,51),(81,32),(105,55),(48,76)],'#fff0cd','#e2b9ae',INK,2)
        a.poly([(24,51),(48,76),(105,55),(105,89),(48,108),(24,84)],'#f0a2b3','#c76d91',INK,2)
        a.line([(25,70),(48,93),(104,74)],'#ffe5d4',5)
        a.ell((60,29,78,46),'#fa6d73','#c33b56',INK,2);leaf(a,70,31,.45)
    elif n=='burnt':
        a.poly([(22,62),(30,42),(53,33),(89,39),(107,58),(103,88),(80,101),(42,96)],'#81513c','#432c29',INK,3)
        for x,y in [(41,52),(69,49),(58,73),(83,75)]:a.ell((x-5,y-4,x+7,y+5),'#382b2b')
        for x in (43,65,85):a.line(cubic((x,35),(x-8,26),(x+7,23),(x,15)), '#8e817d',2)
    else:
        a.rect((37,76,92,101),'#fff6dd','#ded2ba',INK,2,6)
        a.ell((19,31,61,75),'#fff9e8','#e6d9c0',INK,2)
        a.ell((45,19,88,70),'#fff9e8','#e6d9c0',INK,2)
        a.ell((68,32,110,75),'#fff9e8','#e6d9c0',INK,2)
        a.rect((36,68,93,85),'#fff5dd','#dbcaad',INK,2,4)
    return finish(a)

def monster(n,t=0):
    a=base('plain')
    if n=='egg':
        a.poly(cubic((64,17),(39,18),(26,60),(31,80))+cubic((31,80),(38,115),(96,115),(98,78))
               +cubic((98,78),(99,53),(86,18),(64,17)),'#d7c6ff','#7955c6',INK,3)
        for x,y in [(47,52),(76,39),(80,73),(48,87)]:a.star(x,y,6,'#a78be2')
    elif n in ('dragon','evolution','ghost','storm'):
        dy=2*math.sin(TAU*t)
        if n=='ghost':
            a.poly(cubic((31,69+dy),(30,24+dy),(97,21+dy),(98,65+dy))
                   +cubic((98,65+dy),(99,89+dy),(86,107+dy),(72,96+dy))
                   +cubic((72,96+dy),(64,88+dy),(59,108+dy),(47,99+dy))
                   +cubic((47,99+dy),(43,91+dy),(32,103+dy),(31,69+dy)),
                   '#f0e5ff','#8175cb',INK,3)
        else:
            top,bot=('#8fe6d0','#258e91') if n=='dragon' else (('#ffb6d2','#ad5bc3') if n=='evolution' else ('#ffe180','#b28b3c'))
            for sign in (-1,1):
                a.poly([(64+sign*17,65+dy),(64+sign*48,35+dy),(64+sign*42,67+dy),
                        (64+sign*32,60+dy),(64+sign*28,82+dy)],bot,top,INK,2)
            a.poly([(36,52+dy),(32,23+dy),(49,40+dy),(63,29+dy),(79,40+dy),
                    (96,23+dy),(91,55+dy)],top,bot,INK,2)
            a.ell((28,37+dy,100,103+dy),top,bot,INK,3)
            if n=='dragon':
                a.ell((42,68+dy,89,96+dy),'#b6f1c8','#5bb69c',INK,2)
            else:
                a.poly([(64,32+dy),(52,47+dy),(62,46+dy),(58,59+dy),(77,39+dy),(66,41+dy)],
                       '#fff2a1','#f6b750',INK,1)
        for x in (47,79):
            a.ell((x-5,53+dy,x+6,68+dy),INK)
            a.ell((x-2,54+dy,x+1,58+dy),WHITE)
        a.line([(56,75+dy),(64,79+dy),(72,75+dy)],'#8d485d',2)
        if n=='evolution':
            a.star(64,27+dy,9,'#ffecaa');a.star(109,30,6,'#e3b1ff')
    else:
        palettes={'flame':('#ffab63','#dc4b4d'),'frost':('#a3eaff','#438fc9'),
          'moss':('#b3e984','#4b9b66'),'storm':('#ffe180','#b28b3c'),
          'shadow':('#bda2ff','#6342a5'),'evolution':('#ffb6d2','#ad5bc3'),
          'baby':('#ffcc8f','#d77c60'),'dragon':('#9ce9d5','#258e91'),
          'ghost':('#e2d9ff','#8781c2')}
        top,bot=palettes[n];dy=2*math.sin(TAU*t)
        if n in ('dragon','evolution','shadow'):
            for sign in (-1,1):
                x=64+sign*24
                a.poly([(x,61+dy),(64+sign*48,39+dy),(64+sign*45,72+dy),(x,83+dy)],bot,top,INK,2)
        if n=='flame':
            a.poly([(42,49+dy),(47,24+dy),(59,34+dy),(69,14+dy),(82,38+dy),(90,49+dy)],top,bot,INK,2)
        elif n=='frost':
            for x in (41,61,81):a.poly([(x-7,50+dy),(x,24+dy),(x+9,49+dy)],WHITE,top,INK,2)
        elif n=='moss':
            leaf(a,61,42+dy,.8);leaf(a,52,40+dy,.55)
        else:
            a.poly([(35,56+dy),(33,30+dy),(52,44+dy),(76,42+dy),(95,28+dy),(93,57+dy)],top,bot,INK,2)
        a.ell((28,38+dy,100,105+dy),top,bot,INK,3)
        a.ell((39,71+dy,89,99+dy),'#fff2cd','#e6c6a6',None)
        for x in (48,79):
            a.ell((x-5,55+dy,x+6,69+dy),INK)
            a.ell((x-2,56+dy,x+1,60+dy),WHITE)
        a.line([(58,75+dy),(64,79+dy),(70,75+dy)],'#8d485d',2)
        if n in ('evolution','storm','dragon'):a.star(64,46+dy,8,'#fff0a8')
        if n=='ghost':a.star(105,35,7,'#c7c1ff')
    return finish(a)

def combat(n,t=0):
    a=base('plain')
    if n in ('sword','flame_blade','ice_blade'):
        top,bot={'sword':('#e6f4ff','#7294b1'),'flame_blade':('#ffdd83','#dc5041'),
                  'ice_blade':('#d0f9ff','#41a9d6')}[n]
        a.poly([(44,81),(77,34),(103,19),(96,48),(54,90)],top,bot,INK,3)
        a.line([(51,82),(96,28)],WHITE,2)
        a.line([(32,69),(65,97)],'#b68c4d',8)
        a.line([(39,91),(25,106)],'#79503c',8)
        a.ell((18,99,30,111),'#ffe198','#b57f36',INK,2)
        if n!='sword':a.star(91,26,8,top)
    elif n in ('shield','barrier'):
        col='#56bde7' if n=='shield' else '#b887f5'
        a.poly([(23,32),(64,21),(105,32),(99,72),(84,94),(64,108),(43,95),(29,73)],
               '#d7e5ef','#6485a6',INK,3)
        a.poly([(33,39),(64,30),(95,39),(89,69),(78,86),(64,97),(49,86),(39,68)],col,'#414e9d',INK,2)
        a.star(64,62,17,'#f9e6a3')
        if n=='barrier':a.star(104,27,8,'#e8c1ff')
    elif n=='bow':
        a.line(cubic((35,20),(108,39),(108,88),(35,109)), '#bf8747',7)
        a.line([(35,20),(35,109)],'#d4e5e9',2)
        a.line([(22,64),(102,64)],'#966440',4)
        a.poly([(102,64),(90,56),(90,72)],'#b7d3e4','#638da8',INK,2)
    elif n=='critical':
        a.star(64,64,43*(.9+.08*math.sin(TAU*t)),'#f27757')
        a.star(64,64,25,'#ffde72');a.text((64,65),'!',29,INK)
    elif n=='heal':
        a.poly(heart_points(26,29,76,74),'#ff99b1','#d7446b',INK,3)
        a.rect((58,45,70,79),'#fff0d6',o=INK,w=1,r=3);a.rect((47,56,81,68),'#fff0d6',r=3)
    elif n=='spell':
        glow(a,64,64,38,'#9b69f5')
        a.star(64,64,34,'#a975f7');a.star(64,64,20,'#e2cbff');a.star(64,64,9,WHITE)
        for i in range(4):
            q=TAU*(t+i/4);a.star(64+40*math.cos(q),64+40*math.sin(q),5,'#c7adff')
    else:
        a.poly([(30,28),(51,39),(61,55),(80,51),(99,30),(95,64),(78,84),(64,102),(46,82),(32,64)],
               '#d8b5ff','#854bb6',INK,3)
        a.ell((52,48,77,73),'#ffdc84','#cf8535',INK,2)
    return finish(a)

def loot(n,t=0):
    a=base('plain')
    if n.startswith('bag_'):
        col={'bag_wood':'#a87345','bag_rare':'#5c96db','bag_epic':'#a270d5'}[n]
        a.poly([(46,42),(39,24),(54,29),(64,22),(78,28),(88,24),(81,42)],col,'#735140',INK,2)
        a.poly(cubic((46,42),(29,55),(22,74),(32,94))+cubic((32,94),(45,111),(85,112),(99,94))
               +cubic((99,94),(107,71),(96,54),(81,42)),col,'#61415b',INK,3)
        a.line([(46,44),(81,44)],'#efc979',5);a.star(64,76,12,'#fce0a2')
    elif n in ('key','gold_key'):
        col='#eebf58' if n=='gold_key' else '#9ac2d7'
        a.ell((25,25,70,70),col,'#6e8295',INK,3)
        a.ell((36,36,59,59),'#000000',o=INK,w=2)
        # Clear center keeps the key's bow open.
        d=ImageDraw.Draw(a.im);d.ellipse(a.box((39,39,56,56)),fill=(0,0,0,0))
        a.line([(62,62),(99,99)],col,9)
        a.line([(83,83),(94,73)],col,7);a.line([(94,94),(105,83)],col,7)
    elif n=='reward':
        a.rect((23,48,105,104),'#d9698b','#a13f6c',INK,2,8)
        a.rect((18,36,110,57),'#f395b0','#c55982',INK,2,5)
        a.rect((56,37,72,104),'#ffdf84','#d39a3c',INK,1,3)
        a.ell((36,21,64,39),'#ffdf84','#d39a3c',INK,2)
        a.ell((64,21,92,39),'#ffdf84','#d39a3c',INK,2)
    elif n=='orb':
        glow(a,64,64,38,'#af65fa')
        a.ell((27,27,101,101),'#dbbdff','#6845b3',INK,3)
        a.ell((36,33,54,46),'#efe3ff');a.star(65,64,15,'#f3d9ff')
    elif n=='drop':
        a.poly([(26,57),(64,42),(102,57),(102,90),(64,107),(26,90)],'#a17453','#654337',INK,2)
        a.poly([(26,57),(64,69),(102,57),(64,42)],'#d2a479','#98714f',INK,2)
        a.line([(64,69),(64,105)],'#e6b778',4)
        a.star(89,30,8*(.8+.2*math.sin(TAU*t)))
    else:
        a.poly([(34,42),(83,29),(102,48),(99,89),(49,104),(30,82)],'#b479ca','#6a478f',INK,3)
        a.poly([(34,42),(49,62),(99,48),(83,29)],'#e1b4ef','#9c6cbf',INK,2)
        a.star(71,73,11,'#ffe1a3')
    return finish(a)

def weather(n,t=0):
    a=base('plain')
    if n in ('sun','rainbow'):
        if n=='sun':
            for i in range(12):
                q=TAU*(i/12+t/12);a.line([(64+33*math.cos(q),64+33*math.sin(q)),(64+46*math.cos(q),64+46*math.sin(q))],'#e9a23c',4)
            a.ell((36,36,92,92),'#fff08a','#ef9d38',INK,2)
        else:
            for i,c in enumerate(('#e55b64','#ef9b45','#f3d35c','#73c777','#56a4df','#8f71d1')):
                d=ImageDraw.Draw(a.im);r=47-i*5
                d.arc(a.box((64-r,76-r,64+r,76+r)),180,360,fill=c,width=6*3)
            for x in (25,90):a.ell((x-7,68,x+18,86),'#f5f8ff','#b3c8dc',INK,1)
    elif n=='wind':
        for y,dx in [(39,0),(60,10),(81,-3)]:
            off=4*math.sin(TAU*t)
            a.line(cubic((20+dx,y),(58,y+off),(96,y-17),(101,y-3))
                   +cubic((101,y-3),(106,y+9),(91,y+15),(86,y+6)), '#80c6e0',4)
    elif n=='tornado':
        for i in range(8):
            w=81-i*8;y=26+i*10;x=64+5*math.sin(i*.7+TAU*t)
            a.ell((x-w/2,y,x+w/2,y+13),'#b3c9d8','#627d9a',INK,1)
    else:
        cloud(n,t,a)
    return finish(a)

def cloud(n,t,a):
    a.ell((22,42,63,77),'#e3eff7','#9cb5ce',INK,2)
    a.ell((41,25,86,74),'#eef7fa','#a7bcd1',INK,2)
    a.ell((70,40,106,77),'#e3eff7','#9cb5ce',INK,2)
    a.rect((25,59,103,77),'#d6e5f0','#a2bad1',None,r=8)
    if n in ('rain','storm','snow','hail'):
        for i,x in enumerate((34,52,72,91)):
            y=83+((t*18+i*5)%16)
            if n=='snow':
                a.star(x,y,5,'#a3d9ff')
            elif n=='hail':a.ell((x-3,y-3,x+4,y+4),'#e6f6ff','#82aaca',INK,1)
            else:a.line([(x,y),(x-5,y+9)],'#52aee5',3)
        if n=='storm':a.poly([(65,62),(53,85),(64,83),(57,104),(80,76),(67,78),(75,62)],'#ffe97e','#e7a538',INK,2)
    elif n=='fog':
        for y in (84,92,101):a.line([(22,y),(98,y)],'#a1b7c8',3)
    elif n=='sun_cloud':
        a.star(97,30,11,'#ffd77b')
    else:a.star(101,35,6,'#b3d5ff')

def space(n,t=0):
    a=base('space','#493e9c')
    for x,y in [(19,25),(104,23),(18,97),(107,91),(35,19)]:a.star(x,y,3,'#b9b5ff')
    if n in ('earth','gas_giant','ice_planet','ringed_planet'):
        top,bot={'earth':('#59caff','#2663a8'),'gas_giant':('#ffba87','#ac5e7d'),
                 'ice_planet':('#b9f4ff','#4d8dbb'),'ringed_planet':('#d2a1ff','#6b4bb5')}[n]
        a.ell((26,26,102,102),top,bot,INK,2)
        if n=='earth':
            for p in [[(36,45),(53,38),(64,47),(57,61),(43,62)],[(63,67),(83,59),(94,71),(82,91),(69,86)]]:
                a.poly(p,'#8bd491','#418c68',INK,1)
        else:
            for y in (45,57,72,83):
                a.line([(35,y),(51,y+4),(73,y+3),(93,y-3)],top,3)
        if n=='ringed_planet':
            a.line(cubic((19,78),(33,96),(99,61),(113,47)), '#e3b2ff',5)
    elif n=='rocket':
        dy=3*math.sin(TAU*t)
        a.poly([(53,86+dy),(60,109+dy),(70,101+dy),(76,85+dy)],'#fff09c','#ef6f52',INK,2)
        a.poly([(42,68+dy),(29,88+dy),(50,84+dy),(61,65+dy)],'#fb708a','#a53f80',INK,2)
        a.poly([(78,64+dy),(98,85+dy),(80,85+dy),(68,71+dy)],'#fb708a','#a53f80',INK,2)
        a.poly(cubic((45,78+dy),(40,53+dy),(63,30+dy),(84,21+dy))
               +cubic((84,21+dy),(92,48+dy),(83,73+dy),(68,86+dy)),
               '#e5faff','#71a6d4',INK,2)
        a.ell((61,41+dy,78,58+dy),'#82eaff','#348bc9',INK,2)
    elif n=='portal':
        glow(a,64,64,34,'#a16af4')
        a.ell((29,17,99,111),'#f8b5ff','#8844d7',INK,2)
        a.ell((37,25,91,103),'#362475','#161345',INK,2)
        for i in range(5):
            q=TAU*(t+i/5);a.star(64+19*math.cos(q),64+29*math.sin(q),5,'#b98cff')
    elif n=='comet':
        a.poly([(30,22),(82,46),(99,67),(69,76)],'#a5bcff','#6249c3',INK,2)
        a.poly([(37,33),(87,56),(72,69)],'#82f4ff','#56a6ff')
        a.ell((66,53,104,92),'#e2ffff','#64b9f0',INK,2)
    elif n=='satellite':
        a.line([(28,90),(99,32)],'#a7c7da',4)
        for p in [[(18,73),(37,57),(55,77),(35,96)],[(73,40),(92,23),(110,43),(90,60)]]:
            a.poly(p,'#5989d5','#304d9d',INK,2)
        a.poly([(47,54),(63,41),(81,60),(63,75)],'#e8c989','#b47a3e',INK,2)
    elif n=='galaxy':
        for i in range(42):
            q=i*.52+t*.4;r=3+i*.95;x=64+r*math.cos(q);y=64+r*.55*math.sin(q)
            a.ell((x-2,y-2,x+3,y+3),'#a68cff' if i%2 else '#e6b8ff')
        a.star(64,64,12,'#ffe7b0')
    else:
        a.poly([(29,80),(41,43),(68,29),(96,45),(105,75),(87,100),(51,103)],'#aab0d9','#59538f',INK,3)
        for x,y,r in [(47,60,8),(75,48,7),(72,81,10)]:
            a.ell((x-r,y-r,x+r,y+r),'#777ca8','#505786',INK,1)
    return finish(a)

GROUPS={
 'fishing_adventure':(fishing,['rod','bobber','lure','net','hook','trout','carp','koi','puffer','rare_fish']),
 'mining':(ore,['wood_pick','iron_pick','gold_pick','coal','iron','gold','ruby','emerald','diamond','amethyst','cart','crystal']),
 'alchemy':(alchemy,['health','mana','antidote','invisibility','fire','frost','lightning','elixir','cauldron','herb']),
 'casino':(casino,['chip_red','chip_blue','chip_green','chip_gold','roulette','ace_spade','ace_heart','dice','slot_machine','jackpot']),
 'cooking':(cooking,['egg','fried_egg','pan','soup','burger','pizza','sushi','cake','burnt','chef_hat']),
 'monster_collection':(monster,['egg','baby','flame','frost','moss','storm','shadow','evolution','dragon','ghost']),
 'rpg_combat':(combat,['sword','flame_blade','ice_blade','shield','barrier','bow','critical','heal','spell','boss']),
 'loot_drops':(loot,['bag_wood','bag_rare','bag_epic','key','gold_key','reward','orb','drop','mystery']),
 'weather_effects':(weather,['sun','rainbow','wind','tornado','rain','storm','snow','hail','fog','sun_cloud','cloud']),
 'space_adventure':(space,['earth','gas_giant','ice_planet','ringed_planet','rocket','portal','comet','satellite','galaxy','asteroid'])
}

ANIMATIONS={
 'fishing_adventure': ['bobber','rare_fish'], 'mining':['cart','crystal'],
 'alchemy':['fire','cauldron'], 'casino':['roulette','slot_machine'],
 'cooking':['soup','fried_egg'], 'monster_collection':['flame','evolution'],
 'rpg_combat':['critical','spell'], 'loot_drops':['drop','orb'],
 'weather_effects':['rain','storm'], 'space_adventure':['rocket','portal']
}

def gif(frames,path):
    # A shared palette and a reserved transparent index prevent flicker.
    sample=Image.new('RGB',(128*4,128*3),'#121b30')
    for i in range(12):
        im=frames[i*len(frames)//12];sample.paste(im,((i%4)*128,(i//4)*128),im)
    palette=sample.quantize(colors=240)
    out=[]
    for im in frames:
        bg=Image.new('RGB',im.size,'#121b30');bg.paste(im,mask=im.getchannel('A'))
        q=bg.quantize(palette=palette,dither=Image.Dither.NONE)
        q.paste(255,mask=im.getchannel('A').point(lambda x:255 if x<128 else 0))
        out.append(q)
    out[0].save(path,save_all=True,append_images=out[1:],duration=85,loop=0,transparency=255,disposal=2,optimize=False)

def animation_frame(group,name,t):
    fn=GROUPS[group][0]
    if group=='mining':
        im=fn(Art(),name,t)
    else:im=fn(name,t)
    if group=='monster_collection' and name=='evolution':
        # The baby changes into its evolved form in a brief flash.
        im=monster('baby' if t<.5 else 'evolution',t)
        a=Art();a.im=im.resize(a.im.size,Image.Resampling.LANCZOS)
        power=max(0,1-abs(t-.5)*5)
        for i in range(5):
            q=TAU*(t+i/5);r=19+25*power
            a.star(64+r*math.cos(q),64+r*math.sin(q),2+7*power,'#fff0ae')
        return a.finish()
    if group=='loot_drops' or (group=='mining' and name=='crystal'):
        a=Art();a.im=im.resize(a.im.size,Image.Resampling.NEAREST)
        for i in range(3):
            p=(t*2+i/3)%1
            if p<.65:a.star(36+i*26,47-i*8,6*math.sin(math.pi*p/.65),'#ffe5a0')
        return a.finish()
    if group=='cooking' and name=='fried_egg':
        a=Art();a.im=im.resize(a.im.size,Image.Resampling.LANCZOS)
        for i in range(3):
            x=40+i*22;y=28-((t*18+i*6)%15)
            a.ell((x,y,x+4,y+4),'#e7b66b')
        return a.finish()
    if group=='fishing_adventure' and name=='rare_fish':
        return im
    if group=='monster_collection' and name in ('flame','evolution'):
        a=Art();a.im=im.resize(a.im.size,Image.Resampling.LANCZOS)
        for i in range(3):
            p=(t+i/3)%1;a.star(20+i*43,92-67*p,4*math.sin(math.pi*p),'#ffd98c')
        return a.finish()
    return im

def main():
    for group,(fn,names) in GROUPS.items():
        folder=ROOT/group;folder.mkdir(exist_ok=True)
        for n in names:
            im=fn(Art(),n) if group=='mining' else fn(n)
            im.save(folder/(n+'.png'),optimize=True)
    folder=ROOT/'animations';folder.mkdir(exist_ok=True)
    for group,names in ANIMATIONS.items():
        for name in names:
            gif([animation_frame(group,name,i/16) for i in range(16)],folder/(group+'_'+name+'.gif'))
    print('Generated',sum(len(v[1]) for v in GROUPS.values()),'PNGs and',sum(map(len,ANIMATIONS.values())),'GIFs')

if __name__=='__main__':main()
