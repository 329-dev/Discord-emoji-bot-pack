#!/usr/bin/env python3
"""Draw a second varied-style round of original Discord community emoji."""
from pathlib import Path
import math
from PIL import Image, ImageDraw
from all_suggested_collections import INK, Icon, PALETTES, ROOT, glyph

GROUPS={
"book_club":"book_drop currently_reading to_be_read spoiler_alert quote_of_day chapter_done book_review author_visit".split(),
"career_development":"resume_ready interview_prep job_offer promotion mentor_match portfolio_ready networking_event certification_earned".split(),
"maker_projects":"blueprint_ready prototype_built soldering 3d_printing laser_cutting parts_needed build_complete maker_showcase".split(),
"creative_writing":"writing_prompt first_draft story_outline poem_shared edit_pass word_count_goal writer_block manuscript_ready".split(),
"fitness_tracking":"workout_start workout_done rest_day personal_best run_distance rep_count hydration recovery_mode".split(),
"garden_club":"seedling watering_can compost_ready harvest_time flower_bloom plant_swap garden_goal garden_tool".split(),
"pet_care":"vet_visit vaccination feeding_time walk_time grooming adopted_pet pet_medication healthy_pet".split(),
"food_reviews":"restaurant_pick five_star_meal menu_review dish_photo spicy_rating hidden_gem reservation_made food_recommendation".split(),
"local_meetups":"meetup_created location_pin ride_share venue_confirmed attendee_count directions_ready meetup_started meetup_recap".split(),
"research_collaboration":"hypothesis source_found dataset_ready peer_review citation_added experiment_running result_confirmed paper_published".split(),
}
EXISTING={
"study":"course_plan study_group notes_saved exam_ready revision_done deadline_soon flashcard_round focus_session".split(),
"music":"album_drop concert_soon listening_party setlist encore_request new_release track_saved music_recap".split(),
"sport":"warmup matchday halftime scoreboard personal_record team_spirit injury_update victory_lap".split(),
"community_events":"event_host meetup_spot attendance_open doors_open event_full photo_booth post_event_recap event_feedback".split(),
"crafting":"pattern_ready materials_gathered craft_in_progress handmade_item craft_night tools_ready project_shared finish_line".split(),
}
GIFS="book_pages_loop workout_pulse garden_growth pet_tail_wag recipe_sizzle meetup_countdown idea_spark prototype_spin writing_type study_focus concert_lights matchday_cheer event_doors_open research_scan notification_swirl milestone_fireworks".split()

def recolor(image, accent, style):
    if style=="dark": return image
    ac=tuple(int(accent[i:i+2],16) for i in (1,3,5))
    dark=(38,53,83); pale=(224,235,249); white=(247,250,255)
    src=image.convert("RGBA"); pix=src.load();w,h=src.size
    for y in range(h):
        for x in range(w):
            r,g,b,a=pix[x,y]
            if a<32: continue
            da=sum((v-z)**2 for v,z in zip((r,g,b),dark))
            dc=sum((v-z)**2 for v,z in zip((r,g,b),ac))
            if style=="solid":
                if da<500: pix[x,y]=(*ac,a)
                elif dc<700: pix[x,y]=(*white,a)
            else:
                if da<500: pix[x,y]=(*pale,a)
    return src

def icon(cat,name,color,style):
    a=Icon(color)
    if cat=="book_club":
        a.poly([(22,31),(53,38),(64,47),(75,38),(106,31),(106,97),(74,102),(64,109),(54,102),(22,97)],"#f4f7ff",color,3)
        a.line([(64,47),(64,105)],color,3)
        for y in (54,66,78):a.line([(32,y),(52,y+3)],"#8192ae",2);a.line([(76,y+3),(96,y)],"#8192ae",2)
    elif cat=="career_development":
        a.rect((25,45,103,101),"#f4f7ff",color,3,7);a.rect((45,28,83,50),None,color,4,8)
        a.line([(25,66),(103,66)],color,3);a.poly([(56,65),(72,65),(68,77),(60,77)],color,None)
    elif cat=="maker_projects":
        a.poly([(64,20),(76,34),(94,29),(97,48),(112,59),(100,74),(104,93),(85,94),(72,109),(58,97),(39,103),(36,84),(20,73),(31,57),(27,39),(47,38)],"#f4f7ff",color,3)
        a.ell((48,48,80,80),"#263553",color,3);a.ell((57,57,71,71),color,None)
    elif cat=="creative_writing":
        a.rect((29,22,92,104),"#f4f7ff",color,3,7)
        for y in (43,56,69,82):a.line([(41,y),(79,y)],"#8192ae",3)
        a.poly([(78,91),(101,52),(108,59),(87,98),(75,104)],color,INK,2)
    elif cat=="fitness_tracking":
        a.line([(28,64),(43,64)],"#f4f7ff",5);a.line([(85,64),(100,64)],"#f4f7ff",5)
        a.rect((22,47,39,81),"#f4f7ff",color,3,4);a.rect((89,47,106,81),"#f4f7ff",color,3,4)
        a.rect((40,54,88,74),"#f4f7ff",color,3,6);a.star(64,64,13)
    elif cat=="garden_club":
        a.poly([(31,69),(97,69),(88,105),(40,105)],"#f4f7ff",color,3)
        a.line([(64,71),(64,36)],color,4)
        a.poly([(61,56),(40,45),(34,31),(49,31),(64,44)],"#f4f7ff",color,2)
        a.poly([(67,47),(83,27),(99,27),(94,43),(68,56)],"#f4f7ff",color,2)
        a.ell((59,21,69,31),"#ffe27d",color,1)
    elif cat=="pet_care":
        for x,y in ((42,40),(62,31),(83,40),(95,59)):a.ell((x-9,y-9,x+9,y+9),"#f4f7ff",color,2)
        a.poly([(32,69),(41,55),(55,55),(64,63),(74,55),(88,55),(97,68),(91,88),(77,100),(52,100),(38,89)],"#f4f7ff",color,3)
        a.ell((56,70,72,86),color,None)
    elif cat=="food_reviews":
        a.ell((31,30,97,96),"#f4f7ff",color,3);a.ell((42,41,86,85),"#263553",color,3)
        a.star(64,63,17);a.line([(23,39),(23,89)],"#f4f7ff",4)
        for y in (43,50,57):a.line([(17,y),(29,y)],"#f4f7ff",2)
        a.line([(104,39),(104,89)],"#f4f7ff",4)
    elif cat=="local_meetups":
        a.poly([(64,108),(36,72),(32,55),(37,39),(48,28),(64,24),(80,28),(91,39),(96,55),(92,72)],"#f4f7ff",color,3)
        a.ell((51,42,77,68),"#263553",color,2);a.ell((58,49,70,61),color,None)
        a.line([(46,88),(82,88)],color,3)
    elif cat=="research_collaboration":
        a.poly([(48,25),(80,25),(78,45),(94,85),(87,101),(41,101),(34,85),(50,45)],"#f4f7ff",color,3)
        a.line([(48,74),(80,74)],color,3);a.ell((50,79,59,88),color,None);a.ell((67,82,76,91),color,None)
        a.line([(57,25),(72,25)],color,4)
    else:
        base=glyph(cat,name,color)
        return recolor(base,color,style)
    # Small status badge gives each concept a little extra variation.
    if any(k in name for k in ("done","ready","complete","healthy","confirmed","published","approved","found","finished","saved")):
        a.ell((83,77,111,105),"#263553",color,2);a.line([(89,91),(95,97),(105,85)],color,3)
    elif any(k in name for k in ("soon","current","running","deadline","upcoming","time","start","visit")):
        a.ell((83,77,111,105),"#263553",color,2);a.line([(97,83),(97,91),(103,94)],color,3)
    return recolor(a.finish(),color,style)

def gif(name,color,style):
    base=icon("animations",name,color,style); frames=[]
    for i in range(8):
        fr=Image.new("RGBA",(128,128),(0,0,0,0));d=ImageDraw.Draw(fr)
        rad=24+round(5*(1+math.sin(i*math.pi/4)))
        ring=(247,250,255,190) if style=="solid" else tuple(int(color[k:k+2],16) for k in (1,3,5))+(190,)
        d.ellipse((64-rad,64-rad,64+rad,64+rad),outline=ring,width=2)
        fr.alpha_composite(base)
        frames.append(fr.convert("P",palette=Image.Palette.ADAPTIVE,colors=255))
    path=ROOT/"animations"/(name+".gif");path.parent.mkdir(parents=True,exist_ok=True)
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=100,loop=0,disposal=2,optimize=True)

def main():
    total=0;idx=0
    for cats in (GROUPS,EXISTING):
        for cat,names in cats.items():
            folder=ROOT/cat;folder.mkdir(parents=True,exist_ok=True)
            for name in names:
                mode=("solid","solid","dark","light")[idx%4]
                color=PALETTES[(idx+len(cat))%len(PALETTES)]
                icon(cat,name,color,mode).save(folder/(name+".png"),optimize=True)
                idx+=1;total+=1
    for i,name in enumerate(GIFS):
        mode=("solid","dark","light")[i%3]
        gif(name,PALETTES[i%len(PALETTES)],mode)
    print(f"Generated {total} PNGs in mixed styles and {len(GIFS)} looping GIFs")

if __name__=="__main__": main()
