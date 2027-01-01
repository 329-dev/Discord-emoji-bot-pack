#!/usr/bin/env python3
"""Draw original community emoji and short looping status GIFs."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT=Path(__file__).resolve().parents[1]
S=3
INK="#17243b"
WHITE="#f4f7ff"
PALE="#c8d7f0"

NEW_GROUPS={
"birthdays":"birthday_cake party_hat lit_candles wrapped_gift confetti_pop birthday_card birthday_crown birthday_wave",
"community_milestones":"server_anniversary member_milestone goal_started goal_reached milestone_flag progress_badge first_100_members community_legend",
"partnerships":"handshake partner_badge sponsor affiliate_link collab_request cohost mutual_promo partnership_renewal",
"applications":"application_open application_sent under_review interview_scheduled accepted waitlisted declined application_closed",
"creator_commissions":"commission_open commission_slot brief_received sketch_ready revision_requested commission_approved payment_received delivery_sent",
"podcasting":"microphone headphones recording episode_live waveform_edit guest_star rss_feed publish_episode",
"community_challenges":"challenge_start daily_task streak_active team_challenge challenge_complete personal_best leaderboard_entry challenge_reward",
"digital_wellbeing":"focus_mode take_a_break quiet_hours screen_time hydration_reminder sleep_mode mindful_moment notification_pause",
"volunteering":"volunteer_needed volunteer_joined community_cleanup donation_box helping_hand supply_drive thank_you_volunteer impact_made",
"language_learning":"word_of_the_day flashcard translation speaking_practice grammar_tip language_partner lesson_complete streak_flame",
"home_automation":"light_on light_off thermostat door_locked door_unlocked motion_detected home_connected automation_rule",
"climate_action":"recycle reusable plant_tree clean_energy bike_commute low_waste ocean_cleanup eco_goal",
"server_backup":"backup_ready backup_running backup_complete restore_point export_server sync_started sync_complete backup_failed",
"voice_activity":"mic_on mic_muted speaker_on speaker_muted push_to_talk voice_connected voice_disconnected sound_check",
"server_announcements":"announcement_draft announcement_ready scheduled_post pinned_notice important_update maintenance_notice new_feature read_receipt",
}
EXISTING_ADDITIONS={
"moderation":"member_warned timeout_active timeout_ended appeal_open appeal_accepted appeal_denied case_number mod_note",
"giveaway":"entry_open entry_closed winner_selected winner_claimed prize_box bonus_entry reroll_winner giveaway_ended",
"tickets":"ticket_claimed ticket_transferred awaiting_user awaiting_staff ticket_escalated ticket_reopened transcript_saved ticket_archived",
"voice_channels":"stage_starting stage_live speaker_request speaker_approved audience_mode voice_recording soundboard voice_activity",
"streaming":"stream_starting stream_ending new_follower donation_alert sub_goal chat_slow_mode clip_saved stream_highlight",
"achievements":"first_week helpful_member event_regular community_builder top_contributor mentor_badge streak_month goal_crusher",
"privacy_controls":"download_ready consent_updated session_expired device_removed data_request_pending data_request_done",
"analytics":"daily_active weekly_active returning_members growth_spike engagement_high engagement_low conversion_up report_ready",
"notifications":"reminder_soon reminder_sent reminder_snoozed digest_ready member_mention quiet_mode notification_failed notice_opened",
}
GIF_NAMES="welcome_wave confetti_burst birthday_candles goal_progress event_countdown rsvp_pulse vote_tally review_spinner application_review ticket_opening ticket_resolved giveaway_spin server_boost_burst raid_arrival stream_live_pulse mic_muted_blink bot_startup backup_sync".split()

PALETTES=["#72caff","#ff9b80","#75dc9e","#d88dff","#f3cf62","#62d8bd","#ff858b","#a98cff"]

def bx(v): return tuple(round(x*S) for x in v)
def pts(v): return [(round(x*S),round(y*S)) for x,y in v]

class Icon:
    def __init__(self,color):
        self.im=Image.new("RGBA",(128*S,128*S),(0,0,0,0)); d=ImageDraw.Draw(self.im)
        d.rounded_rectangle(bx((4,4,124,124)),radius=23*S,fill="#131d34",outline="#344563",width=2*S)
        d.rounded_rectangle(bx((7,7,121,119)),radius=20*S,fill=color,outline="#202b48",width=2*S)
        d.rounded_rectangle(bx((9,9,119,117)),radius=18*S,fill="#263553")
        self.c=color
    def rect(self,b,fill=WHITE,outline=INK,w=3,r=7):
        ImageDraw.Draw(self.im).rounded_rectangle(bx(b),radius=r*S,fill=fill,outline=outline,width=w*S if outline else 1)
    def ell(self,b,fill=WHITE,outline=INK,w=3):
        ImageDraw.Draw(self.im).ellipse(bx(b),fill=fill,outline=outline,width=w*S if outline else 1)
    def poly(self,p,fill=WHITE,outline=INK,w=3):
        q=pts(p);d=ImageDraw.Draw(self.im);d.polygon(q,fill=fill)
        if outline:d.line(q+[q[0]],fill=outline,width=w*S,joint="curve")
    def line(self,p,fill=WHITE,w=4):ImageDraw.Draw(self.im).line(pts(p),fill=fill,width=w*S,joint="curve")
    def text(self,xy,t,size=24,fill=INK):
        try:f=ImageFont.truetype("DejaVuSans-Bold.ttf",size*S)
        except OSError:f=ImageFont.load_default(size=size*S)
        ImageDraw.Draw(self.im).text((xy[0]*S,xy[1]*S),t,font=f,anchor="mm",fill=fill)
    def star(self,x,y,r):self.poly([(x+math.sin(i*math.pi/4)*r*(1 if i%2==0 else .38),y-math.cos(i*math.pi/4)*r*(1 if i%2==0 else .38)) for i in range(8)],"#ffe27d",None)
    def finish(self):return self.im.resize((128,128),Image.Resampling.LANCZOS)

def glyph(cat,name,color):
    a=Icon(color); n=name
    if any(x in n for x in ("gift","birthday_cake","candles","prize_box","donation_box")):
        a.rect((34,49,94,99),color,INK,3,7);a.rect((29,42,99,55),WHITE,INK,3,5);a.rect((59,43,69,99),"#263553",None,0,2)
        a.poly([(64,43),(48,31),(47,24),(55,23),(64,34),(73,23),(82,24),(81,31)],color,INK,2)
        if "candle" in n or "cake" in n:
            a.ell((52,21,59,30),"#ffe27d",None);a.ell((73,21,80,30),"#ff858b",None)
    elif any(x in n for x in ("person","member","volunteer","guest","speaker","partner","cohost","user","attendee","winner","mentor","helper")):
        a.ell((47,24,81,58),WHITE,color,3);a.poly([(26,103),(31,78),(45,64),(83,64),(97,78),(102,103)],WHITE,color,3)
        a.ell((78,72,107,101),"#263553",color,3);a.star(92,85,11)
    elif any(x in n for x in ("handshake","helping_hand","mutual_promo","collab","affiliate","transfer")):
        a.poly([(20,54),(39,38),(56,48),(70,39),(108,56),(96,72),(77,64),(62,78),(47,68),(35,78)],WHITE,color,3)
        a.line([(45,61),(59,72),(72,61),(84,69)],color,5);a.star(64,29,12)
    elif any(x in n for x in ("calendar","scheduled","anniversary","birthday","interview","event","episode","daily_task")):
        a.rect((25,29,103,103),WHITE,color,3,9);a.rect((25,29,103,51),color,None,0,8)
        a.line([(43,21),(43,38)],WHITE,4);a.line([(85,21),(85,38)],WHITE,4)
        for x,y in ((43,66),(64,66),(85,66),(43,86),(64,86),(85,86)):a.ell((x-4,y-4,x+4,y+4),color,None)
    elif any(x in n for x in ("check","complete","resolved","approved","accepted","ready","success","done","goal_reached","complete","connected","online","claimed","winner_selected")):
        a.ell((25,24,103,102),WHITE,color,3);a.line([(42,64),(58,80),(88,47)],color,7)
    elif any(x in n for x in ("declined","failed","error","denied","off","muted","disconnected","closed","no_","not_")):
        a.ell((25,24,103,102),WHITE,color,3);a.line([(45,45),(83,83)],color,7);a.line([(83,45),(45,83)],color,7)
    elif any(x in n for x in ("heart","wellbeing","mindful","hydration","sleep","quiet","break")):
        a.poly([(64,101),(27,67),(28,47),(40,32),(56,33),(64,45),(72,33),(89,32),(101,47),(101,67)],WHITE,color,3)
        a.ell((52,49,76,73),color,None);a.line([(45,81),(83,81)],color,4)
    elif any(x in n for x in ("podcast","microphone","mic_","recording","speaker_on","sound_check","waveform","audio","stream_live")):
        a.rect((51,23,77,70),WHITE,color,3,13);a.arc if False else None
        a.ell((37,45,91,92),None,color,4);a.line([(64,92),(64,105)],color,4);a.line([(47,105),(81,105)],color,4)
        for x,h in ((30,10),(98,16),(40,17),(88,12)):a.line([(x,66-h),(x,66+h)],color,3)
    elif any(x in n for x in ("headphone","headphones","voice","push_to_talk","soundboard")):
        a.ell((30,23,98,91),None,WHITE,6);a.rect((25,61,42,91),color,INK,2,5);a.rect((86,61,103,91),color,INK,2,5)
        a.ell((49,57,79,87),"#263553",color,2);a.line([(55,72),(61,78),(74,64)],WHITE,4)
    elif any(x in n for x in ("book","lesson","flashcard","word","grammar","language","translation","study")):
        a.poly([(25,31),(56,38),(64,46),(72,38),(103,31),(103,95),(72,101),(64,108),(56,101),(25,95)],WHITE,color,3)
        a.line([(64,46),(64,101)],color,3);a.line([(35,50),(53,53)],"#8192ae",3);a.line([(75,53),(93,50)],"#8192ae",3)
    elif any(x in n for x in ("leaf","tree","recycle","eco","climate","ocean","plant","bike","reusable","low_waste")):
        a.poly([(64,100),(64,63),(39,43),(27,24),(49,28),(64,44),(79,24),(101,23),(93,44),(72,65)],WHITE,color,3)
        a.line([(64,96),(64,49)],color,4);a.line([(64,73),(44,57)],color,3);a.line([(64,61),(82,44)],color,3)
    elif any(x in n for x in ("home","door","light_","thermostat","motion","automation","lock","device")):
        a.poly([(20,57),(64,24),(108,57),(98,59),(98,101),(31,101),(31,59)],WHITE,color,3)
        a.rect((53,66,77,101),color,INK,2,3);a.ell((80,67,92,79),"#ffe27d",None)
    elif any(x in n for x in ("server","backup","restore","sync","export","archive","transcript","data_request")):
        for y in (28,54,80):
            a.rect((28,y,94,y+20),WHITE,color,3,5);a.ell((38,y+7,46,y+15),color,None);a.line([(55,y+11),(83,y+11)],"#8192ae",3)
        a.ell((78,72,108,102),"#263553",color,3);a.line([(86,86),(94,94),(103,82)],WHITE,3)
    elif any(x in n for x in ("bell","reminder","notification","alert","notice","announcement","important","maintenance")):
        a.poly([(39,82),(43,52),(52,38),(76,38),(85,52),(89,82),(99,90),(29,90)],WHITE,color,3)
        a.ell((55,91,73,109),color,INK,2);a.star(94,31,11)
    elif any(x in n for x in ("graph","growth","analytics","progress","milestone","goal","streak","spike","engagement","conversion","impact","personal_best")):
        a.line([(28,101),(28,29)],WHITE,4);a.line([(28,101),(103,101)],WHITE,4)
        a.rect((40,72,53,100),color,None,0,2);a.rect((61,53,74,100),color,None,0,2);a.rect((82,35,95,100),color,None,0,2)
        a.line([(38,62),(61,47),(78,54),(98,28)],WHITE,3);a.poly([(90,27),(104,24),(99,38)],WHITE,None)
    elif any(x in n for x in ("clock","cooldown","wait","queue","time","countdown","soon","snoozed","hours")):
        a.ell((25,24,103,102),WHITE,color,3);a.line([(64,64),(64,39)],color,6);a.line([(64,64),(84,74)],color,6)
    elif any(x in n for x in ("ticket","application","brief","commission","request","draft","feature","suggestion","report","case","mod_note","review","appeal","feedback","receipt","read_receipt")):
        a.rect((30,23,98,104),WHITE,color,3,8);a.line([(44,42),(83,42)],color,3);a.line([(44,56),(83,56)],"#8192ae",3);a.line([(44,70),(74,70)],"#8192ae",3)
        a.ell((67,72,105,110),"#263553",color,3);a.text((86,91),"?" if "appeal" in n or "request" in n else "!",23,WHITE)
    elif any(x in n for x in ("flag","badge","medal","award","rank","legend","crown","reward","achievement")):
        a.poly([(64,19),(75,43),(101,45),(82,63),(88,89),(64,76),(40,89),(46,63),(27,45),(53,43)],WHITE,color,3)
        a.star(64,54,13)
    elif any(x in n for x in ("box","package","delivery","upload","download","publish","send","arrival","open","closed","entry")):
        a.poly([(27,43),(64,25),(101,43),(64,62)],WHITE,color,3);a.poly([(27,43),(64,62),(64,103),(27,83)],"#dce8f8",color,3);a.poly([(101,43),(64,62),(64,103),(101,83)],color,INK,3)
        a.line([(64,62),(64,103)],INK,2);a.line([(49,35),(86,53)],color,3)
    elif any(x in n for x in ("chat","message","mention","intro","welcome","wave","reply","command","slash")):
        a.rect((22,28,106,84),WHITE,color,3,12);a.poly([(40,82),(34,101),(60,84)],WHITE,INK,2)
        if "slash" in n or "command" in n:a.text((65,56),"/",35,color)
        else:
            for x in (45,62,79):a.ell((x-4,52,x+4,60),color,None)
    elif any(x in n for x in ("shield","security","verified","permission","privacy","consent","safe")):
        a.poly([(64,19),(100,32),(96,67),(83,87),(64,105),(45,87),(32,67),(28,32)],WHITE,color,3)
        a.line([(45,62),(59,76),(84,48)],color,6)
    elif any(x in n for x in ("vote","upvote","downvote","poll","tally")):
        a.rect((27,24,101,103),WHITE,color,3,8);a.ell((39,39,52,52),color,None);a.line([(61,46),(87,46)],"#8192ae",3)
        a.ell((39,62,52,75),color,None);a.line([(61,69),(87,69)],"#8192ae",3);a.ell((39,85,52,98),color,None);a.line([(61,92),(87,92)],"#8192ae",3)
    elif any(x in n for x in ("camera","sketch","creator","record","thumbnail","photo","video")):
        a.rect((22,38,106,96),WHITE,color,3,9);a.rect((40,29,62,40),color,INK,2,4);a.ell((51,51,78,78),"#263553",color,3)
        a.ell((84,48,94,58),color,None)
    elif any(x in n for x in ("link","integration","connected","partner")):
        a.ell((20,42,60,82),WHITE,color,3);a.ell((68,42,108,82),WHITE,color,3);a.line([(48,50),(80,50)],color,4);a.line([(80,74),(48,74)],color,4)
    elif any(x in n for x in ("spin","burst","confetti","pop","party","spark","flame")):
        a.star(64,62,37);a.star(31,35,12);a.star(96,36,13);a.star(35,91,11);a.star(96,92,12)
    else:
        a.ell((25,24,103,102),WHITE,color,3);a.text((64,64),n[:1].upper(),40,color);a.star(91,34,10)
    return a.finish()

def make_gif(name,color):
    base=glyph("animations",name,color); frames=[]
    for i in range(8):
        frame=Image.new("RGBA",base.size,(0,0,0,0)); d=ImageDraw.Draw(frame)
        radius=23+int(5*(1+math.sin(i*math.pi/4)))
        alpha=70+int(100*(1+math.sin(i*math.pi/4))/2)
        rgba=tuple(int(color[k:k+2],16) for k in (1,3,5))+(alpha,)
        d.ellipse((64-radius,64-radius,64+radius,64+radius),outline=rgba,width=2)
        frame.alpha_composite(base)
        frames.append(frame.convert("P",palette=Image.Palette.ADAPTIVE,colors=255))
    path=ROOT/"animations"/(name+".gif");path.parent.mkdir(parents=True,exist_ok=True)
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=100,loop=0,disposal=2,optimize=True)

def main():
    total=0
    for cat,raw in {**NEW_GROUPS,**EXISTING_ADDITIONS}.items():
        names=raw.split(); folder=ROOT/cat; folder.mkdir(parents=True,exist_ok=True)
        for i,name in enumerate(names):
            glyph(cat,name,PALETTES[(i+len(cat))%len(PALETTES)]).save(folder/(name+".png"),optimize=True);total+=1
    for i,name in enumerate(GIF_NAMES):make_gif(name,PALETTES[i%len(PALETTES)])
    print(f"Generated {total} original PNG icons and {len(GIF_NAMES)} looping GIFs")

if __name__=="__main__":main()
