#!/usr/bin/env python3
"""Draw original bot emoji collections and seven looping animations."""
from pathlib import Path
import math
from PIL import Image, ImageDraw
from game_assets import Art, INK, WHITE

ROOT = Path(__file__).resolve().parents[1]
TAU = math.tau
GROUPS = {
    'power_ups': ['shield', 'damage', 'speed', 'heal', 'curse'],
    'magic_runes': ['fire', 'ice', 'lightning', 'poison', 'shadow'],
    'fantasy_weapons': ['sword', 'bow', 'staff', 'hammer', 'axe'],
    'armor': ['helmet', 'chestplate', 'gloves', 'boots', 'shield'],
    'puzzle_mechanics': ['piece', 'maze', 'lock', 'sequence', 'sliding_tile'],
    'programming': ['terminal', 'bug', 'database', 'code', 'build'],
    'robots': ['happy', 'damaged', 'charging', 'updating', 'standby'],
    'traffic': ['red_light', 'yellow_light', 'green_light', 'parking', 'stop'],
    'construction': ['brick', 'steel_beam', 'crane', 'building', 'demolition'],
    'exploration': ['compass', 'map', 'waypoint', 'telescope', 'trail'],
    'genetics': ['dna', 'cell', 'mutation', 'microscope', 'chromosome'],
    'theater': ['comedy', 'tragedy', 'curtain', 'stage', 'applause'],
    'objectives': ['locked', 'unlocked', 'completed', 'secret', 'streak'],
    'shipping': ['parcel', 'in_transit', 'courier', 'delivered', 'returned'],
    'natural_disasters': ['earthquake', 'tornado', 'volcano', 'flood', 'avalanche'],
}
COLORS = ['#55d8ee', '#fd7e83', '#ffc65e', '#86df9b', '#ba93ff',
          '#f58dc4', '#78aaff', '#f7a46d', '#56ddc1', '#d2ab67']
ANIMATIONS = ['magic_portal_open', 'shield_charge', 'robot_boot',
              'compass_spin', 'trophy_glint', 'parcel_open', 'construction_progress']


def shield(a, color, y=0):
    a.poly([(64,23+y),(99,35+y),(94,76+y),(83,92+y),(64,106+y),
            (45,92+y),(34,76+y),(29,35+y)], color, '#34466c', INK, 3)
    a.poly([(64,35+y),(86,43+y),(82,72+y),(64,90+y),(46,72+y),(42,43+y)],
           '#d7eaff', color, '#7895b6', 2)


def bolt(a, color):
    a.poly([(70,18),(33,68),(59,68),(50,109),(98,52),(70,52),(80,18)],
           WHITE, color, INK, 3)
    a.line([(69,28),(45,60),(60,60)], '#ffffff', 2)


def flame(a, color):
    a.poly([(65,17),(80,38),(77,51),(92,42),(105,70),(99,91),(83,106),
            (49,107),(30,91),(24,68),(39,47),(42,64),(55,50)],
           '#fff1aa', color, INK, 3)
    a.poly([(65,54),(81,77),(78,93),(66,101),(49,92),(47,79)], '#fff7b4', color)


def cross(a, color, x=64, y=64, r=25):
    d=r/3
    a.poly([(x-d,y-r),(x+d,y-r),(x+d,y-d),(x+r,y-d),(x+r,y+d),
            (x+d,y+d),(x+d,y+r),(x-d,y+r),(x-d,y+d),(x-r,y+d),
            (x-r,y-d),(x-d,y-d)], WHITE, color, INK, 2)


def lock(a, color, opened=False):
    x=17 if opened else 0
    a.rect((43+x,22,85+x,71),'#a6b8d5','#526583',INK,3,18)
    a.rect((52+x,32,76+x,62),'#23314c',None,INK,2,11)
    a.rect((32,54,96,103),WHITE,color,INK,3,10)
    a.ell((58,68,70,80),INK)
    a.poly([(62,77),(66,77),(69,90),(59,90)],INK)


def star(a, c, x=64, y=64, r=29):
    a.star(x,y,r,c)
    a.star(x,y,r*.44,WHITE)


def arrow(a, c, x=64, y=64):
    a.poly([(x-26,y+12),(x+2,y-14),(x-12,y-14),(x+23,y-34),
            (x+29,y+2),(x+17,y-5),(x-14,y+26)],WHITE,c,INK,3)


def robot(a, c, state, t=0):
    a.line([(64,32),(64,19)],'#a5b7d5',4)
    a.ell((57,12,71,26),WHITE,c,INK,2)
    a.rect((23,38,105,95),WHITE,c,INK,3,17)
    a.rect((32,48,96,83),'#20334c','#12243a',INK,2,10)
    if state=='damaged':
        a.line([(42,58),(51,69)],'#ff8290',4); a.line([(51,58),(42,69)],'#ff8290',4)
        a.line([(76,60),(86,67)],'#ff8290',4)
        a.line([(90,39),(85,48),(94,54)],'#fa7887',3)
    elif state=='standby':
        a.line([(41,65),(53,65)],c,4); a.line([(75,65),(87,65)],c,4)
    else:
        for x in (47,81):
            a.ell((x-6,57,x+6,70),WHITE,c)
        if state=='happy': a.line([(55,72),(64,77),(73,72)],c,3)
    a.rect((47,94,81,104),'#617a9f','#344867',INK,2,4)
    if state=='charging':
        a.rect((49,87,79,93),'#1c344b',None,None,r=3)
        a.rect((51,88,52+25*min(1,max(.08,t)),92),c,None,None,r=2)
    if state=='updating':
        for i in range(3): a.ell((53+i*8,88,57+i*8,92), c if i/3<=t else '#526685')


def box(a, c, opened=0):
    a.poly([(29,49),(64,33),(100,49),(65,67)],WHITE,c,INK,2)
    a.poly([(29,49),(65,67),(65,104),(29,85)],c,'#485273',INK,3)
    a.poly([(100,49),(65,67),(65,104),(100,85)],'#a3bed8',c,INK,3)
    a.poly([(49,40),(57,37),(91,54),(83,58)],'#ffe1a0','#cd9555',INK,1)
    if opened:
        h=25*opened
        a.poly([(29,49),(64,33),(64,33-h),(25,45-h)],WHITE,c,INK,2)
        a.poly([(64,33),(100,49),(105,45-h),(64,33-h)],c,'#647594',INK,2)
        a.star(64,27-h*.25,8,'#ffe38b')


def compass(a, c, t=0):
    a.ell((20,20,108,108),WHITE,c,INK,3)
    a.ell((28,28,100,100),'#304665','#17263f',INK,2)
    for i in range(12):
        th=i*TAU/12
        a.line([(64+29*math.sin(th),64+29*math.cos(th)),
                (64+33*math.sin(th),64+33*math.cos(th))],'#a9c5e0',2)
    th=t*TAU
    def rot(x,y):
        return (64+x*math.cos(th)-y*math.sin(th),64+x*math.sin(th)+y*math.cos(th))
    a.poly([rot(0,-29),rot(9,0),rot(0,29),rot(-9,0)],'#fff0ba',c,INK,2)
    a.poly([rot(0,-29),rot(9,0),rot(-9,0)],'#ff7a83','#bc3f60',INK,1)
    a.ell((60,60,68,68),WHITE)


def trophy(a,c,t=0):
    for x in (25,81):
        a.ell((x,33,x+22,65),c,'#b5762b',INK,2)
        a.ell((x+5,38,x+17,58),'#263654')
    a.poly([(38,26),(90,26),(85,60),(74,75),(54,75),(43,60)],WHITE,c,INK,3)
    a.rect((58,72,70,94),c,'#9b682a',INK,2,3)
    a.rect((42,92,86,103),c,'#9b682a',INK,2,4)
    star(a,'#ffe48c',64,47,12)
    if t: a.star(35+58*t,32+25*t,8*math.sin(math.pi*t),'#ffffff')


def draw(group, name, color, t=0):
    a=Art()
    a.plate(color)
    if group=='power_ups':
        if name=='shield': shield(a,color)
        elif name=='damage':
            star(a,color,r=39); bolt(a,'#ffb75d')
        elif name=='speed':
            for x in (25,47,69):
                a.poly([(x,35),(x+17,35),(x+39,64),(x+17,93),(x,93),(x+22,64)],WHITE,color,INK,2)
        elif name=='heal': cross(a,color,r=34)
        else:
            a.ell((29,27,99,89),WHITE,color,INK,3)
            a.rect((43,69,85,101),color,'#665181',INK,2,6)
            for x in (46,72): a.ell((x,46,x+13,61),INK)
            a.poly([(64,59),(58,69),(70,69)],INK)
            for x in (53,63,73): a.line([(x,84),(x,99)],INK,2)
    elif group=='magic_runes':
        a.ell((25,25,103,103),'#324765','#1c2943',color,3)
        for i in range(8):
            th=i*TAU/8
            a.ell((61+37*math.cos(th),61+37*math.sin(th),
                   67+37*math.cos(th),67+37*math.sin(th)),color)
        if name=='fire': flame(a,color)
        elif name=='lightning': bolt(a,color)
        elif name=='ice':
            for i in range(6):
                th=i*TAU/6; x=64+25*math.sin(th); y=64+25*math.cos(th)
                a.line([(64,64),(x,y)],WHITE,4)
                a.line([(x-9*math.sin(th+.8),y-9*math.cos(th+.8)),(x,y),
                        (x-9*math.sin(th-.8),y-9*math.cos(th-.8))],color,3)
        elif name=='poison':
            a.poly([(64,34),(89,73),(85,89),(72,97),(55,97),(41,86),(39,73)],WHITE,color,INK,2)
            a.ell((50,73,58,81),INK); a.ell((70,73,78,81),INK)
        else:
            a.ell((38,34,89,94),WHITE,color,INK,2)
            a.ell((53,27,96,78),'#273653','#19243d')
            a.star(82,80,8,color)
    elif group=='fantasy_weapons':
        if name in ('sword','axe','hammer','staff'):
            a.line([(35,101),(88,37)],'#122039',12)
            a.line([(35,101),(88,37)],'#b67d50',7)
            a.ell((28,94,42,108),WHITE,color,INK,2)
        if name=='sword':
            a.poly([(48,76),(79,31),(104,20),(93,49),(58,85)],WHITE,color,INK,3)
            a.line([(59,74),(93,32)],'#ffffff',2)
            a.line([(39,68),(70,93)],'#ffd37c',7)
        elif name=='axe':
            a.poly([(69,43),(83,25),(105,22),(108,48),(96,66),(79,69)],WHITE,color,INK,3)
            a.line([(93,29),(100,42),(95,55)],WHITE,2)
        elif name=='hammer':
            a.poly([(57,35),(76,17),(111,46),(91,65)],WHITE,color,INK,3)
            a.line([(67,33),(94,54)],'#e4f2ff',3)
        elif name=='staff':
            a.ell((72,18,106,52),WHITE,color,INK,3); star(a,color,89,35,13)
        elif name=='bow':
            a.line([(37,24),(59,30),(81,49),(92,73),(90,104)],'#b97d4b',9)
            a.line([(37,24),(90,104)],WHITE,2)
            a.line([(30,93),(101,28)],color,4)
            a.poly([(101,28),(89,31),(100,41)],WHITE,color,INK,1)
    elif group=='armor':
        if name=='shield': shield(a,color)
        elif name=='helmet':
            a.ell((28,23,100,100),WHITE,color,INK,3)
            a.poly([(31,59),(96,59),(89,91),(67,106),(39,92)],color,'#394e70',INK,3)
            a.rect((36,54,92,69),'#1c2b43',None,INK,2,5)
            a.line([(64,27),(64,54)],'#f5de9f',5)
        elif name=='chestplate':
            a.poly([(38,25),(52,31),(64,40),(76,31),(90,25),(105,42),(91,57),
                    (88,98),(64,107),(40,98),(37,57),(23,42)],WHITE,color,INK,3)
            a.line([(43,57),(64,65),(85,57)],'#536f95',3)
            a.line([(47,78),(64,84),(81,78)],'#536f95',3)
        elif name=='gloves':
            a.poly([(34,74),(27,50),(34,45),(44,58),(41,31),(49,27),(57,48),
                    (56,23),(65,22),(70,48),(75,28),(83,30),(83,54),(93,43),
                    (101,49),(92,77),(79,94),(46,94)],WHITE,color,INK,3)
            a.rect((41,85,85,105),color,'#435579',INK,2,5)
        else:
            a.poly([(43,24),(79,24),(76,65),(97,76),(108,88),(104,101),
                    (35,101),(29,88),(39,62)],WHITE,color,INK,3)
            a.rect((31,93,107,105),'#3c506f',None,INK,2,4)
            a.line([(43,44),(76,44)],'#e2efff',4)
    elif group=='puzzle_mechanics':
        if name=='piece':
            a.rect((31,34,96,99),WHITE,color,INK,3,9)
            a.ell((50,20,76,45),WHITE,color,INK,2)
            a.ell((83,52,109,78),WHITE,color,INK,2)
            a.ell((20,52,43,78),'#263654',None,INK,2)
        elif name=='maze':
            a.rect((24,24,104,104),'#314965','#182a43',color,3,8)
            for pts in [[(36,91),(36,37),(91,37),(91,89),(51,89),(51,51),(77,51),(77,75),(64,75),(64,64)]]:
                a.line(pts,WHITE,4)
        elif name=='lock': lock(a,color)
        elif name=='sequence':
            for i in range(3):
                x=23+i*29
                a.rect((x,42,x+24,84),WHITE,color,INK,2,6)
                a.text((x+12,63),str(i+1),17,INK)
        else:
            for i in range(4):
                x=28+(i%2)*37;y=28+(i//2)*37
                if i==1: continue
                a.rect((x,y,x+33,y+33),WHITE,color,INK,2,5)
                a.text((x+16,y+16),str(i+1),17,INK)
    elif group=='programming':
        if name in ('terminal','code'):
            a.rect((20,28,108,99),'#344d6a','#172840',INK,3,10)
            a.line([(24,43),(104,43)],color,3)
            for x in (30,39,48): a.ell((x,33,x+4,37),WHITE)
            if name=='terminal':
                a.line([(35,56),(47,65),(35,74)],color,4)
                a.line([(55,75),(77,75)],WHITE,4)
            else:
                a.line([(47,53),(33,66),(47,79)],color,4)
                a.line([(81,53),(95,66),(81,79)],color,4)
                a.line([(70,52),(57,80)],WHITE,4)
        elif name=='bug':
            for y in (45,64,83):
                a.line([(29,y-8),(44,y),(84,y),(99,y-8)],color,4)
            a.ell((43,31,85,99),WHITE,color,INK,3)
            a.line([(64,43),(64,96)],INK,3)
            a.ell((48,23,80,49),color,'#405474',INK,2)
        elif name=='database':
            a.rect((29,38,99,90),WHITE,color,INK,3,10)
            for y in (34,52,71,86):
                a.ell((29,y,99,y+21),WHITE,color,INK,2)
            for y in (61,79,94): a.ell((83,y,89,y+6),'#6bffb5')
        else:
            a.rect((25,35,103,97),WHITE,color,INK,3,8)
            a.line([(25,50),(103,50)],'#617a9c',3)
            a.line([(46,72),(58,84),(82,59)],INK,5)
    elif group=='robots': robot(a,color,name,t)
    elif group=='traffic':
        if name.endswith('_light'):
            a.rect((43,15,85,113),'#48617d','#1b2b42',INK,3,12)
            for n,y,c in [('red_light',34,'#ff687c'),('yellow_light',64,'#ffd15e'),('green_light',94,'#5de3a1')]:
                a.ell((51,y-11,77,y+11),WHITE if n==name else '#465875',c if n==name else '#263751',INK,2)
        elif name=='parking':
            a.rect((27,22,101,106),WHITE,'#3879da',INK,3,12)
            a.text((64,64),'P',56,WHITE)
        else:
            a.poly([(47,23),(81,23),(105,47),(105,81),(81,105),(47,105),(23,81),(23,47)],
                   WHITE,'#d94c61',INK,3)
            a.text((64,64),'STOP',19,WHITE)
    elif group=='construction':
        if name=='brick':
            for row in range(3):
                for col in range(2):
                    x=24+col*40;y=30+row*23
                    a.rect((x,y,x+38,y+21),WHITE,color,INK,2,4)
        elif name=='steel_beam':
            a.poly([(24,32),(96,32),(104,42),(76,42),(76,84),(104,84),(104,96),
                    (24,96),(24,84),(52,84),(52,42),(24,42)],WHITE,color,INK,3)
        elif name=='crane':
            a.line([(43,104),(43,27),(94,38),(43,38)],color,6)
            a.line([(43,43),(56,55),(43,67),(56,80),(43,94)],WHITE,3)
            a.line([(91,38),(91,71)],WHITE,3)
            a.rect((83,70,99,84),WHITE,color,INK,2,3)
            a.rect((27,101,60,108),color,'#455977',INK,2,3)
        elif name=='building':
            a.rect((31,22,97,106),WHITE,color,INK,3,6)
            for x in (41,57,73):
                for y in (35,52,69): a.rect((x,y,x+9,y+11),'#314766',None,None,r=2)
            a.rect((55,88,73,106),'#314766',None,INK,2,3)
        else:
            a.poly([(29,94),(37,68),(49,81),(61,62),(72,83),(86,70),(104,95)],
                   WHITE,color,INK,3)
            for x,y in [(38,36),(66,28),(89,43)]: a.star(x,y,9,color)
    elif group=='exploration':
        if name=='compass': compass(a,color,t)
        elif name=='map':
            a.poly([(23,36),(49,25),(79,37),(105,26),(105,91),(79,103),(49,91),(23,103)],
                   WHITE,color,INK,3)
            a.line([(49,26),(49,91)],'#55789d',2); a.line([(79,37),(79,103)],'#55789d',2)
            a.line([(33,77),(48,62),(66,74),(91,49)],'#3e846d',4)
        elif name=='waypoint':
            a.ell((35,19,93,78),WHITE,color,INK,3)
            a.poly([(37,56),(91,56),(64,109)],color,'#485678',INK,2)
            a.ell((51,35,77,61),'#283a55',None,INK,2)
        elif name=='telescope':
            a.poly([(24,52),(83,27),(98,57),(39,82)],WHITE,color,INK,3)
            a.ell((82,26,103,59),'#b2f6ff','#378cc6',INK,2)
            a.line([(64,69),(64,88),(44,106)],'#adc3db',5)
            a.line([(64,88),(84,106)],'#adc3db',5)
        else:
            a.line([(31,96),(47,71),(73,79),(96,43)],color,4)
            for x,y in [(31,96),(47,71),(73,79),(96,43)]: a.ell((x-6,y-6,x+6,y+6),WHITE,color,INK,2)
    elif group=='genetics':
        if name=='dna':
            for y in range(28,101,9):
                x=22*math.sin((y-28)*TAU/68)
                a.line([(64-x,y),(64+x,y)],WHITE,3)
            for sign in (-1,1):
                a.line([(64+sign*22*math.sin((y-28)*TAU/68),y) for y in range(25,105,2)],
                       color if sign==1 else '#f992b9',5)
        elif name=='cell':
            a.ell((23,23,105,105),WHITE,color,INK,3)
            a.ell((43,43,77,78),'#d7c6ff','#875acb',INK,2)
            for x,y in [(35,63),(79,39),(80,79),(49,88)]: a.ell((x,y,x+10,y+6),color,None,INK,1)
        elif name=='mutation':
            a.line([(43,25),(77,101)],color,11); a.line([(78,25),(44,101)],'#f992b9',11)
            a.star(89,39,15,'#ffe48a')
        elif name=='microscope':
            a.line([(77,39),(90,51),(91,79),(77,94),(52,96)],color,9)
            a.poly([(40,30),(58,21),(76,58),(58,67)],WHITE,color,INK,3)
            a.line([(39,75),(68,75)],WHITE,5)
            a.rect((31,97,98,106),color,'#53688b',INK,2,4)
        else:
            for x in (47,81):
                a.line([(x-13,24),(x+11,64),(x-13,103)],color,12)
                a.line([(x+13,24),(x-11,64),(x+13,103)],'#f6a0cd',12)
    elif group=='theater':
        if name in ('comedy','tragedy'):
            a.ell((28,23,100,102),WHITE,color,INK,3)
            for x in (42,73):
                a.ell((x,44,x+13,54),INK)
            pts=[(43,70),(52,80),(64,84),(76,80),(85,70)] if name=='comedy' else [(43,83),(52,73),(64,69),(76,73),(85,83)]
            a.line(pts,INK,4)
        elif name=='curtain':
            a.rect((23,22,105,105),'#ffe3a2',color,INK,3,6)
            for side in (-1,1):
                x=64+side*40
                a.poly([(x,24),(64+side*7,24),(64+side*15,60),(64+side*32,71),
                        (64+side*17,103),(x,103)],WHITE,color,INK,2)
        elif name=='stage':
            a.poly([(28,79),(99,79),(108,99),(20,99)],WHITE,color,INK,3)
            a.line([(64,29),(64,79)],'#a8bedc',5)
            a.ell((56,20,72,43),WHITE,color,INK,2)
        else:
            a.poly([(30,78),(35,50),(43,49),(47,64),(48,34),(55,33),(59,55),
                    (63,29),(71,31),(71,57),(78,38),(86,42),(83,65),(93,53),
                    (100,59),(91,84),(74,101),(49,99)],WHITE,color,INK,3)
            a.star(27,30,9,'#ffe59c'); a.star(101,26,8,'#ffe59c')
    elif group=='objectives':
        if name in ('locked','unlocked'): lock(a,color,name=='unlocked')
        elif name=='completed':
            a.ell((25,25,103,103),WHITE,color,INK,3)
            a.line([(40,64),(57,81),(89,45)],INK,7)
        elif name=='secret':
            a.poly([(64,19),(101,42),(97,82),(64,108),(31,82),(27,42)],WHITE,color,INK,3)
            a.text((64,62),'?',49,INK)
        else: flame(a,color)
    elif group=='shipping':
        if name=='parcel': box(a,color)
        elif name=='in_transit':
            a.rect((20,40,73,86),WHITE,color,INK,3,5)
            a.poly([(73,52),(91,52),(107,69),(107,86),(73,86)],WHITE,color,INK,2)
            for x in (38,90): a.ell((x-11,77,x+11,99),'#8398b3','#25374f',INK,2)
        elif name=='courier':
            a.ell((45,21,79,54),WHITE,color,INK,2)
            a.poly([(37,96),(42,62),(61,53),(82,62),(92,96)],WHITE,color,INK,3)
            a.rect((57,71,95,98),'#ffe2a0','#c78b4e',INK,2,4)
        elif name=='delivered':
            box(a,color); a.ell((77,74,108,105),'#91edac','#39a66d',INK,2)
            a.line([(84,89),(90,96),(101,83)],INK,3)
        else:
            box(a,color); a.line([(86,32),(65,22),(48,32)],WHITE,4)
            a.poly([(48,32),(51,19),(61,32)],WHITE,color,INK,1)
    elif group=='natural_disasters':
        if name=='earthquake':
            a.poly([(22,84),(48,70),(59,84),(73,63),(106,80),(106,101),(22,101)],
                   WHITE,color,INK,3)
            a.line([(65,48),(57,69),(72,69),(61,96)],'#ffca75',4)
        elif name=='tornado':
            for i in range(7):
                w=76-i*9;y=25+i*11
                a.ell((64-w/2,y,64+w/2,y+14),WHITE,color,INK,2)
        elif name=='volcano':
            a.poly([(20,102),(46,46),(62,53),(80,45),(108,102)],'#bba29a','#54536e',INK,3)
            a.poly([(46,46),(62,53),(80,45),(91,70),(75,65),(70,82),(57,63)],WHITE,'#ef744d',INK,2)
            a.star(62,30,12,'#ffb65c')
        elif name=='flood':
            a.poly([(38,62),(64,38),(90,62),(90,91),(38,91)],WHITE,'#8e9eb9',INK,2)
            for y in (75,89,102):
                a.line([(x,y+4*math.sin(x/8)) for x in range(23,107,3)],color,5)
        else:
            a.poly([(20,97),(52,33),(68,52),(80,38),(108,97)],WHITE,color,INK,3)
            a.poly([(39,59),(52,33),(68,52),(59,58),(51,50)],WHITE,'#bce3ff',INK,2)
            a.poly([(29,99),(49,69),(60,80),(73,64),(99,99)],WHITE,'#93c4e5',INK,2)
    return a


def animation(name,t):
    ease=(1-math.cos(TAU*t))/2
    if name=='magic_portal_open':
        a=Art(); a.plate('#a37bff')
        a.ell((25,19,103,109),'#6748b6','#34265c',INK,3)
        w=3+31*ease
        a.ell((64-w,27,64+w,101),'#b8f5ff','#7555e1','#d5a5ff',2)
        for i in range(5):
            th=TAU*(t+i/5)
            a.star(64+w*.65*math.cos(th),64+28*math.sin(th),5,'#fff2b0')
    elif name=='shield_charge':
        a=Art(); a.plate('#48c9ee'); shield(a,'#64d9ff')
        y=87-48*ease
        a.line([(44,y),(84,y)],'#c0ffff',4)
        for i in range(3): a.star(42+i*20,94-50*((t+i/3)%1),5,'#c0ffff')
    elif name=='robot_boot':
        a=Art(); a.plate('#66e0c3'); robot(a,'#66e0c3','charging',ease)
        a.ell((57,12,71,26),WHITE,'#6affb7' if ease>.3 else '#647995',INK,2)
        if ease>.6: a.star(105,28,8*ease,'#8dffd4')
    elif name=='compass_spin':
        a=Art(); a.plate('#f4bd63'); compass(a,'#f4bd63',t)
    elif name=='trophy_glint':
        a=Art(); a.plate('#f4bd63'); trophy(a,'#f5c45b',t)
    elif name=='parcel_open':
        a=Art(); a.plate('#f0a36f'); box(a,'#e9ad70',ease)
    else:
        a=Art(); a.plate('#65cfac')
        a.rect((18,52,110,78),'#273c56',None,INK,2,8)
        a.rect((21,55,24+82*ease,75),'#a3f6c6','#38a980',None,r=5)
        a.text((64,39),str(round(ease*100))+'%',16,WHITE)
        a.line([(27,92),(101,92)],'#9cb5d3',4)
    return a.finish()


def save_animation(frames, path):
    # A shared palette prevents flicker between frames.
    sample=Image.new('RGB',(128*4,128*4))
    for i, frame in enumerate(frames):
        sample.paste(frame.convert('RGB'),((i%4)*128,(i//4)*128))
    palette=sample.quantize(colors=192)
    indexed=[f.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    indexed[0].save(path,save_all=True,append_images=indexed[1:],duration=85,loop=0,disposal=2)


def main():
    for gi,(group,names) in enumerate(GROUPS.items()):
        folder=ROOT/group; folder.mkdir(exist_ok=True)
        for ni,name in enumerate(names):
            color=COLORS[(gi*3+ni*7)%len(COLORS)]
            draw(group,name,color).finish().save(folder/(name+'.png'),optimize=True)
    folder=ROOT/'animations'; folder.mkdir(exist_ok=True)
    for name in ANIMATIONS:
        save_animation([animation(name,i/16) for i in range(16)],folder/(name+'.gif'))
    print('Created',sum(map(len,GROUPS.values())),'PNGs and',len(ANIMATIONS),'GIFs')


if __name__=='__main__':
    main()
