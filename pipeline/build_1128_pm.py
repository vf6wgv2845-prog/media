"""Nov 28 evening main run: Day episode configs (Jess D7-8, Theo D11-12, Danny D7, Malik D11-12, Rosie D11, Wes D4-5),
built from each page's last Day config (same engine keys). Time jumps per RUNBOOK 5r.1 (the Nov 27 evening run never ran)."""
import json, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes")
def load(n): return json.load(open(os.path.join(E, n + ".json")))
def save(n, c): json.dump(c, open(os.path.join(E, n + ".json"), "w"), indent=1, ensure_ascii=False); print(n)
YEL, RED, BLUE, DARK, GREEN, PINK = [255, 214, 102], [235, 80, 95], [90, 150, 240], [40, 40, 48], [120, 225, 120], [236, 110, 160]
BLK = [15, 15, 15]; WHT = [255, 255, 255]
def st(scene, line, text, bg, y, size, angle=-3, hold=1.6, delay=0.3, fg=None, **kw):
    d = {"scene": scene, "line": line, "text": text, "bg": bg, "y": y, "angle": angle, "size": size, "hold": hold, "delay": delay}
    if fg: d["fg"] = fg
    d.update(kw); return d
X = [[0.1, "x"]]

# ---------------- JESS Days 7-8 (baseline kept: af_bella 1.18, no motion, captions s3 y1500, 1-or-2 vote)
c = load("jess_d06")
c.update({
    "image": "jess_d07_hook.jpg", "pill": "DAYS 7-8 / 30",
    "hook": ["Full glam booked.", "The artist:", "her ex's girlfriend."],
    "name_line": "Days 7-8: Full glam.", "sub_line": "You voted  •  full glam",
    "stats": [["Hair", 6], ["Skin", 8], ["Style", 6], ["Fitness", 5], ["Confidence", 9]],
    "notif": {"from": "Grandma", "msg": "send me a picture. for the chat.", "emoji": "", "color": [150, 110, 220]},
    "options": [["💃", "Dance lessons with Walter"], ["💬", "Ask Sienna what Ryan said"]],
    "script": {
        "s1": [[0.1, "You voted: full glam. Only one artist was free. Sienna. Ryan's girlfriend."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Then Ryan texted."], [0.1, "Sienna says you're her two p.m. Be nice."], [0.1, "She sent: ha. Eleventh time."]],
        "s3": [[0.1, "Day seven. The lash glue shut her left eye. For an hour."],
               [0.1, "The contour. Mom said: you look like a referee."],
               [0.1, "Day eight, the redo. She looked... good. Really good."],
               [0.1, "Then Sienna said: honestly? Ryan never shuts up about you."]],
        "sv": [[0.1, "Dance lessons with Walter, or ask Sienna what Ryan said?"], [0.1, "Comment one or two."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "23", "color": YEL},
                      {"label": "GLOW-UP", "value": "68%", "from": "62%", "at": ["s3", 2], "color": GREEN},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "captions": {"scenes": ["s3"], "y": 1500, "keywords": ["lash", "glue", "left", "eye", "hour", "contour", "referee", "redo", "good", "sienna", "ryan", "honestly", "you"]},
    "comments": [{"scene": "s1", "line": 0, "user": "kambri_133", "text": "1", "likes": 0, "y": 470, "hold": 2.2},
                 {"scene": "sc", "line": 2, "delay": 0.5, "user": "kambri_133", "text": "1", "likes": 0, "y": 1790, "hold": 2.0}],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "23", "y": 1400, "hold": 2.0},
        st("s1", 0, "1 = FULL GLAM", YEL, 500, 70, fg=BLK, hold=1.8, delay=1.2),
        st("sc", 2, "HA #11", RED, 1000, 100, angle=4),
        st("s3", 0, "WINK MODE", [150, 110, 220], 560, 100, angle=-4, delay=1.0),
        st("s3", 1, "-5,000 AURA", RED, 560, 90, delay=0.9),
        st("s3", 2, "GLOW-UP +6%", [102, 200, 92], 560, 90, delay=0.9),
        st("s3", 3, "WAIT WHAT", YEL, 560, 100, fg=BLK, angle=4, delay=1.2)],
    "cover_title": ["DAYS 7-8", "WINK MODE"],
    "chat": {"name": "Ryan", "sub": "the ex · best man", "msgs": [["them", "sienna says ur her 2pm"], ["them", "be nice"], ["me", "ha"]]},
    "open_vote": {"title": "1 OR 2?", "hint": "1 = DANCE W/ WALTER   2 = ASK SIENNA"},
    "beats": [{"scene": "sc", "line": 0, "image": "jess_d07_ha.jpg"}, {"scene": "s3", "line": 0, "image": "jess_d07_lash.jpg"},
              {"scene": "s3", "line": 1, "image": "jess_d07_contour.jpg"}, {"scene": "s3", "line": 2, "image": "jess_d07_glow.jpg"},
              {"scene": "s3", "line": 3, "image": "jess_d07_sienna.jpg"}, {"scene": "sv", "line": 0, "image": "jess_d07_hook.jpg"}],
    "cover_image": "jess_d07_lash.jpg"})
save("jess_d07", c)

# ---------------- THEO Days 11-12: fix the brow for real (ivannn_720)
c = load("theo_d10")
c.update({
    "image": "theo_d11_hook.jpg", "pill": "SEASON 1  •  DAYS 11-12 / 30",
    "hook": ["He scrubbed off", "the Sharpie brow.", "It turned grey."],
    "name_line": "Days 11-12: The brow.", "sub_line": "You voted  •  fix the brow",
    "stats": [["Hair", 7], ["Skin", 7], ["Style", 7], ["Fitness", 8], ["Confidence", 10]],
    "notif": {"from": "Mom", "msg": "is that MY brow pencil", "emoji": "", "color": [52, 199, 89]}, "notif_line": 1,
    "options": [["🤵", "Tell Maya who the suit is for"], ["💈", "Get a real haircut"]],
    "script": {
        "s1": [[0.1, "You voted: fix the brow for real. He scrubbed off the Sharpie. It turned grey. A storm cloud."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Then Maya texted. So who is the suit for? Also, what is your eyebrow?"]],
        "s3": [[0.1, "Fix one: Mom's brow pencil. The shade was called autumn blaze."],
               [0.1, "Fix two: brow serum. Results in six weeks. The party is in eighteen days."],
               [0.1, "Day twelve: a real brow tint. Both brows. Finally."],
               [0.1, "Then Maya sat down two chairs over. Wait. Theo? Okay. Who is the suit for?"]],
        "sv": [[0.1, "Tell Maya who the suit is for, or get a real haircut? What should Theo do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "19", "color": YEL},
                      {"label": "GLOW-UP", "value": "78%", "from": "74%", "at": ["s3", 2], "color": GREEN},
                      {"label": "AURA", "value": "94/100", "from": "89/100", "at": ["s1", 0], "color": RED}]},
    "captions": {"scenes": ["s3"], "y": 1520, "keywords": ["mom's", "pencil", "autumn", "blaze", "serum", "six", "weeks", "eighteen", "tint", "both", "brows", "maya", "theo", "suit"]},
    "comments": [{"scene": "s1", "line": 0, "user": "ivannn_720", "text": "Fix the eye brow for REAL!!!", "likes": 0, "y": 470, "hold": 2.2},
                 {"scene": "s3", "line": 2, "delay": 0.3, "user": "ivannn_720", "text": "Fix the eye brow for REAL!!!", "likes": 0, "y": 470, "hold": 2.0}],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "19", "label": "PARTY IN", "x": 800, "y": 620, "hold": 2.0},
        st("s1", 0, "STORM CLOUD", DARK, 1150, 80, fg=WHT, delay=3.6),
        st("sc", 0, "-3,000 AURA", RED, 600, 90, angle=4, delay=1.4),
        st("s3", 0, "ORANGE", [217, 119, 43], 600, 100, angle=-5, delay=0.8),
        st("s3", 1, "6 WEEKS??", RED, 600, 100, angle=4, delay=1.0),
        st("s3", 2, "GLOW-UP +4%", [102, 200, 92], 600, 90, delay=0.8),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO DRAWS THEIR BROWS", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAYS 11-12", "STORM CLOUD"],
    "chat": {"name": "Maya", "sub": "the ex", "msgs": [["them", "so who is the suit for"], ["them", "also what is ur eyebrow"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TELL MAYA  or  REAL HAIRCUT"},
    "beats": [{"scene": "sc", "line": 0, "image": "theo_d11_chat.jpg"}, {"scene": "s3", "line": 0, "image": "theo_d11_orange.jpg"},
              {"scene": "s3", "line": 1, "image": "theo_d11_serum.jpg"}, {"scene": "s3", "line": 2, "image": "theo_d11_fixed.jpg"},
              {"scene": "s3", "line": 3, "image": "theo_d11_maya.jpg"}, {"scene": "sv", "line": 0, "image": "theo_d11_hook.jpg"}],
    "cover_image": "theo_d11_hook.jpg"})
save("theo_d11", c)

# ---------------- DANNY Day 7: side hustle (daniel_o0112); IntelliStudy option in the Day 8 vote
c = load("danny_d06")
c.update({
    "image": "danny_d07_hook.jpg", "pill": "DAY 7 / 30",
    "hook": ["Bar tab: $1,140.", "Danny has $11.", "Side hustle time."],
    "name_line": "Day 7: Side hustle.", "sub_line": "You voted  •  side hustle",
    "stats": [["Body", 5], ["Money", 6], ["Style", 3], ["Lies", 8], ["Confidence", 8]],
    "notif": {"from": "Reunion group chat", "msg": "brock: push-ups tomorrow. bring cash", "emoji": "", "color": BLUE}, "notif_line": 3,
    "options": [["📚", "Study business on IntelliStudy"], ["💪", "Ask Tara to coach his push-ups"]],
    "script": {
        "s1": [[0.1, "You voted: side hustle. The reunion bar tab is eleven forty. Danny has eleven dollars."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Brock texted. Heard you sell cocoa now. See you tomorrow. One hundred."]],
        "s3": [[0.1, "Hustle one: dog walking. Six dogs. One Danny. One fountain."],
               [0.1, "Hustle two: hot cocoa, three dollars, outside Brock's gym. Brock bought one."],
               [0.1, "Then left a review. One star. Hot. Rude. Would come back."],
               [0.1, "Then Tara ordered thirty cocoas for her run club. Is this a date, or a business?"]],
        "sv": [[0.1, "Study business on IntelliStudy, or ask Tara to coach his push-ups? What should Danny do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "24", "color": YEL},
                      {"label": "MONEY", "value": "6/10", "from": "5/10", "at": ["s3", 3], "color": GREEN},
                      {"label": "AURA", "value": "100/100", "from": "90/100", "at": ["s1", 0], "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["eleven", "forty", "dollars", "dog", "six", "fountain", "cocoa", "three", "brock", "review", "one", "star", "rude", "tara", "thirty", "date", "business"]},
    "comments": [{"scene": "s1", "line": 0, "user": "daniel_o0112", "text": "Skip the date and continue to work on himself", "likes": 0, "y": 470, "hold": 2.2},
                 {"scene": "s3", "line": 1, "delay": 0.2, "user": "h.nguy3n07", "text": "he could do 89", "likes": 0, "y": 470, "hold": 2.0}],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "24", "label": "REUNION IN", "x": 800, "y": 620, "hold": 2.0},
        st("sc", 0, "PUSH-UPS: TOMORROW", RED, 640, 64, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "SPLASH", BLUE, 600, 100, angle=5, delay=1.2),
        st("s3", 1, "+$3", GREEN, 600, 100, fg=BLK, angle=-4, delay=1.6),
        st("s3", 2, "★☆☆☆☆", YEL, 600, 100, fg=BLK, angle=4, delay=0.6),
        st("s3", 3, "+$90", GREEN, 600, 100, fg=BLK, angle=-4, delay=1.2),
        st("s3", 3, "STILL OWES $1,039", RED, 780, 64, angle=3, delay=2.4),
        st("sv", 0, "SEND THIS TO YOUR BROKE FRIEND", YEL, 1340, 44, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 7", "ONE STAR"],
    "chat": {"name": "Brock", "sub": "the bully", "msgs": [["them", "heard u sell cocoa now"], ["them", "see u tomorrow. 100."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "INTELLISTUDY  or  TARA COACHES"},
    "beats": [{"scene": "sc", "line": 0, "image": "danny_d07_brock.jpg"}, {"scene": "s3", "line": 0, "image": "danny_d07_dogs.jpg"},
              {"scene": "s3", "line": 1, "image": "danny_d07_cocoa.jpg"}, {"scene": "s3", "line": 2, "image": "danny_d07_review.jpg"},
              {"scene": "s3", "line": 3, "image": "danny_d07_tara.jpg"}, {"scene": "sv", "line": 0, "image": "danny_d07_hook.jpg"}],
    "cover_image": "danny_d07_review.jpg"})
save("danny_d07", c)

# ---------------- MALIK Days 11-12: study with Jada (crowd's choice, 0 votes)
c = load("malik_d10")
c.update({
    "image": "malik_d11_hook.jpg", "pill": "SEASON 1  •  DAYS 11-12 / 30",
    "hook": ["Study date.", "With his ex.", "Left hand only."],
    "name_line": "Days 11-12: Study with Jada.", "sub_line": "Crowd's choice  •  study with Jada",
    "stats": [["Shooting", 5], ["Handles", 9], ["Defense", 6], ["Basketball IQ", 9], ["Confidence", 10]],
    "notif": {"from": "Mom", "msg": "chem test. MONDAY. no C no tourney", "emoji": "", "color": [52, 199, 89]}, "notif_line": 1,
    "options": [["🎟️", "Ask Jada to the tourney"], ["🎥", "Watch Dez's film tonight"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: study with Jada. His ex. And Coach said left hand only."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Jada texted. Library, two p.m. Bring your notes. And your left hand. L O L."]],
        "s3": [[0.1, "Left-handed notes. Mole became M zero L three."],
               [0.1, "Then Tyler texted. Is this a date? I'm at table three. Watching."],
               [0.1, "Then Jada quizzed him. Five out of five. That's one... that's five."],
               [0.1, "Then her phone lit up. Dez. You're studying with him?"]],
        "sv": [[0.1, "Ask Jada to the tourney, or watch Dez's film tonight? What should Malik do?"]]},
    "hud": {"tiles": [{"label": "DAY", "value": "12/30", "color": YEL},
                      {"label": "OVR", "value": "78", "from": "76", "at": ["s3", 2], "color": [255, 150, 60]},
                      {"label": "HYPE", "value": "37/100", "from": "36/100", "at": ["s1", 0], "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["jada", "ex", "left", "hand", "mole", "zero", "three", "tyler", "date", "table", "five", "one", "dez", "phone"]},
    "comments": [],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "6", "label": "TOURNEY IN", "x": 800, "y": 620, "hold": 2.0},
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "STUDY DATE??", PINK, 640, 72, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "-800 AURA", RED, 600, 100, angle=5, delay=0.6),
        st("s3", 1, "TABLE 3", YEL, 600, 100, fg=BLK, angle=-4, delay=1.6),
        st("s3", 2, "THAT'S FIVE...", DARK, 600, 80, fg=WHT, angle=-3, delay=1.8),
        st("s3", 3, "DEZ??", RED, 600, 110, angle=4, delay=1.0),
        st("sv", 0, "SEND THIS TO YOUR STUDY BUDDY", YEL, 1340, 44, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAYS 11-12", "TABLE 3"],
    "chat": {"name": "Jada", "sub": "the ex", "msgs": [["them", "library. 2pm. bring ur notes"], ["them", "and ur LEFT hand lol"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "ASK JADA  or  DEZ'S FILM"},
    "beats": [{"scene": "sc", "line": 0, "image": "malik_d11_jada.jpg"}, {"scene": "s3", "line": 0, "image": "malik_d11_left.jpg"},
              {"scene": "s3", "line": 1, "image": "malik_d11_tyler.jpg"}, {"scene": "s3", "line": 2, "image": "malik_d11_cards.jpg"},
              {"scene": "s3", "line": 3, "image": "malik_d11_dez.jpg"}, {"scene": "sv", "line": 0, "image": "malik_d11_hook.jpg"}],
    "cover_image": "malik_d11_tyler.jpg"})
save("malik_d11", c)

# ---------------- ROSIE Day 11: confront the dishwasher (crowd's choice, 0 votes; IntelliStudy option lost 0-0, not picked)
c = load("rosie_d10")
c.update({
    "image": "rosie_d11_hook.jpg", "pill": "DAY 11 / 30",
    "hook": ["The leak was", "the dishwasher.", "He's Julian's brother."],
    "name_line": "Day 11: The dishwasher.", "sub_line": "Crowd's choice  •  confront him",
    "stats": [["Knife skills", 6], ["Flavor", 9], ["Plating", 8], ["Speed", 8], ["Confidence", 9]],
    "notif": {"from": "Chef Marco", "msg": "who is crying in my dish pit", "emoji": "", "color": [214, 64, 46]}, "notif_line": 2,
    "options": [["🍜", "Make the ramen for real"], ["🕵️", "Feed Julian more fake tips"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: confront the dishwasher. Julian's little brother. The leak."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Julian texted first. Heard you're confronting my brother. Be nice. He's sixteen."]],
        "s3": [[0.1, "She said hi. Milo started sobbing."],
               [0.1, "Julian pays him five dollars per tip. Every tip."],
               [0.1, "So she made him a grilled cheese. Counter-offer. Now he works for her."],
               [0.1, "Milo's first fake tip: she's making ramen. Julian: ramen?? Milo, answer me."]],
        "sv": [[0.1, "Make the ramen for real, or feed Julian more fake tips? What should Rosie do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "20", "color": YEL},
                      {"label": "SKILL", "value": "80%", "from": "78%", "at": ["s3", 2], "color": GREEN},
                      {"label": "BUZZ", "value": "51/100", "from": "35/100", "at": ["s1", 0], "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["dishwasher", "julian's", "brother", "leak", "milo", "sobbing", "five", "dollars", "tip", "grilled", "cheese", "counter-offer", "ramen", "julian"]},
    "comments": [],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "20", "label": "COOK-OFF IN", "x": 800, "y": 620, "hold": 2.0},
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "HE'S 16", RED, 640, 80, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "*SOBBING*", BLUE, 600, 96, angle=5, delay=0.6),
        st("s3", 1, "$5 PER TIP", RED, 600, 96, angle=-4, delay=1.0),
        st("s3", 2, "THE TRICK: BUTTER THE OUTSIDE, LOW HEAT", YEL, 780, 44, fg=BLK, angle=-3, hold=2.2, delay=1.4),
        st("s3", 3, "DOUBLE AGENT", DARK, 600, 90, fg=WHT, angle=4, delay=1.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO SPILLS EVERYTHING", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 11", "HE CRIED"],
    "chat": {"name": "Julian", "sub": "the ex · the favorite", "msgs": [["them", "heard ur \"confronting\" my brother"], ["them", "be nice. he's 16"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "RAMEN  or  MORE FAKE TIPS"},
    "beats": [{"scene": "sc", "line": 0, "image": "rosie_d11_julian.jpg"}, {"scene": "s3", "line": 0, "image": "rosie_d11_cry.jpg"},
              {"scene": "s3", "line": 1, "image": "rosie_d11_five.jpg"}, {"scene": "s3", "line": 2, "image": "rosie_d11_cheese.jpg"},
              {"scene": "s3", "line": 3, "image": "rosie_d11_ramen.jpg"}, {"scene": "sv", "line": 0, "image": "rosie_d11_hook.jpg"}],
    "cover_image": "rosie_d11_cry.jpg"})
save("rosie_d11", c)

# ---------------- WES Days 4-5: let Brooke help (crowd's choice, 0 votes). HORDE HP = real hauls only (0 hits: 2,600)
c = load("horde_story_d02")
c.update({
    "image": "wes_d04_hook.jpg", "pill": "SEASON 1  •  DAYS 4-5 / 30",
    "hook": ["His ex came to help.", "She picked up 40.", "He picked up 1. A hat."],
    "name_line": "Days 4-5: Brooke helps.", "sub_line": "Crowd's choice  •  let Brooke help",
    "notif": {"from": "Ranger Cole", "msg": "WHY IS SHE LAUGHING.", "emoji": "", "color": [60, 110, 71]}, "notif_line": 1,
    "options": [["🥤", "Tell Brooke why he threw the cup"], ["🤝", "Ask Cole for a truce"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: let Brooke help. Ten minutes. She picked up forty pieces. He picked up one. Cole's hat."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Ranger Cole texted. Wes. Why is she laughing. Stop being funny."]],
        "s3": [[0.1, "So he tried to look cool. Reached for a cup. Into the pond."],
               [0.1, "Day five. Two of them. One playground. Spotless."],
               [0.1, "The Butt Goblin is still at twenty-six hundred. Only real hauls hurt him. Deadline: tomorrow."],
               [0.1, "Then Brooke texted. Same time tomorrow? Also. Why did you throw the cup?"]],
        "sv": [[0.1, "Tell Brooke why he threw the cup, or ask Cole for a truce? What should Wes do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "25", "from": "27", "at": ["s3", 1], "color": YEL},
                      {"label": "PARK CLEAN", "value": "9%", "from": "4%", "at": ["s3", 1], "color": GREEN},
                      {"label": "HORDE HP", "value": "2,600", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["brooke", "forty", "one", "hat", "cole", "pond", "playground", "spotless", "butt", "goblin", "real", "hauls", "tomorrow", "cup"]},
    "comments": [],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "25", "label": "DAYS LEFT", "x": 800, "y": 620, "hold": 2.0},
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "ALL CAPS", [60, 110, 71], 640, 80, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "-4,000 AURA", RED, 600, 100, angle=5, delay=1.0),
        st("s3", 1, "PARK CLEAN +5%", [102, 200, 92], 600, 80, angle=-3, delay=0.8),
        st("s3", 2, "REAL HAULS ONLY: COMMENT YOURS + CITY", YEL, 780, 40, fg=BLK, angle=-3, hold=2.4, delay=1.2),
        st("s3", 3, "THE CUP", RED, 600, 110, angle=4, delay=1.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO'S STILL FRIENDS WITH THEIR EX", YEL, 1340, 36, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAYS 4-5", "INTO THE POND"],
    "chat": {"name": "Ranger Cole", "sub": "the ranger · Brooke's bf", "msgs": [["them", "WES."], ["them", "WHY IS SHE LAUGHING."], ["them", "STOP BEING FUNNY."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TELL HER WHY  or  TRUCE W/ COLE"},
    "beats": [{"scene": "sc", "line": 0, "image": "wes_d04_cole.jpg"}, {"scene": "s3", "line": 0, "image": "wes_d04_pond.jpg"},
              {"scene": "s3", "line": 1, "image": "wes_d04_clean.jpg"}, {"scene": "s3", "line": 2, "image": "wes_b1128_goblin.jpg"},
              {"scene": "s3", "line": 3, "image": "wes_d04_brooke.jpg"}, {"scene": "sv", "line": 0, "image": "wes_d04_hook.jpg"}],
    "cover_image": "wes_d04_pond.jpg"})
save("horde_story_d04", c)
