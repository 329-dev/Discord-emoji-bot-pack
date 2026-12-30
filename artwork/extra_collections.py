#!/usr/bin/env python3
"""Original themed emoji collections and looping animations."""
from pathlib import Path
import math
from PIL import Image, ImageDraw
from game_assets import Art, INK, WHITE, S

ROOT = Path(__file__).resolve().parents[1]
TAU = math.tau
GROUPS = {
    'pixel_ui': ['window', 'button', 'cursor', 'inventory', 'health_bar'],
    'bestiary': ['dragon', 'griffin', 'phoenix', 'slime', 'golem'],
    'medieval_kingdoms': ['castle', 'banner', 'crown', 'tower', 'seal'],
    'relics': ['artifact', 'amulet', 'crystal', 'scroll', 'chalice'],
    'racing': ['speedometer', 'track', 'finish_flag', 'podium', 'race_car'],
    'photography': ['camera', 'flash', 'lens', 'film', 'tripod'],
    'banking': ['deposit', 'withdrawal', 'vault', 'card', 'loan'],
    'laboratory': ['vial', 'microscope', 'sample', 'analysis', 'flask'],
    'future_tech': ['hologram', 'drone', 'chip', 'satellite', 'energy_core'],
    'cinema': ['clapper', 'popcorn', 'projector', 'ticket', 'film_reel'],
    'architecture': ['skyscraper', 'bridge', 'villa', 'monument', 'arch'],
    'asian_cuisine': ['sushi', 'ramen', 'mochi', 'dumplings', 'onigiri'],
    'animal_husbandry': ['barn', 'eggs', 'milk', 'feed', 'pasture'],
    'collectibles': ['common_card', 'uncommon_card', 'rare_card', 'epic_card', 'legendary_card'],
    'quizzes': ['correct', 'incorrect', 'timer', 'clue', 'score'],
}
COLORS = ['#6bdccc', '#f281ad', '#f7be64', '#8ba5ff', '#bb91fa',
          '#82db8b', '#fc9578', '#64c9ed', '#e7aa65', '#a8a0f4']
ANIMATIONS = ['dragon_fire', 'crystal_form', 'safe_open', 'hologram_boot',
              'rare_card_flip', 'slime_bounce', 'podium_confetti']


def sparkle(a, x, y, size, color='#ffe398'):
    a.star(x, y, size, color)
    if size > 7:
        a.star(x, y, size*.4, WHITE)


def gem(a, c, x=64, y=64, scale=1):
    def p(points):
        return [(x+(u-64)*scale, y+(v-64)*scale) for u,v in points]
    a.poly(p([(40,39),(82,32),(95,52),(78,91),(52,102),(33,68)]), WHITE, c, INK, 3)
    a.poly(p([(40,39),(58,51),(52,102),(33,68)]), '#d9faff', c, INK, 1)
    a.poly(p([(58,51),(82,32),(95,52),(70,67)]), WHITE, c, INK, 1)
    a.poly(p([(70,67),(95,52),(78,91),(52,102)]), c, '#4d5a91', INK, 1)


def flame(a, c, x=64, y=65, scale=1):
    pts=[(0,-39),(15,-20),(13,-7),(26,-18),(39,7),(30,28),(12,39),
         (-12,38),(-32,24),(-36,6),(-22,-17),(-18,1),(-7,-12)]
    a.poly([(x+u*scale,y+v*scale) for u,v in pts], '#fff0a1', c, INK, 3)
    a.poly([(x-9*scale,y+18*scale),(x,y-9*scale),(x+15*scale,y+14*scale),
            (x+7*scale,y+30*scale),(x-8*scale,y+31*scale)], WHITE, '#ffab53')


def slime(a, c, bounce=0):
    y = -bounce*15
    a.ell((27,92,102,107),'#17213a')
    a.ell((27,47+y,101,99+y), WHITE, c, INK, 3)
    a.poly([(30,75+y),(42,49+y),(61,39+y),(79,45+y),(96,66+y),(101,86+y),
            (87,98+y),(38,97+y)], '#d8ffde', c, INK, 2)
    a.ell((39,55+y,55,64+y),'#f4fff0')
    for x in (51,73): a.ell((x,68+y,x+8,78+y),INK)
    a.line([(58,82+y),(64,86+y),(70,82+y)],INK,2)


def dragon(a, c, fire=0):
    a.poly([(48,66),(25,32),(48,41),(62,25),(72,52),(62,78)],
           '#c0fff0', c, INK, 3)
    a.line([(48,41),(56,57),(62,25)],INK,2)
    a.poly([(27,92),(43,81),(53,60),(65,47),(85,48),(94,60),(105,64),
            (102,75),(85,82),(76,100),(46,105)], WHITE, c, INK, 3)
    a.poly([(62,49),(67,32),(74,48),(85,35),(87,52)], '#ffe4a3', c, INK, 2)
    a.ell((77,54,86,63),INK); a.ell((79,55,82,58),WHITE)
    a.line([(85,73),(96,73)],INK,2)
    a.poly([(43,95),(53,74),(69,74),(64,97)], '#fff1aa', '#d2a569', INK, 2)
    if fire:
        flame(a, '#ff7853', 105, 69, .16+.25*fire)


def card(a, c, rarity, flip=1):
    # Compress the card around its center for the flip animation.
    w=max(2, 33*abs(flip))
    a.rect((64-w,20,64+w,108), '#fff3c9', c, INK, 3, 7)
    if w>8:
        a.rect((69-w,26,59+w,102),'#344668','#1c2943',INK,2,4)
        if flip>0:
            gem(a,c,64,59,min(0.7,w/40))
            for i in range(rarity):
                a.star(64+(i-(rarity-1)/2)*min(9,w/3),91,4,'#ffe091')
        else:
            for y in (40,56,72): a.star(64,y, min(8,w/3),c)


def vault(a, c, opening=0):
    a.rect((23,24,105,104),'#d0dfed',c,INK,3,10)
    a.rect((32,32,96,96),'#536887','#25344d',INK,3,6)
    if opening>.05:
        a.rect((37,37,91,91),'#151f35','#34405a',INK,2,4)
        for x,y in [(47,76),(62,69),(76,77)]:
            a.ell((x-8,y-5,x+8,y+5),'#ffe595','#bb812b',INK,1)
        w=27*(1-opening)
        a.rect((35,35,35+max(2,w*2),93),c,'#405674',INK,2,4)
    else:
        a.ell((45,44,83,82),'#dae6ef',c,INK,2)
        a.ell((54,53,74,73),'#304460',None,INK,2)
        for th in range(0,360,90):
            t=math.radians(th)
            a.line([(64+10*math.cos(t),63+10*math.sin(t)),
                    (64+16*math.cos(t),63+16*math.sin(t))],WHITE,2)
    a.ell((25,39,33,48),'#e6eff9'); a.ell((25,81,33,90),'#e6eff9')


def podium(a, c):
    for x,y,w in [(23,70,26),(49,47,30),(79,62,26)]:
        a.rect((x,y,x+w,103),WHITE,c,INK,2,4)
    for x,y,n in [(36,86,'2'),(64,72,'1'),(92,81,'3')]:
        a.text((x,y),n,19,INK)


def draw(group, name, c):
    a=Art()
    a.plate(c)
    if group=='pixel_ui':
        if name=='window':
            a.rect((22,28,106,99),'#a2b9ef','#536ab1',INK,3,3)
            a.rect((28,44,100,92),'#283a61',None,INK,2,2)
            for x in (29,39,49): a.rect((x,33,x+6,39),WHITE,None,None,r=0)
        elif name=='button':
            a.rect((24,47,104,86),'#35547d','#203858',INK,3,3)
            a.rect((24,40,104,77),WHITE,c,INK,3,3)
            a.text((64,58),'OK',19,INK)
        elif name=='cursor':
            a.poly([(38,23),(42,95),(59,79),(69,104),(84,97),(73,73),(96,68)],WHITE,c,INK,3)
        elif name=='inventory':
            for i in range(4):
                x=26+i%2*39;y=26+i//2*39
                a.rect((x,y,x+35,y+35),WHITE,c,INK,2,2)
                a.rect((x+7,y+7,x+28,y+28),'#273b60',None,INK,2,0)
        else:
            a.rect((20,50,108,76),'#345071','#263c5a',INK,3,2)
            a.rect((25,55,80,71),WHITE,c,None,r=1)
            for x in (43,62,81): a.line([(x,55),(x,71)],INK,2)
    elif group=='bestiary':
        if name=='dragon': dragon(a,c)
        elif name=='slime': slime(a,c)
        elif name=='griffin':
            a.poly([(32,90),(38,62),(58,45),(83,48),(91,61),(107,68),(90,74),
                    (80,95),(59,104)],WHITE,c,INK,3)
            a.poly([(48,72),(25,31),(49,42),(57,29),(72,53),(64,75)],'#ffe6b4',c,INK,2)
            a.poly([(86,56),(107,67),(88,71)],'#ffe18e','#b98235',INK,2)
            a.ell((76,53,84,61),INK)
        elif name=='phoenix':
            flame(a,'#ff815e')
            for s in (-1,1):
                a.poly([(64,67),(64+s*42,36),(64+s*33,69),(64+s*16,85)],
                       '#ffe6a1',c,INK,2)
            a.ell((53,47,75,76),WHITE,'#ff994e',INK,2)
            a.poly([(74,55),(87,62),(74,66)],'#ffd37c',c,INK,1)
        else:
            for box in [(39,29,89,61),(31,62,97,96),(20,63,38,92),(90,63,108,92),(40,94,58,108),(70,94,88,108)]:
                a.rect(box,'#d7c8b1','#827c79',INK,3,6)
            for x in (48,70): a.ell((x,41,x+10,49),c)
    elif group=='medieval_kingdoms':
        if name in ('castle','tower'):
            a.rect((35,48,93,103),WHITE,c,INK,3,3)
            for x in (29,50,71,92):
                a.rect((x,33,x+13,54),WHITE,c,INK,2,2)
            a.rect((49,74,79,106),'#34435c','#1d2b42',INK,2,12)
            if name=='castle':
                for x in (20,88):
                    a.rect((x,42,x+20,91),WHITE,c,INK,2,3)
                    a.poly([(x-4,43),(x+10,24),(x+24,43)],WHITE,c,INK,2)
            else: a.ell((55,54,73,71),INK)
        elif name=='banner':
            a.line([(33,23),(33,106)],'#e5c581',5)
            a.poly([(38,28),(96,28),(96,89),(67,77),(38,91)],WHITE,c,INK,3)
            sparkle(a,67,52,15)
        elif name=='crown':
            a.poly([(24,43),(43,61),(52,30),(64,58),(79,29),(87,61),(105,43),
                    (94,91),(34,91)],WHITE,c,INK,3)
            a.rect((32,85,96,100),'#ffe6a1','#b48534',INK,2,4)
            for x in (44,64,84): a.ell((x-4,89,x+4,97),c)
        else:
            a.ell((25,25,103,103),'#ffbd91',c,INK,3)
            a.ell((34,34,94,94),c,'#71466e',INK,2)
            sparkle(a,64,64,22)
    elif group=='relics':
        if name=='artifact':
            a.ell((27,27,101,101),'#ffe8ad',c,INK,3)
            a.ell((36,36,92,92),'#4d476b','#292b49',INK,2)
            gem(a,c,64,63,.55)
        elif name=='amulet':
            a.line([(39,24),(43,42),(64,55),(84,42),(89,24)],'#e8c77d',4)
            a.poly([(64,47),(88,69),(64,105),(40,69)],'#ffe5a0',c,INK,3)
            gem(a,c,64,72,.34)
        elif name=='crystal': gem(a,c)
        elif name=='scroll':
            a.rect((31,30,96,98),'#fff2c6','#c8995c',INK,3,6)
            for y in (49,62,75): a.line([(45,y),(81,y)],'#9b7041',3)
            for y in (25,88): a.ell((25,y,102,y+15),'#ffe7ae','#ae7c46',INK,2)
        else:
            a.poly([(37,30),(91,30),(86,59),(75,72),(53,72),(42,59)],WHITE,c,INK,3)
            a.rect((58,70,70,92),WHITE,c,INK,2,3)
            a.rect((42,90,86,103),WHITE,c,INK,2,4)
            sparkle(a,64,46,9)
    elif group=='racing':
        if name=='speedometer':
            a.ell((24,24,104,104),WHITE,c,INK,3)
            a.ell((32,32,96,96),'#354967','#1c2b43',INK,2)
            for i in range(9):
                t=math.radians(145+i*31)
                a.line([(64+23*math.cos(t),64+23*math.sin(t)),
                        (64+28*math.cos(t),64+28*math.sin(t))],WHITE,2)
            a.line([(64,64),(84,45)],'#ff857d',4); a.ell((59,59,69,69),WHITE)
        elif name=='track':
            a.ell((19,34,109,96),c,'#51617e',INK,3)
            a.ell((33,46,95,84),'#263b53',None,WHITE,2)
            a.line([(24,64),(34,64)],WHITE,3)
        elif name=='finish_flag':
            a.line([(36,24),(36,105)],'#c6d5e9',5)
            for row in range(4):
                for col in range(5):
                    x=39+col*12;y=27+row*11
                    a.rect((x,y,x+12,y+11),WHITE if (row+col)%2==0 else '#344462',None,r=0)
        elif name=='podium': podium(a,c)
        else:
            a.poly([(20,76),(34,59),(48,57),(60,44),(82,44),(95,60),(108,68),(108,86),(20,86)],
                   WHITE,c,INK,3)
            a.poly([(55,57),(64,49),(80,49),(88,57)],'#b9eeff','#5598c8',INK,2)
            for x in (40,89): a.ell((x-11,75,x+11,97),'#7086a4','#26344c',INK,2)
            a.line([(25,72),(99,72)],'#ffdb8d',3)
    elif group=='photography':
        if name=='camera':
            a.rect((23,41,105,96),WHITE,c,INK,3,9)
            a.rect((42,30,70,43),WHITE,c,INK,2,4)
            a.ell((46,45,91,90),'#c5dcf5','#516c99',INK,3)
            a.ell((53,52,84,83),'#74d6ec','#364e83',INK,2)
            a.ell((57,56,67,65),WHITE)
        elif name=='flash':
            a.rect((39,45,87,105),WHITE,c,INK,3,7)
            a.poly([(63,18),(38,61),(61,61),(52,91),(92,45),(69,45),(78,18)],
                   '#fff5a9','#ffb74e',INK,2)
        elif name=='lens':
            for r,col in [(43,c),(36,'#455875'),(29,'#a8c9ec'),(23,'#42698f'),(16,'#202e4c')]:
                a.ell((64-r,64-r,64+r,64+r),col,None,INK,2)
            a.ell((47,42,61,55),'#96eaff')
        elif name=='film':
            a.rect((22,33,106,96),'#b2c5e1','#536887',INK,3,4)
            a.rect((35,44,93,85),c,'#384969',INK,2,3)
            for x in range(28,101,12):
                for y in (36,87): a.rect((x,y,x+6,y+6),INK,None,r=1)
        else:
            a.rect((40,27,88,56),WHITE,c,INK,3,6)
            a.line([(64,56),(64,78),(38,106)],'#bdcfe4',5)
            a.line([(64,78),(90,106)],'#bdcfe4',5)
            a.line([(64,78),(64,107)],c,4)
    elif group=='banking':
        if name in ('deposit','withdrawal'):
            a.rect((25,69,103,103),'#aabed9','#455c80',INK,3,7)
            a.rect((36,68,92,76),'#263952',None,INK,2,3)
            sign=1 if name=='deposit' else -1
            y=49
            a.line([(64,y-18*sign),(64,y+17*sign)],c,7)
            a.poly([(49,y+5*sign),(64,y+23*sign),(79,y+5*sign)],WHITE,c,INK,2)
        elif name=='vault': vault(a,c)
        elif name=='card':
            a.rect((21,35,107,94),WHITE,c,INK,3,8)
            a.rect((23,48,105,59),'#354666',None,r=1)
            a.rect((32,68,47,80),'#ffe7a4','#bc8c43',INK,1,3)
            a.line([(59,77),(91,77)],WHITE,3)
        else:
            a.rect((35,23,93,105),WHITE,c,INK,3,5)
            for y in (41,52,63): a.line([(46,y),(82,y)],'#435977',3)
            a.ell((64,73,91,100),'#ffe3a2','#b98332',INK,2)
            a.text((78,87),'$',17,INK)
    elif group=='laboratory':
        if name in ('vial','sample'):
            a.rect((44,30,84,102),'#d0edfa','#6599c0',INK,3,13)
            a.rect((49,57,79,96),c,'#507eaa',None,r=8)
            a.rect((41,24,87,38),WHITE,c,INK,2,4)
            a.line([(53,45),(53,69)],WHITE,3)
            if name=='sample': a.ell((57,70,72,86),'#ffe8a8',None,INK,1)
        elif name=='microscope':
            a.line([(79,37),(91,54),(89,79),(76,92),(48,96)],c,9)
            a.poly([(38,31),(56,21),(75,57),(57,67)],WHITE,c,INK,3)
            a.line([(38,76),(68,76)],WHITE,5)
            a.rect((30,97,99,106),c,'#53688b',INK,2,4)
        elif name=='analysis':
            a.rect((24,25,104,101),'#314866','#1d2b45',INK,3,7)
            for i,h in enumerate((20,38,28,54)):
                x=34+i*17
                a.rect((x,91-h,x+11,91),WHITE,c,INK,1,3)
            a.line([(31,92),(97,92)],WHITE,2)
        else:
            a.poly([(53,22),(75,22),(75,47),(102,92),(96,105),(32,105),(26,92),(53,47)],
                   '#cceeff','#729ac8',INK,3)
            a.poly([(39,73),(88,73),(97,94),(90,100),(38,100),(31,94)],WHITE,c,INK,2)
            a.ell((49,79,57,87),WHITE); a.ell((68,64,76,72),c)
    elif group=='future_tech':
        if name=='hologram':
            a.ell((27,87,101,106),'#5b87ad','#334567',INK,3)
            a.poly([(38,90),(48,42),(80,42),(91,90)],'#86f5ed',c,'#5596b5',1)
            gem(a,c,64,49,.55)
            for y in (65,74,83): a.line([(43,y),(85,y)],'#b9fff0',2)
        elif name=='drone':
            a.line([(34,46),(53,64),(75,64),(94,46)],c,6)
            for x in (29,99):
                a.ell((x-17,35,x+17,44),WHITE,c,INK,2)
                a.line([(x,43),(x,53)],'#b4cbe0',4)
            a.poly([(43,61),(56,51),(72,51),(85,61),(77,80),(51,80)],WHITE,c,INK,3)
            a.ell((56,63,72,79),'#86e7fc','#4369ad',INK,2)
        elif name=='chip':
            for p in (38,51,64,77,90):
                a.line([(p,23),(p,36)],'#b4d0e7',4)
                a.line([(p,92),(p,105)],'#b4d0e7',4)
                a.line([(23,p),(36,p)],'#b4d0e7',4)
                a.line([(92,p),(105,p)],'#b4d0e7',4)
            a.rect((34,34,94,94),WHITE,c,INK,3,6)
            a.rect((44,44,84,84),'#405d82','#243551',INK,2,4)
            sparkle(a,64,64,13)
        elif name=='satellite':
            a.poly([(45,52),(66,34),(92,58),(70,81)],WHITE,c,INK,3)
            for p in [[(21,62),(42,45),(56,60),(35,77)],[(77,72),(94,54),(109,69),(90,88)]]:
                a.poly(p,'#9bdbff','#446da7',INK,2)
            a.line([(66,38),(77,24)],WHITE,3)
            a.ell((70,18,85,30),c)
        else:
            a.ell((27,27,101,101),WHITE,c,INK,3)
            a.ell((36,36,92,92),'#2b456b','#182c51',INK,2)
            gem(a,c,64,61,.53)
            for x,y in [(31,64),(97,64),(64,31),(64,97)]: sparkle(a,x,y,5,c)
    elif group=='cinema':
        if name=='clapper':
            a.rect((26,48,102,100),'#4d6382','#253650',INK,3,5)
            a.poly([(24,38),(95,24),(101,42),(28,55)],WHITE,c,INK,2)
            for x in (37,57,77): a.line([(x,34),(x+9,45)],INK,5)
            a.line([(37,70),(88,70)],WHITE,3)
            a.line([(37,83),(72,83)],c,3)
        elif name=='popcorn':
            for x,y in [(42,38),(57,30),(74,34),(86,40),(49,47),(67,45),(80,50)]:
                a.ell((x-9,y-7,x+9,y+8),'#fff3ba','#dfb35f',INK,1)
            a.poly([(30,52),(98,52),(87,106),(41,106)],WHITE,c,INK,3)
            for x in (43,59,75): a.line([(x,57),(x+4,100)],'#f7e9c7',5)
        elif name=='projector':
            for x in (43,75):
                a.ell((x-16,23,x+16,55),WHITE,c,INK,2)
                a.ell((x-5,34,x+5,44),INK)
            a.rect((28,51,86,88),WHITE,c,INK,3,5)
            a.poly([(86,57),(105,49),(105,84),(86,77)],WHITE,c,INK,2)
            a.line([(46,88),(39,104)],WHITE,4); a.line([(69,88),(77,104)],WHITE,4)
        elif name=='ticket':
            a.rect((20,39,108,89),WHITE,c,INK,3,8)
            a.line([(80,44),(80,84)],'#566b86',2)
            sparkle(a,51,64,15)
        else:
            a.ell((23,23,105,105),WHITE,c,INK,3)
            for i in range(5):
                t=i*TAU/5;x=64+24*math.cos(t);y=64+24*math.sin(t)
                a.ell((x-9,y-9,x+9,y+9),'#253853',None,INK,1)
            a.ell((59,59,69,69),WHITE)
    elif group=='architecture':
        if name=='skyscraper':
            a.rect((38,22,90,105),WHITE,c,INK,3,4)
            for x in (46,59,72):
                for y in (34,49,64,79): a.rect((x,y,x+8,y+9),'#395778',None,r=1)
            a.rect((57,93,71,105),'#395778',None,r=1)
        elif name=='bridge':
            a.line([(20,84),(108,84)],WHITE,7)
            for x in (39,89): a.line([(x,35),(x,104)],c,7)
            a.line([(20,60),(39,38),(64,68),(89,38),(108,60)],WHITE,3)
            for x,y in [(29,50),(51,52),(64,68),(77,52),(99,50)]: a.line([(x,y),(x,82)],c,2)
        elif name=='villa':
            a.rect((31,57,97,103),WHITE,c,INK,3,4)
            a.poly([(21,59),(64,24),(107,59)],'#ffe1a4',c,INK,3)
            a.rect((54,75,74,103),'#39516e',None,INK,2,3)
            for x in (36,80): a.rect((x,69,x+12,82),'#8edcf0',None,INK,1,2)
        elif name=='monument':
            a.poly([(53,25),(64,17),(75,25),(81,91),(47,91)],WHITE,c,INK,3)
            a.rect((35,89,93,101),WHITE,c,INK,2,3)
            a.rect((26,101,102,108),'#9eb4cf','#526583',INK,2,3)
        else:
            a.rect((27,32,101,105),WHITE,c,INK,3,5)
            a.rect((43,46,85,105),'#263c57',None,INK,2,21)
            a.line([(25,35),(103,35)],'#ffe2a0',5)
    elif group=='asian_cuisine':
        if name=='sushi':
            a.ell((27,62,101,100),'#415b57','#223f40',INK,3)
            a.ell((27,44,101,82),'#eff4dd','#b8cab9',INK,2)
            a.ell((40,49,88,77),'#ff9b80','#dd635c',INK,2)
            a.line([(47,56),(75,68)],'#ffd2b8',3)
        elif name=='ramen':
            a.ell((22,47,106,82),'#ffe3a1','#c78e4b',INK,3)
            a.poly([(23,66),(105,66),(93,92),(76,104),(52,104),(35,92)],WHITE,c,INK,3)
            for y in (57,63): a.line([(35,y),(47,y-4),(60,y+2),(76,y-3)],'#d39a45',2)
            a.ell((73,50,91,68),WHITE,None,INK,1)
            a.ell((79,55,86,63),'#ffb34e')
        elif name=='mochi':
            for x,y,col in [(43,75,'#f596b5'),(81,75,'#8bd994'),(62,48,'#f5d69f')]:
                a.ell((x-22,y-20,x+22,y+20),WHITE,col,INK,2)
        elif name=='dumplings':
            a.poly([(23,78),(31,58),(45,45),(64,39),(83,45),(98,58),(105,78),
                    (91,93),(37,93)],WHITE,c,INK,3)
            for x in (44,55,66,77,88): a.line([(x,49),(x-4,63),(x+1,71)],'#aa825d',2)
        else:
            a.poly([(28,90),(38,55),(55,32),(73,32),(90,55),(100,90),(88,102),(40,102)],
                   WHITE,'#d7e4dc',INK,3)
            a.rect((47,73,81,102),'#416b58','#263f3e',INK,2,3)
    elif group=='animal_husbandry':
        if name=='barn':
            a.rect((28,50,100,103),WHITE,c,INK,3,3)
            a.poly([(20,53),(64,21),(108,53)],'#e5c4a0','#977052',INK,3)
            a.rect((46,70,82,103),'#774c42','#463640',INK,2,2)
            a.line([(48,72),(80,101),(80,72),(48,101)],'#f8e6bf',3)
        elif name=='eggs':
            for x,y,col in [(44,76,'#e1a56f'),(82,78,'#f6dfbd'),(65,49,'#fff0d4')]:
                a.ell((x-18,y-25,x+18,y+21),WHITE,col,INK,2)
        elif name=='milk':
            a.poly([(39,39),(53,24),(79,24),(91,39),(91,103),(39,103)],WHITE,c,INK,3)
            a.line([(40,39),(90,39),(79,24)],'#6e91b3',2)
            a.ell((49,57,80,87),'#b2e8ff','#588fcb',INK,2)
        elif name=='feed':
            a.poly([(42,24),(86,24),(80,42),(98,93),(88,105),(40,105),(30,93),(48,42)],
                   '#ffe2ac',c,INK,3)
            a.line([(46,42),(81,42)],'#9e7145',4)
            a.ell((49,57,79,88),'#b4d88b','#6a9c5d',INK,2)
        else:
            a.poly([(18,84),(41,67),(68,74),(91,60),(110,77),(110,103),(18,103)],
                   '#c1eaa6','#5baf76',INK,3)
            for x in (36,59,83): a.line([(x,93),(x-3,82),(x+4,87)],'#e1f4bd',3)
    elif group=='collectibles':
        rank=GROUPS[group].index(name)+1
        card(a,c,rank)
    elif group=='quizzes':
        if name in ('correct','incorrect'):
            a.ell((24,24,104,104),WHITE,c,INK,3)
            if name=='correct': a.line([(40,64),(57,81),(89,45)],INK,7)
            else:
                a.line([(46,46),(82,82)],INK,7); a.line([(82,46),(46,82)],INK,7)
        elif name=='timer':
            a.ell((25,30,103,108),WHITE,c,INK,3)
            a.rect((51,19,77,31),WHITE,c,INK,2,4)
            a.line([(64,43),(64,68),(81,78)],INK,4)
        elif name=='clue':
            a.ell((35,23,93,79),'#fff5b0',c,INK,3)
            a.rect((49,72,79,91),'#a6b8cf','#556b8c',INK,2,5)
            a.line([(55,97),(73,97)],WHITE,4)
            a.line([(52,53),(64,64),(76,53)],'#bd9149',2)
        else:
            a.rect((25,28,103,101),WHITE,c,INK,3,8)
            a.text((64,59),'100',26,INK)
            a.line([(38,86),(90,86)],'#526b91',3)
    return a


def frame(name,t):
    a=Art()
    ease=(1-math.cos(TAU*t))/2
    if name=='dragon_fire':
        a.plate('#f3916c'); dragon(a,'#61cfa6',ease)
        if ease>.4:
            for x,y in [(104,47),(111,62),(100,82)]: sparkle(a,x,y,4*ease,'#ffb46f')
    elif name=='crystal_form':
        a.plate('#a88af4')
        a.ell((24,91,104,107),'#263451')
        gem(a,'#9b83ef',64,91-26*ease,.25+.75*ease)
        if ease>.5: sparkle(a,91,38,10*ease)
    elif name=='safe_open':
        a.plate('#e1b46c'); vault(a,'#d4b578',ease)
    elif name=='hologram_boot':
        a.plate('#58d8d1')
        a.ell((25,86,103,105),'#5a89a9','#344668',INK,3)
        if ease>.03:
            h=55*ease
            a.poly([(36,91),(48,91-h),(80,91-h),(92,91)],'#9effe8','#5ac4df',None)
            gem(a,'#60d9ee',64,83-h*.58,.2+.38*ease)
            for i in range(3):
                y=91-(t*65+i*20)%max(1,h)
                a.line([(40,y),(88,y)],'#b9fff3',2)
    elif name=='rare_card_flip':
        a.plate('#a98cf5'); card(a,'#8c91ff',3,math.cos(TAU*t))
        if abs(math.cos(TAU*t))>.85: sparkle(a,96,27,7)
    elif name=='slime_bounce':
        a.plate('#77d99d'); slime(a,'#70d78d',ease)
    else:
        a.plate('#e5b760'); podium(a,'#eac779')
        for i in range(12):
            x=22+(i*29)%85
            y=18+((t*105+i*17)%90)
            a.rect((x,y,x+4,y+7),COLORS[i%len(COLORS)],None,r=1)
    return a.finish()


def save_gif(frames,path):
    sample=Image.new('RGB',(128*4,128*4),'#17213a')
    for i,im in enumerate(frames):
        sample.paste(im.convert('RGB'),((i%4)*128,(i//4)*128))
    palette=sample.quantize(colors=192)
    indexed=[im.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
    indexed[0].save(path,save_all=True,append_images=indexed[1:],duration=85,loop=0,disposal=2)


def main():
    for gi,(group,names) in enumerate(GROUPS.items()):
        folder=ROOT/group; folder.mkdir(exist_ok=True)
        for ni,name in enumerate(names):
            color=COLORS[(gi*3+ni*7)%len(COLORS)]
            im=draw(group,name,color).finish()
            if group=='pixel_ui':
                im=im.resize((32,32),Image.Resampling.NEAREST).resize((128,128),Image.Resampling.NEAREST)
            im.save(folder/(name+'.png'),optimize=True)
    folder=ROOT/'animations'; folder.mkdir(exist_ok=True)
    for name in ANIMATIONS:
        save_gif([frame(name,i/16) for i in range(16)],folder/(name+'.gif'))
    print('Created',sum(map(len,GROUPS.values())),'PNGs and',len(ANIMATIONS),'GIFs')


if __name__=='__main__':
    main()
