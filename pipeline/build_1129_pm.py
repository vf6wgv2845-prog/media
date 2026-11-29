"""Nov 29 evening main run: Day episode configs (Jess D9, Theo D13, Danny D8-9, Malik D13, Rosie D12, Wes D6).
Votes: Jess dance lessons 2-0 (mads.xoxo14, mysdeefyme); Theo real haircut 1-0 (5sta.r.angel); Danny 0-0 -> crowd's choice
Tara coaches (never resolve a 0-0 toward IntelliStudy); Malik ask Jada 2-0 (kennydaakidd + 1 like); Rosie ramen 1-0
(i_jess_1996_i, classic); Wes 0-0 -> crowd's choice tell Brooke. Jess D9 = 35-40 s (T3 adopted), 1-or-2 vote kept (T5 pending).
IntelliStudy option today: Theo (Day 14 vote)."""
import json, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes")
def load(n): return json.load(open(os.path.join(E, n + ".json")))
def save(n, c): json.dump(c, open(os.path.join(E, n + ".json"), "w"), indent=1, ensure_ascii=False); print(n)
YEL, RED, BLUE, DARK, GREEN, PINK, GREY = [255, 214, 102], [235, 80, 95], [90, 150, 240], [40, 40, 48], [102, 200, 92], [236, 110, 160], [190, 195, 205]
BLK, WHT = [15, 15, 15], [255, 255, 255]
X = [[0.1, "x"]]
def st(scene, line, text, bg, y, size, angle=-3, hold=1.6, delay=0.3, fg=None, **kw):
    d = {"scene": scene, "line": line, "text": text, "bg": bg, "y": y, "angle": angle, "size": size, "hold": hold, "delay": delay}
    if fg: d["fg"] = fg
    d.update(kw); return d
def card(scene, line, user, text, likes, y, hold=2.4, delay=0.15):
    return {"scene": scene, "line": line, "delay": delay, "user": user, "text": text, "likes": likes, "y": y, "hold": hold}
def cal(text, label, delay=2.6):
    return {"scene": "s1", "line": 0, "delay": delay, "kind": "calendar", "text": text, "label": label, "x": 230, "y": 1480, "hold": 2.0}

# ---------------- JESS Day 9 (35-40 s, af_bella 1.18, no motion, captions s3 y1500, 1-or-2 vote; props y 1170-1300)
c = load("jess_bonus_1129")
c.update({
    "image": "jess_d09_hook.jpg", "pill": "DAY 9 / 30",
    "hook": ["Dance lesson one.", "Partner: Walter, 81.", "She broke his shoe."], "hook_emoji": "",
    "name_line": "Day 9: Dance lessons.", "sub_line": "You voted  •  dance with Walter",
    "stats": [["Hair", 6], ["Skin", 8], ["Style", 6], ["Fitness", 6], ["Confidence", 9]],
    "notif": {"from": "Grandma", "msg": "I'm bringing my lawn chair. I want to watch.", "emoji": "", "color": [150, 110, 220]}, "notif_line": 1, "notif_y": -600,
    "options": [["🥂", "Brunch with Sienna (get the tea)"], ["💃", "Practice the bridal dance with Ryan"]],
    "script": {
        "s1": [[0.1, "You voted: dance lessons with Walter, eighty-one. Grandma's living room."],
               [0.1, "Ten minutes in, she broke his shoe."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Then Ryan texted. Chloe sent the schedule. Bridal party dance. You and me."],
               [0.1, "She sent: ha. Thirteenth time."]],
        "s3": [[0.1, "Attempt one: the waltz. She stepped on Walter's flat shoes. Fourteen times."],
               [0.1, "Attempt two: Walter tried the dip. His back clicked. Then hers."],
               [0.1, "Attempt three: Grandma took over. From a lawn chair. Count out loud, Jessica."],
               [0.1, "End of the hour: one clean box step. Walter: now do it with the young man."],
               [0.1, "Then Sienna texted. Ryan asked me to teach him. Two left feet."],
               [0.1, "So both of them are practicing. For each other."]],
        "sv": [[0.1, "Brunch with Sienna, or practice the dance with Ryan?"], [0.1, "Comment one or two."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "22", "color": YEL},
                      {"label": "GLOW-UP", "value": "70%", "from": "68%", "at": ["s3", 3], "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "captions": {"scenes": ["s3"], "y": 1500, "keywords": ["waltz", "fourteen", "walter's", "dip", "clicked", "hers", "grandma", "lawn", "chair", "jessica", "box", "step", "young", "man", "sienna", "ryan", "two", "left", "feet"]},
    "comments": [card("s1", 0, "mads.xoxo14", "dance lessons", 0, 1450, hold=2.2),
                 card("s1", 0, "mysdeefyme", "Dance lessons", 0, 1620, hold=2.2, delay=0.5),
                 card("s3", 3, "mysdeefyme", "Dance lessons", 0, 1650, hold=2.0, delay=0.3)],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "22", "y": 1400, "hold": 2.0},
        st("s1", 1, "CRACK", RED, 520, 100, angle=-5, delay=0.6, hold=1.4),
        st("sc", 1, "HA #13", GREY, 1000, 100, fg=[20, 20, 20], angle=-4, hold=1.6, delay=0.2),
        st("s3", 0, "STEPPED ON: 14", RED, 540, 76, angle=4, delay=1.6, hold=1.4),
        st("s3", 1, "-5,000 AURA", RED, 540, 84, angle=-4, delay=1.6, hold=1.4),
        st("s3", 2, "1... 2... 3...", YEL, 540, 84, fg=BLK, angle=3, delay=1.6, hold=1.4),
        st("s3", 3, "GLOW-UP +2%", GREEN, 540, 84, angle=-3, delay=1.2, hold=1.4),
        st("s3", 4, "TWO LEFT FEET", PINK, 540, 80, angle=4, delay=1.6, hold=1.4),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO CAN'T DANCE", YEL, 580, 44, fg=BLK, angle=-3, delay=0.3, hold=2.6)],
    "cover_title": ["DAY 9", "STEP #14"],
    "chat": {"name": "Ryan", "sub": "the ex · best man", "msgs": [["them", "chloe sent the schedule"], ["them", "bridal party dance"], ["them", "u and me"], ["me", "ha"]]},
    "open_vote": {"title": "1 OR 2?", "hint": "1 = BRUNCH   2 = DANCE W/ RYAN"},
    "beats": [{"scene": "sc", "line": 0, "image": "jess_d09_chat.jpg"},
              {"scene": "s3", "line": 0, "image": "jess_d09_steps.jpg"},
              {"scene": "s3", "line": 1, "image": "jess_d09_dip.jpg"},
              {"scene": "s3", "line": 2, "image": "jess_d09_grandma.jpg"},
              {"scene": "s3", "line": 3, "image": "jess_d09_box.jpg"},
              {"scene": "s3", "line": 4, "image": "jess_d09_sienna.jpg"},
              {"scene": "sv", "line": 0, "image": "jess_d09_hook.jpg"}],
    "cover_image": "jess_d09_hook.jpg"})
save("jess_d09", c)

# ---------------- THEO Day 13: a real haircut (5sta.r.angel). IntelliStudy option in the Day 14 vote.
c = load("theo_d11")
c.update({
    "image": "theo_d13_hook.jpg", "pill": "SEASON 1  •  DAY 13 / 30",
    "hook": ["Real haircut.", "The barber sneezed.", "Racing stripe."],
    "name_line": "Day 13: The haircut.", "sub_line": "You voted  •  a real haircut",
    "stats": [["Hair", 9], ["Skin", 7], ["Style", 7], ["Fitness", 8], ["Confidence", 10]],
    "notif": {"from": "Mom", "msg": "finals friday. no B = no party.", "emoji": "", "color": [52, 199, 89]}, "notif_line": 4,
    "options": [["📚", "Study for finals on IntelliStudy"], ["🤵", "Tell Maya the suit is for her"]],
    "script": {
        "s1": [[0.1, "You voted: a real haircut. The eight dollar barber sneezed. Now Theo has a racing stripe."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Then Maya texted. My mom says you booked a barber. For the suit person?"]],
        "s3": [[0.1, "Fix one: a hat. Maya's mom: hats off at the party, honey."],
               [0.1, "Fix two: a real barber. The only open chair was next to Jake."],
               [0.1, "Jake filmed the whole thing. Twenty minutes later: a real fade."],
               [0.1, "Then Maya texted. Jake says you got a haircut for someone. Is it me?"],
               [0.1, "Then Mom: finals Friday. No B, no party."]],
        "sv": [[0.1, "Study for finals on IntelliStudy, or tell Maya the suit is for her? What should Theo do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "18", "color": YEL},
                      {"label": "GLOW-UP", "value": "82%", "from": "78%", "at": ["s3", 2], "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "from": "94/100", "at": ["s1", 0], "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1180, "keywords": ["eight", "dollar", "sneezed", "racing", "stripe", "hat", "honey", "barber", "jake", "filmed", "fade", "maya", "me", "finals", "friday", "party"]},
    "comments": [card("s1", 0, "5sta.r.angel", "get a real haircut", 0, 470, hold=2.2),
                 card("s3", 2, "5sta.r.angel", "get a real haircut", 0, 470, hold=2.0, delay=0.3)],
    "stickers": [
        cal("18", "PARTY IN"),
        st("sc", 0, "-4,000 AURA", RED, 640, 90, angle=4, delay=1.6),
        st("s3", 0, "HATS OFF", RED, 580, 96, angle=-5, delay=1.4),
        st("s3", 1, "NEXT TO JAKE??", YEL, 580, 80, fg=BLK, angle=4, delay=1.6),
        st("s3", 2, "GLOW-UP +4%", GREEN, 580, 86, delay=1.4),
        st("s3", 3, "IS IT ME", PINK, 580, 100, angle=-4, delay=1.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WITH A BAD BARBER", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 13", "RACING STRIPE"],
    "chat": {"name": "Maya", "sub": "the ex", "msgs": [["them", "my mom says u booked a barber"], ["them", "for the suit person??"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "INTELLISTUDY  or  TELL MAYA"},
    "beats": [{"scene": "sc", "line": 0, "image": "theo_d13_chat.jpg"}, {"scene": "s3", "line": 0, "image": "theo_d13_hat.jpg"},
              {"scene": "s3", "line": 1, "image": "theo_d13_jake.jpg"}, {"scene": "s3", "line": 2, "image": "theo_d13_fade.jpg"},
              {"scene": "s3", "line": 3, "image": "theo_d13_maya.jpg"}, {"scene": "sv", "line": 0, "image": "theo_d13_fade.jpg"}],
    "cover_image": "theo_d13_hook.jpg"})
save("theo_d13", c)

# ---------------- DANNY Days 8-9 (time jump): crowd's choice, Tara coaches the rematch
c = load("danny_d07")
c.update({
    "image": "danny_d08_hook.jpg", "pill": "DAYS 8-9 / 30",
    "hook": ["100 push-ups due.", "Danny did 52.", "Brock: one arm."],
    "name_line": "Days 8-9: The rematch.", "sub_line": "Crowd's choice  •  Tara coaches",
    "stats": [["Body", 6], ["Money", 6], ["Style", 3], ["Lies", 8], ["Confidence", 8]],
    "notif": {"from": "Reunion group chat", "msg": "brock: danny paying double lmaooo", "emoji": "", "color": BLUE}, "notif_line": 3,
    "options": [["🍝", "Say yes to dinner with Tara"], ["🤥", "Tell Tara the CEO thing is a lie"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: Tara coaches the rematch. A hundred push-ups, or he pays the tab twice."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Brock texted. Fifty-two? Tab's double now. Twenty-two eighty, CEO."]],
        "s3": [[0.1, "Day eight. Coach Tara. No cocoa. Her garage, ninety degrees: the chamber."],
               [0.1, "Noon, the old school gym. Push-up fifty-two: face, meet mat."],
               [0.1, "Brock did a hundred. One arm. While texting."],
               [0.1, "Day nine. He owes twenty-two eighty. He has a hundred and one."],
               [0.1, "Then Tara. Fifty-two is a garage record. Dinner Friday? Not a business meeting."],
               [0.1, "Then Brock. She told me. Friday. I'm coming."]],
        "sv": [[0.1, "Say yes to dinner with Tara, or tell her the CEO thing is a lie? What should Danny do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "22", "from": "24", "at": ["s3", 3], "color": YEL},
                      {"label": "MONEY", "value": "6/10", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["tara", "cocoa", "garage", "ninety", "chamber", "fifty-two", "mat", "brock", "hundred", "one", "arm", "texting", "record", "dinner", "friday", "coming"]},
    "comments": [card("s3", 0, "h.nguy3n07", "He's gonna go into a hyperbolic time chamber and train", 0, 470, hold=2.4, delay=0.3)],
    "stickers": [
        cal("22", "REUNION IN"),
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "$2,280", RED, 640, 100, angle=-4, hold=1.8, delay=1.6),
        st("s3", 1, "-9,000 AURA", RED, 580, 90, angle=5, delay=1.4),
        st("s3", 2, "ONE. ARM.", DARK, 580, 90, fg=WHT, angle=-4, delay=0.8),
        st("s3", 3, "HAS: $101", YEL, 580, 90, fg=BLK, angle=4, delay=1.4),
        st("s3", 4, "NOT A BUSINESS MEETING", PINK, 580, 56, angle=-3, delay=2.4),
        st("s3", 5, "I'M COMING.", RED, 580, 96, angle=4, delay=0.8),
        st("sv", 0, "SEND THIS TO YOUR GYM BUDDY", YEL, 1340, 44, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 9", "FACE, MEET MAT"],
    "chat": {"name": "Brock", "sub": "the bully", "msgs": [["them", "52?"], ["them", "tab's double now"], ["them", "$2,280 ceo"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "DINNER W/ TARA  or  TELL THE TRUTH"},
    "beats": [{"scene": "sc", "line": 0, "image": "danny_d08_brock.jpg"}, {"scene": "s3", "line": 0, "image": "danny_d08_chamber.jpg"},
              {"scene": "s3", "line": 1, "image": "danny_d08_mat.jpg"}, {"scene": "s3", "line": 2, "image": "danny_d08_hook.jpg"},
              {"scene": "s3", "line": 3, "image": "danny_d08_wallet.jpg"}, {"scene": "s3", "line": 4, "image": "danny_d08_tara.jpg"},
              {"scene": "s3", "line": 5, "image": "danny_d08_coming.jpg"}, {"scene": "sv", "line": 0, "image": "danny_d08_tara.jpg"}],
    "cover_image": "danny_d08_mat.jpg"})
save("danny_d08", c)

# ---------------- MALIK Day 13: ask Jada (kennydaakidd 'Jada ig', 1 like = 2)
c = load("malik_d11")
c.update({
    "image": "malik_d13_hook.jpg", "pill": "SEASON 1  •  DAY 13 / 30",
    "hook": ["He asked his ex", "to the tourney.", "Left hand only."],
    "name_line": "Day 13: Ask Jada.", "sub_line": "You voted  •  ask Jada",
    "notif": {"from": "Mom", "msg": "chem test is TOMORROW. why are you in the gym", "emoji": "", "color": [52, 199, 89]}, "notif_line": 1,
    "options": [["🧪", "Cram chem with Tyler tonight"], ["🎥", "Watch Dez's film tonight"]],
    "script": {
        "s1": [[0.1, "You voted: ask Jada to the tourney. Coach says left hand only. So he wrote her a note. Left-handed."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Jada texted. Did you write this with your foot? Come to your turkey?"]],
        "s3": [[0.1, "Attempt two: Tyler's plan. Spell it in basketballs on the court. They ran out at T."],
               [0.1, "Attempt three: he just asked. Out loud. In the library. The librarian shushed him."],
               [0.1, "Jada said: okay. Front row. Ace your test first. Coach Reyes: that's one."],
               [0.1, "Then her phone lit up. Dez. Saved you a seat. On our side."]],
        "sv": [[0.1, "Cram chem with Tyler tonight, or watch Dez's film? What should Malik do?"]]},
    "hud": {"tiles": [{"label": "DAY", "value": "13/30", "color": YEL},
                      {"label": "OVR", "value": "78", "color": [255, 150, 60]},
                      {"label": "HYPE", "value": "85/100", "from": "37/100", "at": ["s1", 0], "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["jada", "tourney", "left", "note", "tyler", "basketballs", "t", "library", "librarian", "front", "row", "test", "one", "dez", "seat", "side"]},
    "comments": [card("s1", 0, "kennydaakidd", "Jada ig", 1, 470, hold=2.2),
                 card("s3", 0, "kennydaakidd", "Jada ig", 1, 470, hold=2.0, delay=0.3)],
    "stickers": [
        cal("5", "TOURNEY IN"),
        st("sc", 0, "TURKEY??", RED, 640, 96, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "OUT OF BALLS", RED, 580, 84, angle=5, delay=1.6),
        st("s3", 1, "SHHHHH", DARK, 580, 100, fg=WHT, angle=-4, delay=1.6),
        st("s3", 2, "THAT'S ONE.", GREEN, 580, 90, angle=-3, delay=2.4),
        st("s3", 3, "OUR SIDE??", RED, 580, 100, angle=4, delay=1.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO ASKS IN PUBLIC", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 13", "C0ME 2 MY T"],
    "chat": {"name": "Jada", "sub": "the ex", "msgs": [["them", "did u write this w ur foot"], ["them", "come to ur TURKEY??"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "CRAM W/ TYLER  or  DEZ'S FILM"},
    "beats": [{"scene": "sc", "line": 0, "image": "malik_d13_jada.jpg"}, {"scene": "s3", "line": 0, "image": "malik_d13_balls.jpg"},
              {"scene": "s3", "line": 1, "image": "malik_d13_shh.jpg"}, {"scene": "s3", "line": 2, "image": "malik_d13_yes.jpg"},
              {"scene": "s3", "line": 3, "image": "malik_d13_dez.jpg"}, {"scene": "sv", "line": 0, "image": "malik_d13_hook.jpg"}],
    "cover_image": "malik_d13_hook.jpg"})
save("malik_d13", c)

# ---------------- ROSIE Day 12: classic ramen for real (i_jess_1996_i)
c = load("rosie_d11")
c.update({
    "image": "rosie_d12_hook.jpg", "pill": "DAY 12 / 30",
    "hook": ["Ramen for real.", "Noodles in the broth.", "Now it's mud."],
    "name_line": "Day 12: Ramen.", "sub_line": "You voted  •  classic ramen",
    "stats": [["Knife skills", 6], ["Flavor", 10], ["Plating", 8], ["Speed", 8], ["Confidence", 9]],
    "notif": {"from": "Chef Marco", "msg": "why does my kitchen smell like ramen", "emoji": "", "color": [214, 64, 46]}, "notif_line": 3,
    "options": [["🍽️", "Invite judge Dee to taste it"], ["🕵️", "Send Milo to spy on Julian's dish"]],
    "script": {
        "s1": [[0.1, "You voted: make the ramen for real. Classic. She cooked the noodles in the broth. Now it's mud."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Julian texted. Milo says the ramen is fake. So why does your kitchen smell like ramen?"]],
        "s3": [[0.1, "The trick: cook the noodles in their own pot. Broth stays clear."],
               [0.1, "Egg one: twelve minutes. A rubber ball."],
               [0.1, "Egg two: six and a half minutes, then ice. Jammy."],
               [0.1, "Chef Marco tasted it. Silence. Who taught you this?"],
               [0.1, "Then the back door opened. Julian. Milo. Home. Now."]],
        "sv": [[0.1, "Invite judge Dee to taste it, or send Milo to spy on Julian's dish? What should Rosie do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "19", "color": YEL},
                      {"label": "SKILL", "value": "82%", "from": "80%", "at": ["s3", 2], "color": [120, 225, 120]},
                      {"label": "BUZZ", "value": "95/100", "from": "51/100", "at": ["s1", 0], "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["noodles", "broth", "mud", "own", "pot", "clear", "twelve", "rubber", "six", "half", "ice", "jammy", "marco", "silence", "julian", "milo", "home"]},
    "comments": [card("s1", 0, "i_jess_1996_i", "Ramen", 0, 470, hold=2.0),
                 card("s1", 0, "i_jess_1996_i", "Classic", 0, 600, hold=1.8, delay=0.8)],
    "stickers": [
        cal("19", "COOK-OFF IN"),
        st("sc", 0, "BUSTED", RED, 640, 96, angle=-4, hold=1.8, delay=1.8),
        st("s3", 0, "THE TRICK: NOODLES IN THEIR OWN POT", YEL, 580, 44, fg=BLK, angle=-3, hold=2.2, delay=0.6),
        st("s3", 1, "BOING", RED, 580, 100, angle=5, delay=0.8),
        st("s3", 2, "6.5 MIN + ICE", GREEN, 580, 84, angle=-4, delay=1.2),
        st("s3", 3, "+3,000 AURA", GREEN, 580, 90, angle=4, delay=1.4),
        st("s3", 4, "MILO. HOME. NOW.", [74, 108, 247], 580, 76, angle=-3, delay=1.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO LIVES ON INSTANT RAMEN", YEL, 1340, 34, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 12", "RAMEN MUD"],
    "chat": {"name": "Julian", "sub": "the ex · the favorite", "msgs": [["them", "milo says the ramen is fake"], ["them", "so why does ur kitchen smell like ramen"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "DEE TASTES IT  or  MILO SPIES"},
    "beats": [{"scene": "sc", "line": 0, "image": "rosie_d12_julian.jpg"}, {"scene": "s3", "line": 0, "image": "rosie_d12_hook.jpg"}, {"scene": "s3", "line": 1, "image": "rosie_d12_egg.jpg"},
              {"scene": "s3", "line": 2, "image": "rosie_d12_jammy.jpg"}, {"scene": "s3", "line": 3, "image": "rosie_d12_marco.jpg"},
              {"scene": "s3", "line": 4, "image": "rosie_d12_door.jpg"}, {"scene": "sv", "line": 0, "image": "rosie_d12_jammy.jpg"}],
    "cover_image": "rosie_d12_hook.jpg"})
save("rosie_d12", c)

# ---------------- WES Day 6: crowd's choice, tell Brooke why. Sunday boss result: Butt Goblin survives (0 real hits) -> Wrapper Wraith 2,200
c = load("horde_story_d04")
c.update({
    "image": "wes_d06_hook.jpg", "pill": "SEASON 1  •  DAY 6 / 30",
    "hook": ["Why he threw it:", "it was THEIR cup.", "First date order."],
    "name_line": "Day 6: The truth.", "sub_line": "Crowd's choice  •  tell Brooke why",
    "notif": {"from": "Ranger Cole", "msg": "WES. IS SHE CRYING OR LAUGHING.", "emoji": "", "color": [60, 110, 71]}, "notif_line": 3,
    "options": [["🤝", "Ask Cole for a truce"], ["🔦", "Night patrol with Brooke"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: tell Brooke why he threw the cup. It was their cup. Their first date order."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Brooke texted. Okay. Playground. Six P M. The truth this time."]],
        "s3": [[0.1, "He rehearsed. Nine times. To the trash can."],
               [0.1, "The truth: a red light. Her, in Cole's truck. Their lemonade in his hand. He panicked. He threw."],
               [0.1, "Brooke: you threw our cup at my boyfriend?"],
               [0.1, "Then Cole. Wes. Is she crying or laughing. Which one."],
               [0.1, "Midnight: the Butt Goblin's deadline. Real hits from you: zero. He survived. The Wrapper Wraith is next."]],
        "sv": [[0.1, "Ask Cole for a truce, or night patrol with Brooke? What should Wes do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "24", "color": YEL},
                      {"label": "PARK CLEAN", "value": "12%", "from": "9%", "at": ["s3", 1], "color": [120, 225, 120]},
                      {"label": "HORDE HP", "value": "2,200", "from": "2,700", "at": ["s3", 4], "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["rehearsed", "nine", "trash", "can", "red", "light", "cole's", "truck", "lemonade", "panicked", "threw", "our", "cup", "boyfriend", "crying", "laughing", "butt", "goblin", "zero", "wrapper", "wraith"]},
    "comments": [],
    "stickers": [
        cal("24", "DAYS LEFT"),
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "THE TRUTH", [224, 90, 140], 640, 90, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "REHEARSAL #9", YEL, 580, 84, fg=BLK, angle=5, delay=1.0),
        st("s3", 1, "-6,000 AURA", RED, 580, 90, angle=-4, delay=3.0),
        st("s3", 2, "OUR CUP??", RED, 580, 100, angle=4, delay=0.8),
        st("s3", 4, "REAL HAULS ONLY: COMMENT YOURS + CITY", YEL, 580, 40, fg=BLK, angle=-3, hold=2.4, delay=2.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO PANICS AT RED LIGHTS", YEL, 1340, 36, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 6", "THEIR CUP"],
    "chat": {"name": "Brooke", "sub": "the ex", "msgs": [["them", "ok. playground. 6pm."], ["them", "the truth this time"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TRUCE W/ COLE  or  PATROL W/ BROOKE"},
    "beats": [{"scene": "sc", "line": 0, "image": "wes_d06_brooke.jpg"}, {"scene": "s3", "line": 0, "image": "wes_d06_can.jpg"},
              {"scene": "s3", "line": 1, "image": "wes_d06_light.jpg"}, {"scene": "s3", "line": 2, "image": "wes_d06_told.jpg"},
              {"scene": "s3", "line": 3, "image": "wes_d06_cole.jpg"}, {"scene": "s3", "line": 4, "image": "wes_d06_goblin.jpg"},
              {"scene": "sv", "line": 0, "image": "wes_d06_hook.jpg"}],
    "cover_image": "wes_d06_hook.jpg"})
save("horde_story_d06", c)
