#!/usr/bin/env python3
"""Draw original expressive sticker-style emojis for fifty themed collections."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
GROUPS={
"cozy_cafe":"latte_art cappuccino espresso_shot cafe_date croissant_break cozy_mug cafe_open cafe_vibes",
"coffee_moods":"sleepy_sip caffeine_boost decaf_day coffee_crush spill_the_tea first_coffee coffee_break jittery_joy",
"bubble_tea":"boba_pearl milk_tea taro_boba strawberry_boba brown_sugar extra_pearls tea_straw boba_blessed",
"late_night_snacks":"midnight_munch cookie_sneak fridge_raid ramen_break snack_crunch popcorn_bowl sweet_tooth crumbs_everywhere",
"breakfast_club":"sunny_side pancake_stack waffle_day toast_time cereal_bowl breakfast_burrito syrup_drip brunch_ready",
"picnic_party":"picnic_basket checkered_blanket lemonade_jar fruit_plate sandwich_stack sunny_spot picnic_bug picnic_done",
"camping_trip":"campfire tent_setup marshmallow_roast sleeping_bag stargazing trail_map camp_morning bear_safe",
"beach_day":"beach_ball sun_hat shell_found wave_jump sandcastle sunscreen beach_towel sunset_swim",
"road_trip":"car_window playlist_ready map_route gas_stop road_snack scenic_route pit_stop road_trip_done",
"mountain_hike":"trailhead hiking_boots summit_flag water_break steep_climb trail_buddy sunrise_hike summit_selfie",
"city_nights":"neon_sign taxi_ride rooftop_view night_market city_lights late_train street_music downtown_glow",
"rainy_day":"raindrop umbrella_open puddle_jump rainy_window cozy_socks storm_cloud tea_and_rain rainbow_after",
"snow_day":"snowflake snowman hot_cocoa sled_ride snow_boots mitten_pair snowball_fight snow_day_off",
"flower_market":"bouquet tulip_bunch rose_stem wildflower flower_wrapped garden_scissors bloom_basket florist_wave",
"cosmic_cuties":"star_baby comet_friend planet_pal orbit_hug sparkle_moon nebula_swirl tiny_astronaut cosmic_wave",
"moon_moods":"crescent_smile full_moon moon_sleepy moon_wink lunar_glow night_orbit moon_hug moon_phase",
"alien_buddies":"alien_wave ufo_beam antenna_boop space_snack alien_friend planet_visit cosmic_hello alien_snooze",
"ghost_party":"ghost_boo ghost_wave sheet_spirit spooky_dance phantom_peek tiny_haunt ghost_friend boo_confetti",
"mushroom_friends":"mushroom_cap tiny_toadstool mushroom_house spore_sparkle forest_fungus mushroom_hug sleepy_shroom shroom_party",
"ocean_pals":"whale_wave jellyfish_glow turtle_swim seahorse_friend octopus_hug tiny_crab coral_hello ocean_sparkle",
"frog_friends":"frog_hop lily_pad frog_sip rain_boots frog_croak tiny_tadpole frog_wave pond_party",
"cat_moods":"cat_loaf kitten_zoom whisker_wink purr_mode cat_yawn box_cat cat_side_eye paw_wave",
"dog_moods":"puppy_zoom happy_tail dog_snooze treat_time puppy_eyes walkies muddy_paws dog_wave",
"tiny_dinosaurs":"dino_roar baby_triceratops tiny_trex fossil_find dino_egg tail_wag dino_stomp dino_hug",
"slime_pals":"slime_bounce gooey_grin slime_splat jelly_blob sticky_hug slime_snooze sparkle_slime slime_wave",
"cloud_friends":"cloud_smile fluffy_cloud cloud_nap drizzle_pal rainbow_cloud breeze_wave cloud_hug sunny_break",
"fireflies":"firefly_glow jar_of_lights summer_dusk tiny_spark firefly_dance meadow_lights glow_friend night_twinkle",
"witchy_vibes":"witch_hat broom_zoom potion_pop spell_book moon_candle familiar_friend magic_cauldron witch_wave",
"crystal_cave":"crystal_shard geode_open amethyst_glow cave_echo gem_friend sparkle_rock crystal_cluster cave_light",
"arcade_tokens":"token_drop high_score joystick_hype extra_life prize_ticket arcade_ghost button_mash game_over",
"pixel_reactions":"pixel_smile pixel_heart pixel_cry pixel_laugh pixel_angry pixel_shock pixel_sleep pixel_gg",
"loot_celebrations":"loot_drop rare_find legendary_glow chest_pop bonus_coin shiny_pickup loot_hype treasure_cry",
"party_confetti":"confetti_burst party_hat streamers disco_ball dance_break party_horn cake_slice party_wave",
"friendship_notes":"bestie_note buddy_check friend_hug inside_joke pinky_promise friendship_star group_chat best_friends",
"love_letters":"dear_you heart_stamp sealed_letter love_note xoxo soft_crush bouquet_sent heart_scribble",
"self_care":"face_mask deep_breath cozy_blanket water_break rest_mode gentle_day self_kindness recharge",
"motivation_quotes":"you_got_this keep_going one_step small_win brave_try big_energy progress_counts never_give_up",
"workday_reactions":"inbox_zero coffee_again deadline_dash meeting_face tiny_break task_done office_zoom friday_vibes",
"meeting_moods":"camera_on camera_off you_are_muted meeting_nod agenda_ready awkward_pause meeting_done background_blur",
"coding_moods":"code_compiles bug_found bug_fixed merge_conflict deploy_day refactor_time debug_eyes code_snooze",
"stream_chat_reactions":"pog_hype chat_spam clip_that raid_party sub_hype lurk_mode chat_love streamer_wave",
"gamer_moods":"clutch_play gg_wp lag_face respawn boss_fight party_invite game_pause win_screen",
"sports_cheers":"goal_celebration touchdown home_run match_point team_huddle victory_flag overtime crowd_wave",
"music_festival":"festival_wristband stage_lights crowd_jump encore_please setlist_drop glitter_face bass_boost festival_sunset",
"film_night":"popcorn_ready ticket_stub movie_reel plot_twist credits_roll comfy_seat film_snack movie_cry",
"art_club":"color_splash doodle_time paint_splatter sketch_book gallery_walk brush_wiggle masterpiece art_high_five",
"bookish_moods":"page_turn book_stack reading_nook bookmark_found book_crush plot_twist chapter_hug library_whisper",
"chaotic_reactions":"gremlin_mode scream_laugh no_context keyboard_smash chaos_sprite dramatic_fall feral_energy what_even",
"wholesome_reactions":"proud_of_you happy_for_you gentle_hug tiny_cheer warm_smile thank_you_friend you_matter soft_support",
"dramatic_reactions":"gasp_face fainting_pose plot_twist pearl_clutch dramatic_cry thunder_point big_reveal theatre_gasp",
}
COLORS=["#ff7b78","#ffad62","#f0ca57","#62d4b8","#69bfff","#9c8bff","#ed85c2","#8cdb77","#f47f99","#55cbd0"]
TEXT={"cozy_cafe":"CAFE","coffee_moods":"SIP","bubble_tea":"BOBA","late_night_snacks":"NOM","breakfast_club":"BRUNCH","picnic_party":"PICNIC","camping_trip":"CAMP","beach_day":"BEACH","road_trip":"VROOM","mountain_hike":"PEAK","city_nights":"NEON","rainy_day":"PLOP","snow_day":"Brrr","flower_market":"BLOOM","cosmic_cuties":"COSMIC","moon_moods":"MOON","alien_buddies":"HELLO","ghost_party":"BOO","mushroom_friends":"SHROOM","ocean_pals":"SPLASH","frog_friends":"RIBBIT","cat_moods":"MEOW","dog_moods":"WOOF","tiny_dinosaurs":"ROAR","slime_pals":"GOO","cloud_friends":"FLOOF","fireflies":"GLOW","witchy_vibes":"SPELL","crystal_cave":"SHINE","arcade_tokens":"PLAY","pixel_reactions":"PIXEL","loot_celebrations":"LOOT","party_confetti":"YAY","friendship_notes":"BESTIE","love_letters":"XOXO","self_care":"PAUSE","motivation_quotes":"YOU GOT","workday_reactions":"BRB","meeting_moods":"MUTE","coding_moods":"GG","stream_chat_reactions":"POG","gamer_moods":"GG WP","sports_cheers":"GO!","music_festival":"LOUD","film_night":"PLAY","art_club":"ART","bookish_moods":"READ","chaotic_reactions":"OMG","wholesome_reactions":"AWW","dramatic_reactions":"GASP"}
GIFS={
"sticker_cozy_cafe":("cozy_cafe","latte_art"),"sticker_boba_pop":("bubble_tea","boba_pearl"),
"sticker_campfire_glow":("camping_trip","campfire"),"sticker_beach_splash":("beach_day","wave_jump"),
"sticker_moon_twinkle":("moon_moods","lunar_glow"),"sticker_ghost_boo":("ghost_party","ghost_boo"),
"sticker_frog_hop":("frog_friends","frog_hop"),"sticker_cat_purr":("cat_moods","purr_mode"),
"sticker_dog_wag":("dog_moods","happy_tail"),"sticker_slime_bounce":("slime_pals","slime_bounce"),
"sticker_firefly_glow":("fireflies","firefly_glow"),"sticker_heart_pulse":("love_letters","heart_stamp"),
"sticker_party_pop":("party_confetti","confetti_burst"),"sticker_arcade_win":("arcade_tokens","high_score"),
"sticker_game_clutch":("gamer_moods","clutch_play"),"sticker_music_bounce":("music_festival","bass_boost"),
"sticker_film_reel":("film_night","movie_reel"),"sticker_art_sparkle":("art_club","color_splash"),
"sticker_chaos_zoom":("chaotic_reactions","gremlin_mode"),"sticker_hype_pop":("wholesome_reactions","tiny_cheer"),
}

def point(v):return (int(v[0]),int(v[1]))
def stroke(draw,points,color,width=5):draw.line(points,fill=color,width=width,joint="curve")
def outlined(draw,shape,fill,outline="#20223a",width=5):
    if shape=="ellipse":draw.ellipse(fill,fill=outline)
    elif shape=="round":draw.rounded_rectangle(fill,radius=18,fill=outline)

def face(d,box,accent,emotion=0,sticker=False):
    x1,y1,x2,y2=box;w=x2-x1;h=y2-y1
    edge="#24233a"; fill="#fff5da" if sticker else "#f9fbff"
    d.ellipse(box,fill=edge)
    d.ellipse((x1+4,y1+4,x2-4,y2-4),fill=fill)
    d.ellipse((x1+w*.22,y1+h*.37,x1+w*.34,y1+h*.52),fill=edge)
    d.ellipse((x1+w*.64,y1+h*.37,x1+w*.76,y1+h*.52),fill=edge)
    if emotion%4==0:d.arc((x1+w*.37,y1+h*.48,x1+w*.64,y1+h*.78),0,180,fill=edge,width=4)
    elif emotion%4==1:d.ellipse((x1+w*.42,y1+h*.58,x1+w*.58,y1+h*.74),fill=edge)
    elif emotion%4==2:
        d.line((x1+w*.40,y1+h*.65,x1+w*.60,y1+h*.65),fill=edge,width=4)
        d.ellipse((x1+w*.16,y1+h*.58,x1+w*.34,y1+h*.68),fill=accent)
        d.ellipse((x1+w*.66,y1+h*.58,x1+w*.84,y1+h*.68),fill=accent)
    else:
        d.arc((x1+w*.35,y1+h*.55,x1+w*.65,y1+h*.84),180,360,fill=edge,width=4)
        d.ellipse((x1+w*.16,y1+h*.58,x1+w*.34,y1+h*.68),fill=accent)
        d.ellipse((x1+w*.66,y1+h*.58,x1+w*.84,y1+h*.68),fill=accent)

def object_art(d,category,name,accent,white=False):
    fg="#fffdf8" if white else "#f8f6f2";edge="#27243c";alt=accent
    # A bold, friendly symbol for each themed collection.
    motif={
      "cozy_cafe":"cup","coffee_moods":"cup","bubble_tea":"boba","late_night_snacks":"cookie","breakfast_club":"toast","picnic_party":"basket","camping_trip":"tent","beach_day":"sunwave","road_trip":"car","mountain_hike":"mountain","city_nights":"city","rainy_day":"umbrella","snow_day":"snow","flower_market":"flower","cosmic_cuties":"planet","moon_moods":"moon","alien_buddies":"alien","ghost_party":"ghost","mushroom_friends":"mushroom","ocean_pals":"fish","frog_friends":"frog","cat_moods":"cat","dog_moods":"dog","tiny_dinosaurs":"dino","slime_pals":"slime","cloud_friends":"cloud","fireflies":"glow","witchy_vibes":"hat","crystal_cave":"crystal","arcade_tokens":"gamepad","pixel_reactions":"pixel","loot_celebrations":"chest","party_confetti":"party","friendship_notes":"envelope","love_letters":"heart","self_care":"heart","motivation_quotes":"star","workday_reactions":"briefcase","meeting_moods":"monitor","coding_moods":"laptop","stream_chat_reactions":"chat","gamer_moods":"gamepad","sports_cheers":"trophy","music_festival":"music","film_night":"clapper","art_club":"palette","bookish_moods":"book","chaotic_reactions":"face","wholesome_reactions":"face","dramatic_reactions":"face"}[category]
    if motif=="cup":
        d.rounded_rectangle((36,43,88,91),radius=10,fill=fg,outline=edge,width=5);d.arc((78,52,105,82),270,90,fill=edge,width=5)
        d.arc((47,48,62,69),180,355,fill=alt,width=4);d.arc((63,48,78,69),185,350,fill=alt,width=4)
        d.line((45,99,82,99),fill=edge,width=5)
    elif motif=="boba":
        d.rounded_rectangle((34,39,94,105),radius=10,fill=fg,outline=edge,width=5);d.line((58,40,77,18),fill=edge,width=6)
        for x,y in ((48,78),(65,88),(80,76),(52,96),(76,97)):d.ellipse((x-4,y-4,x+4,y+4),fill=alt,outline=edge,width=2)
    elif motif in ("cookie","toast"):
        d.rounded_rectangle((29,27,99,99),radius=24 if motif=="toast" else 16,fill=fg,outline=edge,width=6)
        for x,y in ((45,45),(77,40),(62,65),(43,80),(82,78)):d.ellipse((x-4,y-4,x+4,y+4),fill=alt)
        if motif=="toast":face(d,(42,43,86,86),alt,0,True)
    elif motif in ("tent","mountain"):
        d.polygon([(21,100),(64,27),(108,100)],fill=fg,outline=edge);stroke(d,[(21,100),(64,27),(108,100),(21,100)],edge,6)
        d.polygon([(52,100),(64,67),(78,100)],fill=alt,outline=edge)
    elif motif in ("sunwave","snow","moon","planet","crystal","star"):
        d.ellipse((32,32,96,96),fill=fg,outline=edge,width=6)
        if motif=="planet":
            d.ellipse((22,52,106,78),outline=alt,width=6);d.ellipse((57,57,71,71),fill=alt)
        elif motif=="moon":d.ellipse((53,23,105,80),fill=alt);d.ellipse((67,18,108,68),fill=fg)
        elif motif=="crystal":
            d.polygon([(64,23),(87,46),(79,91),(63,105),(46,87),(40,47)],fill=alt,outline=edge);stroke(d,[(64,23),(64,100)],fg,3)
        elif motif=="snow":
            for ang in (0,60,120):
                t=math.radians(ang);dx,dy=30*math.cos(t),30*math.sin(t);stroke(d,[(64-dx,64-dy),(64+dx,64+dy)],alt,5)
        else:
            for x,y in ((64,17),(107,64),(64,108),(18,64)):d.ellipse((x-7,y-7,x+7,y+7),fill=alt)
    elif motif=="car":
        d.rounded_rectangle((23,48,105,86),radius=12,fill=fg,outline=edge,width=6);d.polygon([(40,48),(54,29),(82,29),(95,48)],fill=fg,outline=edge)
        for x in (43,83):d.ellipse((35+x-43,78,51+x-43,94),fill=alt,outline=edge,width=4)
        d.line((46,54,84,54),fill=alt,width=4)
    elif motif=="city":
        for x,w,h in ((24,25,48),(51,31,71),(84,24,55)):
            d.rectangle((x,101-h,x+w,101),fill=fg,outline=edge,width=4)
            for yy in range(108-h,94,15):
                for xx in range(x+6,x+w-4,12):d.rectangle((xx,yy,xx+5,yy+7),fill=alt)
    elif motif=="umbrella":
        d.pieslice((23,26,105,91),180,360,fill=fg,outline=edge,width=6)
        for x in (43,64,85):stroke(d,[(x,57),(x,81)],alt,4)
        stroke(d,[(64,58),(64,99),(72,105),(81,100)],edge,5)
    elif motif=="flower":
        for i in range(8):
            t=i*math.pi/4;x=64+25*math.cos(t);y=54+25*math.sin(t);d.ellipse((x-13,y-17,x+13,y+17),fill=fg,outline=edge,width=4)
        d.ellipse((51,41,77,67),fill=alt,outline=edge,width=4);stroke(d,[(64,75),(64,107)],edge,5)
    elif motif=="alien":
        d.ellipse((30,26,98,97),fill=fg,outline=edge,width=6);d.ellipse((43,48,58,70),fill=alt);d.ellipse((70,48,85,70),fill=alt)
        d.arc((49,63,79,85),0,180,fill=edge,width=4);stroke(d,[(48,28),(42,17)],edge,4);stroke(d,[(80,28),(86,17)],edge,4)
    elif motif=="ghost":
        d.pieslice((28,20,100,103),180,360,fill=fg,outline=edge,width=6);d.rectangle((28,60,100,86),fill=fg)
        d.polygon([(28,80),(42,71),(55,83),(70,72),(84,83),(100,72),(100,101),(28,101)],fill=fg,outline=edge)
        d.ellipse((45,51,55,64),fill=edge);d.ellipse((72,51,82,64),fill=edge);d.arc((53,60,76,80),0,180,fill=edge,width=4)
    elif motif=="mushroom":
        d.polygon([(51,58),(75,58),(84,101),(42,101)],fill=fg,outline=edge);d.pieslice((24,23,102,77),180,360,fill=alt,outline=edge,width=6)
        for x,y in ((44,47),(65,35),(82,48)):d.ellipse((x-4,y-4,x+4,y+4),fill=fg)
    elif motif in ("fish","frog","cat","dog","dino","slime","face"):
        if motif=="fish":d.ellipse((28,39,96,88),fill=fg,outline=edge,width=5);d.polygon([(91,63),(111,45),(111,82)],fill=alt,outline=edge);d.ellipse((44,54,54,64),fill=edge)
        elif motif=="frog":d.ellipse((28,37,100,98),fill=fg,outline=edge,width=5);d.ellipse((37,24,57,49),fill=fg,outline=edge,width=4);d.ellipse((72,24,92,49),fill=fg,outline=edge,width=4);d.ellipse((45,47,55,59),fill=edge);d.ellipse((72,47,82,59),fill=edge);d.arc((49,58,78,78),0,180,fill=edge,width=4)
        elif motif=="cat":
            d.polygon([(28,44),(33,20),(55,34),(76,34),(98,20),(101,48),(100,91),(82,105),(46,105),(28,89)],fill=fg,outline=edge);d.ellipse((45,53,55,66),fill=edge);d.ellipse((74,53,84,66),fill=edge);d.arc((52,62,77,84),0,180,fill=edge,width=4)
        elif motif=="dog":
            d.ellipse((31,30,97,101),fill=fg,outline=edge,width=5);d.ellipse((23,36,47,80),fill=alt,outline=edge,width=4);d.ellipse((81,36,105,80),fill=alt,outline=edge,width=4);d.ellipse((46,52,56,64),fill=edge);d.ellipse((72,52,82,64),fill=edge);d.ellipse((58,70,72,82),fill=edge)
        elif motif=="dino":
            d.ellipse((26,31,99,99),fill=fg,outline=edge,width=6);d.polygon([(35,36),(43,17),(53,36),(62,14),(72,36),(82,19),(91,40)],fill=alt,outline=edge);d.ellipse((70,54,80,65),fill=edge);d.arc((50,64,79,84),0,180,fill=edge,width=4)
        elif motif=="slime":
            d.pieslice((24,25,104,104),180,360,fill=fg,outline=edge,width=6);d.rectangle((24,65,104,91),fill=fg);d.ellipse((42,53,54,66),fill=edge);d.ellipse((72,53,84,66),fill=edge);d.arc((50,62,78,82),0,180,fill=edge,width=4)
        else: face(d,(25,22,103,101),accent,1,True)
    elif motif=="cloud":
        for b in ((34,49,68,85),(49,31,84,84),(71,46,103,84)):d.ellipse(b,fill=fg,outline=edge,width=5)
        d.rectangle((40,61,97,87),fill=fg);stroke(d,[(40,87),(96,87)],edge,5)
    elif motif=="glow":
        d.ellipse((42,42,86,86),fill="#ffe27d",outline=edge,width=5)
        for t in range(0,360,45):
            x1=64+31*math.cos(math.radians(t));y1=64+31*math.sin(math.radians(t));x2=64+46*math.cos(math.radians(t));y2=64+46*math.sin(math.radians(t));stroke(d,[(x1,y1),(x2,y2)],fg,4)
    elif motif=="hat":
        d.polygon([(22,84),(106,84),(80,70),(76,34),(66,20),(54,34),(51,70)],fill=fg,outline=edge);d.ellipse((20,78,108,94),fill=alt,outline=edge,width=5);d.star if False else None
    elif motif=="gamepad":
        d.rounded_rectangle((23,39,105,89),radius=22,fill=fg,outline=edge,width=6);stroke(d,[(43,63),(62,63)],alt,6);stroke(d,[(52,54),(52,72)],alt,6)
        for x,y in ((81,57),(92,69)):d.ellipse((x-5,y-5,x+5,y+5),fill=alt,outline=edge,width=2)
    elif motif=="pixel":
        for x,y,c in ((33,34,fg),(53,34,alt),(73,34,fg),(33,54,alt),(53,54,fg),(73,54,alt),(43,74,fg),(63,74,fg)):
            d.rectangle((x,y,x+18,y+18),fill=c,outline=edge,width=3)
    elif motif=="chest":
        d.rounded_rectangle((26,45,102,98),radius=7,fill=fg,outline=edge,width=6);d.pieslice((26,22,102,70),180,360,fill=alt,outline=edge,width=6);d.rectangle((58,60,70,84),fill=alt,outline=edge,width=3)
    elif motif in ("party","star","trophy","music","clapper","palette","book","envelope","heart","briefcase","monitor","laptop","chat"):
        if motif=="party":
            d.polygon([(36,101),(62,29),(91,100)],fill=fg,outline=edge);d.ellipse((50,54,58,62),fill=alt);d.ellipse((69,72,77,80),fill=alt);d.ellipse((58,34,66,42),fill=alt)
        elif motif=="star":
            pts=[]
            for i in range(10):
                t=-math.pi/2+i*math.pi/5;r=41 if i%2==0 else 19;pts.append((64+r*math.cos(t),64+r*math.sin(t)))
            d.polygon(pts,fill=fg,outline=edge);face(d,(43,44,85,85),accent,0,True)
        elif motif=="trophy":
            d.rounded_rectangle((43,26,85,73),radius=8,fill=fg,outline=edge,width=5);d.arc((25,28,54,67),90,270,fill=alt,width=5);d.arc((74,28,103,67),270,90,fill=alt,width=5);stroke(d,[(64,74),(64,95),(44,95),(84,95)],fg,6);d.rectangle((39,97,89,105),fill=alt,outline=edge,width=3)
        elif motif=="music":
            stroke(d,[(58,34),(58,82),(47,75),(38,78),(36,88),(45,93),(58,89)],fg,7);stroke(d,[(58,36),(89,28),(89,76),(78,69),(68,72),(66,82),(75,87),(89,83)],fg,7);d.line((58,37,89,29),fill=alt,width=5)
        elif motif=="clapper":
            d.rounded_rectangle((29,45,99,98),radius=7,fill=fg,outline=edge,width=5);d.polygon([(29,44),(39,25),(106,25),(96,44)],fill=alt,outline=edge);stroke(d,[(43,28),(56,43),(68,28),(81,43),(94,28)],edge,3)
        elif motif=="palette":
            d.ellipse((25,27,103,101),fill=fg,outline=edge,width=6)
            for x,y,c in ((48,45,alt),(72,42,"#ff7585"),(82,66,"#7fdca6"),(55,78,"#f6d05e")):d.ellipse((x-6,y-6,x+6,y+6),fill=c,outline=edge,width=2)
        elif motif=="book":
            d.polygon([(23,33),(54,39),(64,48),(74,39),(105,33),(105,99),(73,104),(64,109),(55,104),(23,99)],fill=fg,outline=edge);stroke(d,[(64,48),(64,106)],alt,4)
        elif motif=="envelope":
            d.rounded_rectangle((24,35,104,93),radius=8,fill=fg,outline=edge,width=5);stroke(d,[(28,40),(64,70),(100,40)],alt,5);d.heart if False else None
        elif motif=="heart":
            d.polygon([(64,103),(22,66),(24,44),(39,29),(55,32),(64,45),(73,32),(89,29),(104,44),(106,66)],fill=fg,outline=edge);d.arc((44,42,84,80),0,180,fill=alt,width=5)
        elif motif=="briefcase":
            d.rounded_rectangle((25,43,103,96),radius=8,fill=fg,outline=edge,width=5);d.rounded_rectangle((47,28,81,48),radius=7,outline=alt,width=5);stroke(d,[(25,65),(103,65)],edge,4);d.rectangle((58,62,70,74),fill=alt)
        elif motif in ("monitor","laptop"):
            d.rounded_rectangle((24,27,104,84),radius=8,fill=fg,outline=edge,width=5);d.rectangle((31,35,97,76),fill=alt);stroke(d,[(64,85),(64,99),(42,101),(86,101)],fg,5)
        else:
            d.rounded_rectangle((23,28,105,84),radius=17,fill=fg,outline=edge,width=5);d.polygon([(41,82),(34,101),(60,84)],fill=fg,outline=edge);d.ellipse((42,52,50,60),fill=alt);d.ellipse((60,52,68,60),fill=alt);d.ellipse((78,52,86,60),fill=alt)
    else:
        face(d,(24,21,104,101),accent,hash(name)%4,True)
    if any(w in name for w in ("done","ready","found","wave","hype","love","friend","smile","blessed","win","complete")):
        d.ellipse((86,83,114,111),fill="#fdf8ed",outline=edge,width=4);stroke(d,[(92,97),(99,103),(108,90)],accent,4)

def make(cat,name,accent,style,variant):
    size=128;im=Image.new("RGBA",(size,size),(0,0,0,0));d=ImageDraw.Draw(im)
    if style=="solid":
        d.rounded_rectangle((7,7,121,121),radius=26,fill=accent,outline="#24233a",width=5)
        d.rounded_rectangle((12,12,116,116),radius=22,outline=(255,255,255,110),width=2)
        object_art(d,cat,name,accent,True)
    elif style=="sticker":
        object_art(d,cat,name,accent,False)
    elif style=="text":
        d.rounded_rectangle((9,14,119,114),radius=31,fill=accent,outline="#24233a",width=6)
        d.rounded_rectangle((15,20,113,108),radius=25,outline="#fff8eb",width=3)
        word=TEXT[cat]
        try:f=ImageFont.truetype("DejaVuSans-Bold.ttf",25 if len(word)<7 else 20)
        except OSError:f=ImageFont.load_default()
        d.text((64,64),word,font=f,anchor="mm",fill="#fffdf7",stroke_width=1,stroke_fill="#24233a")
        d.ellipse((23,31,34,42),fill="#fffdf7");d.ellipse((94,86,105,97),fill="#fffdf7")
    else:
        d.rounded_rectangle((4,4,124,124),radius=24,fill="#131d34",outline="#334563",width=3)
        d.rounded_rectangle((9,9,119,119),radius=20,fill="#263553",outline=accent,width=3)
        object_art(d,cat,name,accent,False)
    # Emoji faces are a distinct family of the pack; give them varied reactions.
    if cat.endswith("reactions") and style in ("sticker","dark"):
        face(d,(29,27,99,97),accent,variant,True)
    return im

def animate(gif_name,cat,name,accent,index):
    base=make(cat,name,accent,"sticker",index%4);frames=[]
    for i in range(8):
        scale=1+0.06*(1+math.sin(i*math.pi/4))/2
        side=round(128*scale);stamp=base.resize((side,side),Image.Resampling.LANCZOS)
        frame=Image.new("RGBA",(128,128),(0,0,0,0));frame.alpha_composite(stamp,((128-side)//2,(128-side)//2))
        d=ImageDraw.Draw(frame);r=4+round(2*(1+math.sin(i*math.pi/4)))
        for x,y in ((23,24),(105,30),(25,102),(105,99)):
            d.ellipse((x-r,y-r,x+r,y+r),fill="#fff3a7",outline="#27243c",width=1)
        frames.append(frame.convert("P",palette=Image.Palette.ADAPTIVE,colors=255))
    folder=ROOT/"animations";folder.mkdir(parents=True,exist_ok=True)
    frames[0].save(folder/(f"{gif_name}.gif"),save_all=True,append_images=frames[1:],duration=95,loop=0,disposal=2,optimize=True)

def main():
    total=0;counter=0
    for ci,(cat,raw_names) in enumerate(GROUPS.items()):
        folder=ROOT/cat;folder.mkdir(parents=True,exist_ok=True)
        for vi,name in enumerate(raw_names.split()):
            accent=COLORS[(ci*3+vi)%len(COLORS)]
            style=("solid","solid","solid","solid","sticker","sticker","text","dark")[vi]
            make(cat,name,accent,style,vi).save(folder/(name+".png"),optimize=True)
            total+=1;counter+=1
    for i,(gif_name,(cat,name)) in enumerate(GIFS.items()):
        animate(gif_name,cat,name,COLORS[i%len(COLORS)],i)
    print(f"Generated {total} original sticker-style PNG emojis in {len(GROUPS)} groups and {len(GIFS)} looping GIFs")

if __name__=="__main__":main()
