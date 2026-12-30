#!/usr/bin/env python3
"""Draw original Discord bot collections and render sourced platform marks."""
from pathlib import Path
import math, os, shutil, subprocess, tempfile
from PIL import Image, ImageDraw
from game_assets import Art, cubic, heart_points, INK, WHITE
from adventure_assets import base, glow, leaf, gif, TAU

ROOT=Path(__file__).resolve().parents[1]
GROUPS={
 'crafting':['anvil','furnace','workbench','hammer','ingot','recipe','materials','craft_complete'],
 'dungeons':['stone_door','open_door','trap','secret_room','boss_gate','key','torch','treasure_room'],
 'guilds':['banner','crest','alliance','territory','leader','rival','guild_hall','standard'],
 'trading':['offer','exchange','market','price_up','price_down','sale','trade_complete','auction'],
 'rhythm_games':['note','double_note','perfect','great','miss','combo','beat','rhythm_bar'],
 'puzzle_games':['tile_red','tile_blue','tile_green','sliding_tile','switch_on','switch_off','maze','puzzle_key'],
 'voice_channels':['microphone','muted','headphones','volume_low','volume_high','streaming','connection','voice_active'],
 'art_studio':['brush','palette','pencil','canvas','paint_bucket','eraser','color_wheel','paint_splash'],
 'biomes':['desert','tundra','swamp','magic_forest','volcano','savanna','ocean','canyon'],
 'tournaments':['bronze_cup','silver_cup','gold_cup','qualify','eliminated','bracket','champion','medal']
}
ANIMATIONS={
 'crafting':['furnace','craft_complete'],'dungeons':['stone_door','torch'],
 'guilds':['banner','alliance'],'trading':['exchange','trade_complete'],
 'rhythm_games':['combo','rhythm_bar'],'puzzle_games':['sliding_tile','switch_on'],
 'voice_channels':['voice_active','connection'],'art_studio':['paint_splash','color_wheel'],
 'biomes':['volcano','magic_forest'],'tournaments':['gold_cup','champion']
}

def pixel(im):
    return im.resize((32,32),Image.Resampling.NEAREST).resize((128,128),Image.Resampling.NEAREST)

def forge(n,t):
    a=base('plain')
    if n=='anvil':
        a.poly([(18,45),(104,45),(111,52),(94,64),(79,68),(77,83),(94,91),(94,101),(35,101),(35,91),(52,82),(51,66),(32,62)],'#b9cad5','#51677d',INK,3)
        a.line([(30,49),(98,49)],'#ecf6f7',3)
    elif n=='furnace':
        a.rect((22,25,106,108),'#a7a5a4','#535b68',INK,3,7)
        for y in (40,58,77,94):a.line([(24,y),(104,y)],'#676e78',2)
        a.rect((34,54,94,99),'#30394a','#222936',INK,3,6)
        for i in range(3):
            x=43+i*15;y=68+3*math.sin(TAU*t+i)
            a.poly([(x,92),(x-4,83),(x+3,y),(x+7,80),(x+12,88),(x+8,95)],'#ffe985','#e45a31',INK,1)
        a.rect((43,17,85,32),'#8f999f','#525e6c',INK,2,2)
    elif n=='workbench':
        a.poly([(18,45),(78,30),(109,44),(48,62)],'#e4b575','#ae6e3c',INK,2)
        a.poly([(18,45),(48,62),(48,79),(18,62)],'#c68c50','#89552f',INK,2)
        a.poly([(48,62),(109,44),(109,60),(48,79)],'#b97a3e','#784623',INK,2)
        for x in (29,84):a.poly([(x,68),(x+11,72),(x+11,103),(x,99)],'#c98c51','#84532d',INK,2)
        a.line([(37,46),(74,37),(93,43)],'#f1d29a',2)
    elif n=='hammer':
        a.line([(36,105),(77,49)],'#61402a',11);a.line([(36,103),(78,48)],'#c08b50',6)
        a.poly([(48,36),(74,19),(105,39),(103,53),(83,66),(52,49)],'#c9d7dd','#66798c',INK,3)
    elif n=='ingot':
        a.poly([(21,74),(41,43),(90,36),(108,59),(101,88),(49,102)],'#ffe797','#bd8027',INK,3)
        a.poly([(21,74),(49,83),(108,59),(90,36),(41,43)],'#fff0ac','#e5b34d',INK,2)
        a.line([(43,49),(81,43)],'#fff5cd',3)
    elif n=='recipe':
        a.rect((28,20,99,108),'#f4dfaa','#c39b65',INK,3,6)
        a.poly([(78,20),(99,41),(78,41)],'#d6b47d','#a47a4e',INK,2)
        for y in (49,62,75,88):a.line([(39,y),(83,y)],'#80674d',2)
        a.star(46,34,8,'#cc8142')
    elif n=='materials':
        for x,y,c in [(30,66,'#a4b9ca'),(55,43,'#e1ba62'),(70,74,'#70bca4')]:
            a.poly([(x,y),(x+10,y-12),(x+31,y-7),(x+36,y+11),(x+15,y+20),(x,y+11)],c,'#53677c',INK,2)
    else:
        a.star(64,64,43*(.9+.08*math.sin(TAU*t)),'#f3c55b')
        a.line([(42,65),(56,80),(87,47)],'#fff2ba',8)
    return pixel(a.finish())

def dungeon(n,t):
    a=base('plain')
    if n in ('stone_door','open_door','boss_gate'):
        a.rect((24,23,104,108),'#9aabc0','#52657c',INK,3,20)
        a.rect((35,33,93,105),'#26344c','#151d31',INK,2,15)
        for x,y in [(26,48),(26,68),(26,88),(93,48),(93,68),(93,88)]:
            a.rect((x,y,x+12,y+15),'#9aabc0','#64778b',INK,1,3)
        p=(1-math.cos(TAU*t))/2 if n=='stone_door' else (1 if n=='open_door' else 0)
        x=36+43*p
        a.poly([(x,43),(91,37),(91,103),(x,103)],'#b18b67','#674632',INK,2)
        for y in (55,76,94):a.line([(x+2,y),(89,y-3)],'#554333',2)
        a.ell((x+4,70,x+10,77),'#f7d174','#a67b36',INK,1)
        if n=='boss_gate':a.star(64,48,10,'#e581a4')
    elif n=='trap':
        a.poly([(20,85),(65,66),(109,83),(65,106)],'#8d9eb0','#4d6074',INK,2)
        for x,y in [(37,82),(53,76),(69,74),(84,80),(57,92),(76,92)]:
            a.poly([(x-6,y+5),(x,y-23),(x+7,y+5)],'#d7e5ed','#657f98',INK,1)
    elif n=='secret_room':
        a.rect((23,24,105,107),'#9caec0','#536779',INK,3,6)
        for y in (44,62,80,98):a.line([(25,y),(103,y)],'#52677a',2)
        a.rect((44,47,83,103),'#34455d','#1b293e',INK,2,4);a.star(64,67,12,'#cfb0ff')
    elif n=='key':
        a.ell((25,24,66,65),'#ffe197','#bf8535',INK,3)
        d=ImageDraw.Draw(a.im);d.ellipse(a.box((36,35,55,54)),fill=(0,0,0,0))
        a.line([(60,59),(101,99)],'#d9aa53',9)
        a.line([(82,82),(94,70)],'#d9aa53',7)
        a.line([(94,94),(106,82)],'#d9aa53',7)
    elif n=='torch':
        a.line([(43,108),(68,57)],'#8d613d',10)
        a.poly([(55,62),(45,47),(56,30),(63,38),(72,16+3*math.sin(TAU*t)),(83,38),(82,54),(71,66)],'#ffd971','#eb5937',INK,2)
        a.poly([(60,56),(58,45),(68,33),(72,49),(68,59)],'#fff2a1','#f5a735')
    else:
        a.poly([(18,72),(64,49),(110,70),(65,100)],'#826449','#4e3629',INK,2)
        a.poly([(18,72),(65,100),(65,112),(18,87)],'#a8784f','#62452e',INK,2)
        a.poly([(65,100),(110,70),(110,84),(65,112)],'#89613f','#543b2b',INK,2)
        for x,y in [(40,68),(54,62),(66,73),(78,64)]:a.ell((x,y,x+14,y+7),'#ffe38b','#c58b32',INK,1)
    return a.finish()

def shield_shape(a,c1,c2):
    a.poly([(25,29),(64,20),(103,29),(98,69),(83,91),(64,107),(44,92),(30,70)],c1,c2,INK,3)

def guild(n,t):
    a=base('plain');c1,c2=('#e2a35a','#8e493c') if n in ('rival','territory') else ('#9d9cf6','#5146a7')
    if n in ('banner','standard','rival'):
        a.line([(30,109),(30,20)],'#b48c56',6);a.star(30,17,7,'#f4d288')
        w=3*math.sin(TAU*t)
        if n=='standard':
            a.poly([(33,25),(98,25+w),(98,72+w),(67,106+w),(33,72)],c1,c2,INK,2)
            a.line([(35,32),(96,32+w)],'#f4d388',3)
        else:
            a.poly([(33,25),(98,25+w),(96,78+w),(65,95+w),(33,81)],c1,c2,INK,2)
        a.star(65,53,16,'#f4d388')
    elif n in ('crest','leader'):
        shield_shape(a,c1,c2);a.star(64,60,21,'#f6d582')
        if n=='leader':a.poly([(38,26),(41,13),(54,21),(64,9),(75,21),(87,13),(90,26)],'#fce19c','#c78f40',INK,2)
    elif n=='alliance':
        for x,y in [(43,55),(85,55)]:
            a.ell((x-19,y-22,x+19,y+22),c1,c2,INK,2)
        a.line([(49,54),(64,64+2*math.sin(TAU*t)),(79,54)],'#f1d69b',8)
    elif n=='territory':
        a.poly([(19,89),(38,39),(54,55),(72,27),(108,80),(86,102),(46,105)],'#b3b0a7','#6d727a',INK,2)
        a.line([(70,72),(70,27)],'#b89459',4);a.poly([(72,27),(100,35),(72,47)],c1,c2,INK,1)
    else:
        a.rect((27,50,101,104),c1,c2,INK,2,3)
        a.poly([(19,51),(64,20),(109,51)],'#e2b875','#a86d3d',INK,2)
        a.rect((53,73,75,104),'#624b3a','#41352f',INK,2,5)
        for x in (35,80):a.rect((x,61,x+12,76),'#f3d994','#ba8845',INK,1,2)
    return a.finish()

def trade(n,t):
    a=base('plain')
    if n=='offer':
        a.rect((22,25,81,94),'#f8e5b7','#cba675',INK,2,5)
        for y in (42,54,66):a.line([(32,y),(65,y)],'#967955',2)
        a.ell((64,61,106,103),'#ffe197','#bf8535',INK,2)
        a.text((85,82),'$',20,'#9b6828')
    elif n in ('exchange','trade_complete'):
        for x,y,col in [(39,49,'#7bcce6'),(86,78,'#f0bd60')]:
            a.ell((x-17,y-17,x+17,y+17),col,'#866448',INK,2)
            a.star(x,y,9,'#fff0bb')
        a.line([(35,82),(56,92),(75,93)],'#68bc9b',5)
        a.line([(92,43),(72,32),(53,32)],'#68bc9b',5)
        a.poly([(75,93),(66,86),(66,100)],'#68bc9b')
        a.poly([(53,32),(62,25),(62,39)],'#68bc9b')
        if n=='trade_complete':a.star(102,24,9,'#ffe092')
    elif n in ('price_up','price_down','sale'):
        up=n!='price_down';col='#53bf89' if up else '#ea6774'
        a.ell((24,39,88,103),'#ffdf87','#c28830',INK,3)
        a.text((56,70),'$',28,'#9b6828')
        pts=[(76,51),(76,32),(66,32),(90,14),(113,32),(102,32),(102,51)]
        if not up:pts=[(x,66-y+14) for x,y in pts]
        a.poly(pts,col,'#487c65' if up else '#a63e50',INK,2)
        if n=='sale':a.text((90,31),'%',14,WHITE)
    elif n=='market':
        a.rect((25,52,103,103),'#d0a273','#92633f',INK,2,4)
        for i in range(5):
            x=20+i*18
            a.poly([(x+6,30),(x+24,30),(x+19,56),(x,56)],'#e97271' if i%2 else '#fff0bd',o=INK,w=1)
        a.rect((44,69,80,101),'#5889a1','#345669',INK,2,3)
    else:
        a.line([(27,97),(76,48)],'#95643c',10)
        a.poly([(49,35),(70,15),(95,40),(75,61)],'#d5a467','#82502e',INK,3)
        a.line([(72,104),(109,104)],'#bd8850',7)
    return a.finish()

def rhythm(n,t):
    a=base('neon','#7742b0');c='#61e4e6'
    if n in ('note','double_note'):
        a.ell((27,79,55,100),'#a5fbff','#39a6dc',INK,2)
        a.line([(53,87),(53,30),(91,22)],c,6)
        if n=='double_note':
            a.line([(91,22),(91,77)],c,6);a.ell((65,70,94,92),'#c4a0ff','#7654d1',INK,2)
    elif n in ('perfect','great','miss','combo'):
        c={'perfect':'#fbe084','great':'#70e1bd','miss':'#fa7185','combo':'#bb9bff'}[n]
        a.star(64,60,42*(.94+.06*math.sin(TAU*t)),c)
        a.rect((21,51,107,79),'#333360','#22254b',c,2,6)
        a.text((64,65),{'perfect':'PERFECT','great':'GREAT','miss':'MISS','combo':str(2+int(t*8))+'x'}[n],15,c)
    elif n=='beat':
        a.line([(15,70),(34,70),(43,46),(54,91),(67,29),(80,81),(91,60),(113,60)],c,5)
    else:
        a.rect((17,49,111,79),'#37385d','#222445','#8c82dc',2,9)
        w=8+int(70*(1-math.cos(TAU*t))/2)
        a.rect((23,55,23+w,73),'#64eff0','#9c75f8',None,r=5)
        for x in range(34,105,14):a.line([(x,53),(x,75)],'#5d5888',1)
    return a.finish()

def puzzle(n,t):
    a=base('plain')
    if n.startswith('tile_') or n=='sliding_tile':
        colors={'tile_red':('#ff8c90','#bd3d54'),'tile_blue':('#7bdcff','#3676c5'),
                'tile_green':('#a3e57c','#47945d'),'sliding_tile':('#be9dff','#7952c1')}
        c,b=colors[n];dx=5*math.sin(TAU*t) if n=='sliding_tile' else 0
        a.rect((28+dx,25,100+dx,105),b,'#30384e',INK,2,7)
        a.rect((28+dx,20,100+dx,96),c,b,INK,3,7)
        a.star(64+dx,58,17,'#fff0c7')
    elif n.startswith('switch_'):
        on=n=='switch_on';p=(1-math.cos(TAU*t))/2 if on else 0
        a.rect((20,41,108,87),'#4ea679' if on else '#68768a','#314859',INK,3,22)
        x=77-30*p if on else 49
        a.ell((x-16,46,x+16,79),'#f6edce','#afc0c8',INK,2)
    elif n=='maze':
        a.rect((20,20,108,108),'#9ebed2','#647f98',INK,3,6)
        for p in [[(32,32),(60,32),(60,48),(44,48),(44,67),(74,67)],
                  [(76,32),(94,32),(94,54),(78,54)],[(33,87),(59,87),(59,76)],[(74,94),(95,94),(95,72)]]:
            a.line(p,'#344e67',5)
    else:
        a.poly([(22,39),(56,39),(56,24),(76,24),(76,39),(105,39),(105,67),(92,67),(92,87),(105,87),(105,105),(22,105)],'#f7ce77','#cd8544',INK,3)
        a.star(59,73,13,'#fff0bb')
    return pixel(a.finish())

def voice(n,t):
    a=base('plain')
    if n in ('microphone','muted','voice_active'):
        a.rect((48,19,80,75),'#a7cbe1','#527e9f',INK,3,15)
        for y in (34,43,52):a.line([(55,y),(73,y)],'#395b78',2)
        a.line(cubic((36,54),(34,93),(94,93),(92,54)),'#90b4cb',4)
        a.line([(64,84),(64,101),(47,103),(81,103)],'#90b4cb',4)
        if n=='muted':a.line([(28,24),(100,100)],'#eb6371',6)
        if n=='voice_active':
            for i in range(3):
                h=5+9*abs(math.sin(TAU*t+i));a.line([(17+i*9,55-h),(17+i*9,55+h)],'#4fc8a0',3)
    elif n=='headphones':
        a.line(cubic((24,64),(24,7),(104,7),(104,64)),'#78a5c7',8)
        for x in (21,82):a.rect((x,53,x+25,94),'#a8cbe2','#547e9f',INK,2,9)
    elif n.startswith('volume'):
        a.poly([(22,49),(39,49),(61,30),(61,98),(39,79),(22,79)],'#b8d5e5','#5f8ca9',INK,2)
        for i in range(1 if n=='volume_low' else 3):
            x=72+i*12;a.line(cubic((x,47-i*8),(x+12,57),(x+12,71),(x,81+i*8)),'#4ba9d5',3)
    elif n=='streaming':
        a.rect((19,26,109,91),'#819dbb','#465f7e',INK,3,7)
        a.poly([(54,39),(54,78),(82,58)],'#79e4bb','#32a77d',INK,2)
        a.line([(64,91),(64,104),(42,105),(86,105)],'#728fa9',4)
    else:
        for i in range(4):
            h=10+i*15;x=24+i*22
            a.rect((x,104-h,x+15,104),'#67caa6','#288963',INK,2,4)
        a.star(101,24,8*(.8+.2*math.sin(TAU*t)),'#8de6bd')
    return a.finish()

def art(n,t):
    a=base('cartoon')
    if n=='brush':
        a.line([(34,103),(76,52)],'#9a5c37',11)
        a.poly([(64,55),(75,35),(92,48),(81,66)],'#c4d2d7','#718696',INK,2)
        a.poly([(75,35),(91,20),(108,17),(104,40),(92,48)],'#e75f86','#a73c78',INK,2)
    elif n=='palette':
        a.poly(cubic((22,62),(19,18),(93,15),(106,50))+cubic((106,50),(117,72),(93,78),(81,75))
               +cubic((81,75),(70,75),(86,102),(57,106))+cubic((57,106),(34,109),(20,87),(22,62)),
               '#f4d39b','#bc8251',INK,3)
        for x,y,c in [(39,48,'#ec6480'),(59,36,'#e5ad39'),(82,40,'#68b783'),(37,71,'#5ca9df'),(53,91,'#a877d9')]:
            a.ell((x-7,y-7,x+7,y+7),c,o=INK,w=1)
    elif n=='pencil':
        a.poly([(27,91),(75,27),(96,43),(48,107)],'#f5cd70','#d99c36',INK,2)
        a.poly([(27,91),(48,107),(21,113)],'#e4b783','#9c704b',INK,2)
        a.poly([(21,113),(27,99),(34,108)],INK)
        a.poly([(75,27),(83,17),(104,33),(96,43)],'#f08a9e','#bc5178',INK,2)
    elif n=='canvas':
        a.line([(44,106),(62,20),(84,106)],'#92643e',6)
        a.rect((25,30,102,91),'#fff4d8','#dfc295',INK,3,3)
        a.poly([(32,81),(49,55),(66,74),(78,58),(95,81)],'#66a695','#418977')
        a.ell((73,39,87,53),'#f4bd52')
    elif n=='paint_bucket':
        a.poly([(30,46),(98,46),(90,100),(39,100)],'#a6c7d6','#66869a',INK,3)
        a.ell((28,34,100,58),'#ef7a9d','#c44c7e',INK,2)
        a.line(cubic((33,48),(24,10),(101,10),(96,48)),'#748b99',3)
        a.line([(47,54),(47,73)],'#dd6596',5)
    elif n=='eraser':
        a.poly([(23,78),(67,29),(106,56),(62,105)],'#f692a8','#d55679',INK,3)
        a.poly([(23,78),(41,57),(81,83),(62,105)],'#e5e9d8','#a6bcb5',INK,2)
    else:
        for i,c in enumerate(('#e76279','#f39a50','#e6ce55','#65bc79','#5ba8e1','#9d78dc')):
            if n=='color_wheel':
                d=ImageDraw.Draw(a.im);q=math.degrees(TAU*(i/6+t/6))
                d.pieslice(a.box((24,24,104,104)),q,q+60,fill=c,outline=INK,width=2*3)
            else:
                q=TAU*(i/6+t/5);r=19+6*math.sin(TAU*t+i)
                a.ell((64+r*math.cos(q)-10,64+r*math.sin(q)-10,64+r*math.cos(q)+10,64+r*math.sin(q)+10),c,o=INK,w=1)
    return a.finish()

def biome(n,t):
    a=base('plain')
    palettes={'desert':('#f5d490','#c18446'),'tundra':('#c5eafb','#77a9c8'),
      'swamp':('#a6c182','#517b63'),'magic_forest':('#c399f1','#694eaa'),
      'volcano':('#bf8270','#5b5265'),'savanna':('#e9c477','#aa763e'),
      'ocean':('#6bcde8','#2868a8'),'canyon':('#e4a178','#9e5d43')}
    top,bot=palettes[n]
    a.ell((18,23,110,112),top,bot,INK,3)
    a.poly([(22,79),(42,50),(60,74),(78,43),(105,78),(96,95),(68,107),(39,101)],bot,top,INK,2)
    if n=='volcano':
        a.poly([(38,91),(62,49),(82,50),(100,94)],'#695d63','#414353',INK,2)
        a.poly([(61,49),(69,54),(77,48),(81,57),(72,65),(63,59),(55,68)],'#ffb85b','#e85e36',INK,1)
        a.star(70,32-4*math.sin(TAU*t),8,'#ffa15e')
    elif n in ('magic_forest','swamp','savanna'):
        for x,y in [(38,78),(60,72),(82,80)]:
            a.line([(x,y+14),(x,y-4)],'#785643',4)
            if n=='savanna':a.ell((x-13,y-12,x+13,y+1),'#a5bb65','#668642',INK,1)
            else:a.poly([(x-12,y+2),(x,y-19),(x+12,y+2)],top,bot,INK,1)
        if n=='magic_forest':a.star(89,38,5*(1+.2*math.sin(TAU*t)),'#ffe3a1')
    elif n=='ocean':
        for y in (77,87,97):a.line(cubic((28,y),(47,y-6),(68,y+6),(96,y-4)),'#9de9ef',3)
    elif n=='desert':
        a.ell((71,33,88,50),'#ffe18a')
        a.line([(48,91),(48,63),(48,76),(37,71),(37,65)],'#67965c',5)
    elif n=='tundra':
        a.poly([(32,77),(43,51),(55,70),(78,43),(91,69),(78,62),(68,69),(59,63),(50,75)],'#f0fbff')
    else:
        for y in (73,83,93):a.line([(35,y),(56,y+3),(91,y-4)],'#b76d4b',2)
    return a.finish()

def cup(a,metal):
    top,bot=metal
    for x in (22,84):
        a.ell((x,32,x+24,66),top,bot,INK,2)
        a.ell((x+6,38,x+18,59),'#34364c',o=INK,w=1)
    a.poly([(39,26),(89,26),(86,57),(77,72),(64,79),(50,72),(42,57)],top,bot,INK,3)
    a.ell((39,20,89,32),top,bot,INK,2)
    a.rect((58,74,70,93),top,bot,INK,2,3)
    a.rect((40,92,88,104),top,bot,INK,2,4)
    a.star(64,50,11,'#fff0bb')

def tournament(n,t):
    a=base('neon','#7046a8')
    if n.endswith('_cup') or n=='champion':
        metal={'bronze_cup':('#ecb283','#9d6043'),'silver_cup':('#e2f0f3','#8195ac'),
               'gold_cup':('#ffe187','#c28a2e'),'champion':('#ffe187','#c28a2e')}[n]
        cup(a,metal)
        if n=='champion':
            a.poly([(43,25),(39,10),(53,18),(64,6),(75,18),(89,10),(85,25)],
                   '#fff0a1','#dba23a',INK,2)
        if n in ('gold_cup','champion'):
            for i in range(3):
                p=(t+i/3)%1;a.star(23+i*39,78-56*p,3+3*math.sin(math.pi*p),'#ffe7a2')
    elif n=='bracket':
        for y in (32,58,84):
            a.line([(24,y),(47,y),(47,y+12),(68,y+12)],'#bfa8ff',3)
        a.line([(68,44),(83,44),(83,68),(105,68)],'#7be5df',4)
    elif n=='medal':
        a.poly([(30,20),(49,20),(69,60),(54,72)],'#e2648b','#a54171',INK,2)
        a.poly([(78,20),(97,20),(74,72),(59,60)],'#5dc0e2','#4477bc',INK,2)
        a.ell((42,59,86,103),'#ffe18b','#c08b30',INK,2);a.star(64,81,12,'#fff1c6')
    else:
        c='#65d6ad' if n=='qualify' else '#ed6a82'
        a.ell((25,25,103,103),c,'#514877',INK,3)
        if n=='qualify':a.line([(42,65),(57,80),(87,47)],WHITE,8)
        else:
            a.line([(46,46),(82,82)],WHITE,7);a.line([(82,46),(46,82)],WHITE,7)
    return a.finish()

RENDERERS={'crafting':forge,'dungeons':dungeon,'guilds':guild,'trading':trade,
           'rhythm_games':rhythm,'puzzle_games':puzzle,'voice_channels':voice,
           'art_studio':art,'biomes':biome,'tournaments':tournament}

def logos():
    colors={'playstation':'#1769d2','xbox':'#107c10','nintendo_switch':'#e60012',
        'steam':'#172b4d','epicgames':'#27272e','windows':'#00adef','apple':'#777f8b',
        'android':'#3ddc84','linux':'#e9b847','discord':'#5865f2','twitch':'#9146ff',
        'youtube':'#ff0033','valve':'#34465b'}
    folder=ROOT/'platform_logos';folder.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        if os.sys.platform=='darwin':
            subprocess.run(['swift',str(ROOT/'artwork/render-brands.swift'),str(ROOT/'artwork/brands'),tmp],check=True)
        else:
            import cairosvg
            for name in colors:
                cairosvg.svg2png(url=str(ROOT/'artwork/brands'/f'{name}.svg'),
                    write_to=str(Path(tmp)/f'{name}.png'),output_width=512,output_height=512)
        for name,color in colors.items():
            src=Image.open(Path(tmp)/(name+'.png')).convert('RGBA')
            bounds=src.getchannel('A').getbbox()
            if not bounds:raise ValueError('Empty logo: '+name)
            src=src.crop(bounds);src.thumbnail((112,112),Image.Resampling.LANCZOS)
            mask=Image.new('L',(128,128));mask.paste(src.getchannel('A'),((128-src.width)//2,(128-src.height)//2))
            from PIL import ImageColor
            for suffix,col in [('',color),('_white','#ffffff')]:
                im=Image.new('RGBA',(128,128),ImageColor.getrgb(col)+(255,));im.putalpha(mask)
                im.save(folder/(name+suffix+'.png'),optimize=True)

def main():
    for group,names in GROUPS.items():
        folder=ROOT/group;folder.mkdir(exist_ok=True)
        for n in names:RENDERERS[group](n,0).save(folder/(n+'.png'),optimize=True)
    folder=ROOT/'animations';folder.mkdir(exist_ok=True)
    for group,names in ANIMATIONS.items():
        for n in names:
            frames=[RENDERERS[group](n,i/16) for i in range(16)]
            # Add a moving glint for symbols whose main shape is stationary.
            if len({f.tobytes() for f in frames})==1:
                frames=[]
                for i in range(16):
                    a=Art();a.im=RENDERERS[group](n,0).resize(a.im.size,Image.Resampling.LANCZOS)
                    p=i/16;a.star(22+84*p,28+8*math.sin(TAU*p),2+5*math.sin(math.pi*p),'#ffe8a5')
                    frames.append(a.finish())
            gif(frames,folder/(group+'_'+n+'.gif'))
    logos()
    print('Generated',sum(map(len,GROUPS.values())),'illustrations,',sum(map(len,ANIMATIONS.values())),'GIFs and platform logos')
if __name__=='__main__':main()
