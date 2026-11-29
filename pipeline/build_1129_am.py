"""Builds the Nov 29 morning bonus configs (Jess T5 = vote wording without '1 or 2', on the T3 35-40 s length that passed;
Theo, Danny, Wes) from the Nov 28 morning configs."""
import json, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes")
def load(n): return json.load(open(os.path.join(E, n + ".json")))
def save(n, c): json.dump(c, open(os.path.join(E, n + ".json"), "w"), indent=1, ensure_ascii=False); print(n)
YEL, RED, BLUE, DARK, GREEN, PINK, GREY = [255, 214, 102], [235, 80, 95], [90, 150, 240], [40, 40, 48], [102, 200, 92], [236, 110, 160], [190, 195, 205]
BLK, WHT = [15, 15, 15], [255, 255, 255]
def st(scene, line, text, bg, y, size, angle=-3, hold=1.6, delay=0.3, fg=None, **kw):
    d = {"scene": scene, "line": line, "text": text, "bg": bg, "y": y, "angle": angle, "size": size, "hold": hold, "delay": delay}
    if fg: d["fg"] = fg
    d.update(kw); return d
def card(scene, line, user, text, likes, y, hold=2.4, delay=0.15):
    return {"scene": scene, "line": line, "delay": delay, "user": user, "text": text, "likes": likes, "y": y, "hold": hold}

# ---------------- Jess: T5 (vote wording without "1 or 2"), everything else = the T3 bonus that passed (35-40 s, af_bella 1.18, no motion, captions y1500 s3)
c = load("jess_bonus_1128")
c.update({
    "image": "jess_b1129_hook.jpg", "pill": "DAY 8 / 30  •  BONUS",
    "hook": ["\"He never shuts", "up about you.\"", "She's up at 3 AM."], "hook_emoji": "🌙",
    "name_line": "Sunday, 3 AM.", "sub_line": "Bonus  •  Day 9 drops tonight",
    "stats": [["Hair", 6], ["Skin", 8], ["Style", 6], ["Fitness", 5], ["Confidence", 9]],
    "notif": {"from": "Mom", "msg": "why is your light on. it's 3am", "emoji": "", "color": [52, 199, 89]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "23", "color": YEL}, {"label": "GLOW-UP", "value": "68%", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "script": {
        "s1": [[0.1, "Her ex's girlfriend said: Ryan never shuts up about you. Jess replayed it until three A M."],
               [0.1, "Then her phone lit up."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ryan. You up? Sienna showed me your glam pic. You looked..."],
               [0.1, "Then he stopped typing. She sent: ha. Twelfth time."]],
        "s3": [[0.1, "Attempt one: she texted Mom. He means pretty. Go to sleep."],
               [0.1, "Attempt two: she googled it. Forty tabs. No answer."],
               [0.1, "Attempt three: a text to Sienna. What exactly did he say? Her thumb hovered for an hour."],
               [0.1, "Seven A M. Walter called. Lesson one at ten. Flat shoes. He's wearing the blush tie."],
               [0.1, "Then Sienna texted first: brunch? I have tea."],
               [0.1, "And Ryan started typing again."]],
        "sv": [[0.1, "Dance lessons with Walter, or ask Sienna what Ryan said?"],
               [0.1, "What should Jess do?"]]},
    "captions": {"scenes": ["s3"], "y": 1500, "keywords": ["mom", "pretty", "sleep", "googled", "forty", "tabs", "sienna", "hovered", "hour", "walter", "ten", "flat", "blush", "brunch", "tea", "ryan", "typing"]},
    "comments": [card("s1", 0, "mads.xoxo14", "dance lessons", 0, 1450, hold=2.2), card("sv", 0, "mads.xoxo14", "dance lessons", 0, 1650, hold=2.6, delay=0.3)],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "23", "y": 1400, "hold": 2.0},
        st("s1", 1, "3:04 AM", DARK, 520, 90, fg=WHT, angle=-3, delay=0.1, hold=1.4),
        st("sc", 1, "HA #12", GREY, 1000, 100, fg=[20, 20, 20], angle=-4, hold=1.6, delay=0.2),
        st("s3", 0, "GO TO SLEEP", [52, 199, 89], 540, 84, angle=4, delay=1.8, hold=1.4),
        st("s3", 1, "TABS: 40", RED, 540, 90, angle=-4, delay=1.4, hold=1.4),
        st("s3", 2, "NOT SENT", BLUE, 540, 90, angle=3, delay=1.8, hold=1.4),
        st("s3", 3, "FLAT SHOES", YEL, 540, 84, fg=BLK, angle=-4, delay=1.8, hold=1.6),
        st("s3", 4, "SHE HAS TEA", PINK, 540, 84, angle=4, delay=0.9, hold=1.4),
        st("sv", 0, "DANCE LEADS 1-0", YEL, 580, 72, fg=BLK, angle=-3, delay=0.3, hold=2.2)],
    "cover_title": ["DAY 8.5", "212 REPLAYS"],
    "chat": {"name": "Ryan", "sub": "the ex · best man", "msgs": [["them", "u up"], ["them", "sienna showed me ur glam pic"], ["them", "u looked"], ["me", "ha"]]},
    "open_vote": {"title": "HER MOVE?", "hint": "DANCE W/ WALTER  or  ASK SIENNA"},
    "beats": [{"scene": "sc", "line": 0, "image": "jess_b1129_ha.jpg"},
              {"scene": "s3", "line": 0, "image": "jess_b1129_mom.jpg"},
              {"scene": "s3", "line": 1, "image": "jess_b1129_tabs.jpg"},
              {"scene": "s3", "line": 2, "image": "jess_b1129_hover.jpg"},
              {"scene": "s3", "line": 3, "image": "jess_b1129_walter.jpg"},
              {"scene": "s3", "line": 4, "image": "jess_b1129_brunch.jpg"},
              {"scene": "sv", "line": 0, "image": "jess_b1129_brunch.jpg"}],
    "cover_image": "jess_b1129_hook.jpg"})
save("jess_bonus_1129", c)

# ---------------- Theo: suit pickup (vote stays open: tell Maya vs a real haircut; 0 votes so far)
c = load("theo_bonus_1128")
c.update({
    "image": "theo_b1129_hook.jpg", "pill": "SEASON 1  •  SUNDAY MORNING",
    "hook": ["The suit is done.", "4 people asked", "who it's for."], "hook_emoji": "🤵",
    "name_line": "Sunday morning.", "sub_line": "Bonus  •  Day 13 drops tonight",
    "notif": {"from": "Mom", "msg": "SO?? WHO IS IT FOR", "emoji": "", "color": [52, 199, 89]}, "notif_line": 2, "notif_y": 380,
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "19", "color": YEL}, {"label": "GLOW-UP", "value": "78%", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "94/100", "color": RED}]},
    "script": {
        "s1": [[0.1, "Sunday. Theo picked up the suit for his ex's Christmas party. Four people asked who it's for."],
               [0.1, "Before ten A M."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Maya: my mom says your suit is done. So?"],
               [0.1, "He sent: k."]],
        "s3": [[0.1, "Person one: the tailor. Maya's mom. Pins in her mouth. Who's it for, honey?"],
               [0.1, "Person two: Mom. In all caps. Person three: Jake. Nice suit, champ. Who's it for?"],
               [0.1, "Then the mirror. Suit: ten out of ten. Brows: ten out of ten. Hair: still Day One."],
               [0.1, "The tailor: nice suit. Shame about the hair."],
               [0.1, "Person four: Maya. So? She's typing."]],
        "sv": [[0.1, "Tell Maya who the suit is for, or get a real haircut? What should Theo do?"]]},
    "captions": {"scenes": ["s3"], "y": 1180, "keywords": ["one", "two", "three", "four", "tailor", "pins", "honey", "mom", "jake", "champ", "mirror", "ten", "hair", "shame", "maya", "typing"]},
    "comments": [],
    "stickers": [
        st("s1", 1, "ASKED: 4", RED, 560, 110, angle=-5, delay=0.1, hold=1.4),
        st("sc", 1, "K.", GREY, 1000, 120, fg=[20, 20, 20], angle=4, delay=0.5, hold=1.3),
        st("s3", 0, "MMF?", YEL, 560, 100, fg=BLK, angle=4, delay=1.6, hold=1.3),
        st("s3", 1, "CHAMP.", RED, 560, 100, angle=-4, delay=2.6, hold=1.3),
        st("s3", 3, "-3,000 AURA", RED, 800, 90, angle=4, delay=1.0, hold=1.4),
        st("s3", 4, "ANSWERED: 0", DARK, 800, 80, fg=YEL, angle=-3, delay=0.6, hold=1.4),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, delay=0.4, hold=2.0),
        st("sv", 0, "SEND TO YOUR FRIEND WHO REPLIES K", YEL, 1290, 44, fg=BLK, angle=-3, delay=2.4, hold=3.0)],
    "cover_title": ["BONUS", "SHAME ABOUT THE HAIR"],
    "chat": {"name": "Maya", "sub": "", "msgs": [["them", "my mom says ur suit is done"], ["them", "so...?"], ["me", "k"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TELL MAYA  or  A REAL HAIRCUT"},
    "beats": [{"scene": "sc", "line": 0, "image": "theo_b1129_maya.jpg"},
              {"scene": "s3", "line": 0, "image": "theo_b1129_tailor.jpg"},
              {"scene": "s3", "line": 1, "image": "theo_b1129_jake.jpg"},
              {"scene": "s3", "line": 2, "image": "theo_b1129_mirror.jpg"},
              {"scene": "s3", "line": 3, "image": "theo_b1129_shame.jpg"},
              {"scene": "s3", "line": 4, "image": "theo_b1129_maya.jpg"},
              {"scene": "sv", "line": 0, "image": "theo_b1129_hook.jpg"}],
    "cover_image": "theo_b1129_shame.jpg"})
save("theo_bonus_1129", c)

# ---------------- Danny: rematch morning (vote stays open: IntelliStudy vs Tara coaches; 0 clear votes)
c = load("danny_bonus_1128")
c.update({
    "image": "danny_b1129_hook.jpg", "pill": "DAY 7 / 30  •  BONUS",
    "hook": ["8 hrs push-ups.", "8 hrs cocoa.", "Same 8 hours."], "hook_emoji": "☕",
    "name_line": "Sunday morning.", "sub_line": "Bonus  •  Day 8 drops tonight",
    "notif": {"from": "Mom", "msg": "why is the CEO doing push-ups at the stand", "emoji": "", "color": [52, 199, 89]}, "notif_line": 4, "notif_y": 380,
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "24", "color": YEL}, {"label": "MONEY", "value": "6/10", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "script": {
        "s1": [[0.1, "Rematch day. A hundred push-ups by noon, or he pays his bully's bar tab twice."],
               [0.1, "A commenter said: do both. So he did. At once."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Brock: noon. Bring your wallet."],
               [0.1, "CEO."]],
        "s3": [[0.1, "The plan: one push-up, one cocoa. Push-up one. Cocoa one. Cocoa on the customer."],
               [0.1, "Then Brock walked by, bought a cocoa, and left a review."],
               [0.1, "One star. Still hot. Still rude. See you at noon."],
               [0.1, "Then Tara texted. Noon, right? Want a coach? Not for free."],
               [0.1, "Final tally: thirty-one push-ups. Nine cocoas. One burn. Eleven fifty-nine."]],
        "sv": [[0.1, "Study business on IntelliStudy, or ask Tara to coach his push-ups? What should Danny do?"]]},
    "captions": {"scenes": ["s3"], "y": 1200, "keywords": ["push-up", "cocoa", "customer", "brock", "review", "one", "star", "noon", "tara", "coach", "free", "thirty-one", "nine", "burn"]},
    "comments": [card("s1", 1, "h.nguy3n07", "Do both 8 hours working out 8 hours side hustling", 1, 1450, hold=2.6, delay=0.2),
                 card("sv", 0, "h.nguy3n07", "Do both 8 hours working out 8 hours side hustling", 1, 1650, hold=2.6, delay=0.3)],
    "stickers": [
        st("s1", 0, "REMATCH: NOON", RED, 560, 90, angle=-4, delay=0.1, hold=1.4),
        st("sc", 1, "+0 AURA", GREY, 1000, 90, fg=[20, 20, 20], angle=4, delay=0.4, hold=1.3),
        st("s3", 0, "-4,000 AURA", RED, 560, 90, angle=5, delay=2.4, hold=1.3),
        st("s3", 2, "★☆☆☆☆", YEL, 560, 100, fg=BLK, angle=-4, delay=0.2, hold=1.4),
        st("s3", 3, "+300 AURA", GREEN, 560, 90, angle=-4, delay=1.2, hold=1.3),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, delay=0.3, hold=2.0),
        st("sv", 0, "SEND TO YOUR FRIEND WITH 3 JOBS", YEL, 1290, 44, fg=BLK, angle=-3, delay=2.6, hold=3.0)],
    "cover_title": ["BONUS", "THE COCOA SPILL"],
    "chat": {"name": "Brock", "sub": "the bully", "msgs": [["them", "noon."], ["them", "bring ur wallet"], ["them", "ceo"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "INTELLISTUDY  or  TARA COACHES"},
    "beats": [{"scene": "sc", "line": 0, "image": "danny_b1129_brock.jpg"},
              {"scene": "s3", "line": 0, "image": "danny_b1129_pour.jpg"},
              {"scene": "s3", "line": 1, "image": "danny_b1129_review.jpg"},
              {"scene": "s3", "line": 3, "image": "danny_b1129_tara.jpg"},
              {"scene": "s3", "line": 4, "image": "danny_b1129_tally.jpg"},
              {"scene": "sv", "line": 0, "image": "danny_b1129_hook.jpg"}],
    "cover_image": "danny_b1129_pour.jpg"})
save("danny_bonus_1129", c)

# ---------------- Wes: the cup came back (vote stays open: tell Brooke why vs truce with Cole; 0 votes, 0 hauls)
c = load("horde_story_bonus_1128")
c.update({
    "image": "wes_b1129_hook.jpg", "pill": "THE TRASH HORDE  •  BONUS",
    "hook": ["The cup he threw", "came back.", "It has his name."], "hook_emoji": "🥤",
    "name_line": "Sunday, 6 AM.", "sub_line": "Bonus  •  Day 6 tonight",
    "notif": {"from": "Brooke", "msg": "so? why?", "emoji": "", "color": [236, 110, 160]}, "notif_line": 3, "notif_y": 380,
    "script": {
        "s1": [[0.1, "The cup Wes threw out his car window. The one that hit his ex's boyfriend. It came back."],
               [0.1, "It still has his name on it."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ranger Cole: Wes. There's a cup at my door."],
               [0.1, "It has your name on it."]],
        "s3": [[0.1, "Attempt one: the trash can. The cup climbed out."],
               [0.1, "Attempt two: he walked it to the far bin. Got home. It was in his hoodie pocket. Waiting."],
               [0.1, "Then Brooke texted: so? Why did you throw the cup? Call me."],
               [0.1, "Then Cole: Wes. My office. Noon. And the Butt Goblin's deadline is tonight."]],
        "sv": [[0.1, "Tell Brooke why he threw the cup, or ask Cole for a truce? What should Wes do?"],
               [0.1, "And real litter you pick up hits the Horde. Comment your haul and city."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "25", "color": YEL}, {"label": "PARK CLEAN", "value": "9%", "color": [120, 225, 120]},
                      {"label": "HORDE HP", "value": "2,700", "from": "2,600", "at": ["s3", 3], "color": RED}]},
    "captions": {"scenes": ["s3"], "y": 1200, "keywords": ["trash", "climbed", "out", "pocket", "waiting", "brooke", "why", "call", "cole", "office", "noon", "goblin", "tonight"]},
    "comments": [],
    "stickers": [
        st("s1", 1, "NAME: WES", DARK, 560, 100, fg=YEL, angle=-4, delay=0.1, hold=1.4),
        st("sc", 1, "ALL CAPS COLE", GREY, 1000, 80, fg=[20, 20, 20], angle=4, delay=0.6, hold=1.3),
        st("s3", 1, "-2,000 AURA", RED, 560, 90, angle=4, delay=2.0, hold=1.3),
        st("s3", 0, "9 IN 10 LITTER PIECES: UNDER 4 INCHES (KAB)", YEL, 560, 36, fg=BLK, angle=3, delay=0.5, hold=2.4),
        st("s3", 3, "HORDE +100 (0 HITS YESTERDAY)", RED, 800, 50, angle=-3, delay=1.4, hold=1.6),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, delay=0.3, hold=2.0),
        st("sv", 1, "SEND TO THE FRIEND WHOSE MISTAKES FOLLOW THEM", YEL, 1290, 38, fg=BLK, angle=-3, delay=0.3, hold=3.0)],
    "cover_title": ["BONUS", "THE CUP CAME BACK"],
    "chat": {"name": "Ranger Cole", "sub": "his boss (her bf)", "msgs": [["them", "WES."], ["them", "THERE'S A CUP AT MY DOOR."], ["them", "IT HAS YOUR NAME ON IT."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TELL BROOKE WHY  or  TRUCE W/ COLE"},
    "beats": [{"scene": "sc", "line": 0, "image": "wes_b1129_cole.jpg"},
              {"scene": "s3", "line": 0, "image": "wes_b1129_bin.jpg"},
              {"scene": "s3", "line": 1, "image": "wes_b1129_pocket.jpg"},
              {"scene": "s3", "line": 2, "image": "wes_b1129_brooke.jpg"},
              {"scene": "s3", "line": 3, "image": "wes_b1129_goblin.jpg"},
              {"scene": "sv", "line": 0, "image": "wes_b1129_hook.jpg"}],
    "cover_image": "wes_b1129_bin.jpg"})
save("horde_story_bonus_1129", c)
