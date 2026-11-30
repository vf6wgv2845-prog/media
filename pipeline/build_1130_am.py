"""Builds the Nov 30 (Mon) morning bonus configs from the Nov 29 morning configs.
Jess: T6 seamless loop ending (T5 natural-question wording passed and stays); Theo, Danny, Wes: bonus beats that keep the vote open."""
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

# ---------------- Jess: T6 = seamless loop (last frame = hook image, last voice line leads into the hook). Everything else = the T5 bonus.
c = load("jess_bonus_1129")
c.update({
    "image": "jess_b1130_hook.jpg", "pill": "DAY 9 / 30  •  BONUS",
    "hook": ["The bridal dance", "has a LIFT.", "Her ex lifts her."], "hook_emoji": "💃",
    "name_line": "Monday, 7 AM.", "sub_line": "Bonus  •  Day 10 drops tonight",
    "stats": [["Hair", 6], ["Skin", 8], ["Style", 6], ["Fitness", 6], ["Confidence", 9]],
    "options": [["🥂", "Brunch with Sienna"], ["💃", "Practice with Ryan"]],
    "notif": {"from": "Mom", "msg": "sent a video to the family chat", "emoji": "", "color": [52, 199, 89]}, "notif_line": 3,
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "22", "color": YEL}, {"label": "GLOW-UP", "value": "70%", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "script": {
        "s1": [[0.1, "Her sister just added a lift to the bridal party dance. Her ex, Ryan, has to lift her."],
               [0.1, "In front of everyone."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ryan: Chloe says there's a lift. Who lifts who? Asking for my back."],
               [0.1, "She sent: ha. Fourteenth time."]],
        "s3": [[0.1, "Attempt one: she practiced with the mop. The mop won."],
               [0.1, "Attempt two: Grandma's lawn chair. It folded. With Grandma in it. I'm fine. Get me out."],
               [0.1, "Attempt three: Walter offered. His back said no before he did."],
               [0.1, "Mom filmed all three. Family chat: forty-two laughs."],
               [0.1, "Then two texts. Same minute. Sienna: brunch tomorrow, eleven? I have tea."],
               [0.1, "Ryan: practice tomorrow, eleven? I have a mat."]],
        "sv": [[0.1, "Brunch with Sienna, or practice the lift with Ryan? What should Jess do?"],
               [0.1, "Because Chloe just changed one more thing."]]},
    "captions": {"scenes": ["s3"], "y": 1500, "keywords": ["mop", "won", "grandma", "chair", "folded", "walter", "back", "mom", "forty-two", "sienna", "brunch", "tea", "ryan", "practice", "mat", "eleven"]},
    "comments": [card("s1", 0, "lucyjtaylor73", "1", 0, 1450, hold=2.2), card("sv", 0, "lucyjtaylor73", "1", 0, 1650, hold=2.6, delay=0.3)],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "22", "y": 1400, "hold": 2.0},
        st("s1", 1, "120 GUESTS", DARK, 520, 90, fg=WHT, angle=-3, delay=0.1, hold=1.4),
        st("sc", 1, "HA #14", GREY, 1000, 100, fg=[20, 20, 20], angle=-4, hold=1.6, delay=0.2),
        st("s3", 0, "MOP 1, JESS 0", RED, 540, 84, angle=4, delay=1.2, hold=1.4),
        st("s3", 1, "-5,000 AURA", RED, 540, 90, angle=-4, delay=1.6, hold=1.4),
        st("s3", 2, "*CLICK*", YEL, 540, 100, fg=BLK, angle=3, delay=1.6, hold=1.3),
        st("s3", 4, "11 AM", PINK, 800, 90, angle=4, delay=1.6, hold=1.4),
        st("s3", 5, "ALSO 11 AM", BLUE, 800, 90, angle=-4, delay=1.2, hold=1.4),
        st("sv", 0, "BRUNCH LEADS 1-0", YEL, 580, 72, fg=BLK, angle=-3, delay=0.3, hold=2.2)],
    "cover_title": ["DAY 9.5", "THE MOP WON"],
    "chat": {"name": "Ryan", "sub": "the ex · best man", "msgs": [["them", "chloe says there's a lift"], ["them", "who lifts who"], ["them", "asking for my back"], ["me", "ha"]]},
    "open_vote": {"title": "HER MOVE?", "hint": "BRUNCH  or  PRACTICE W/ RYAN"},
    "beats": [{"scene": "sc", "line": 0, "image": "jess_b1130_ha.jpg"},
              {"scene": "s3", "line": 0, "image": "jess_b1130_mop.jpg"},
              {"scene": "s3", "line": 1, "image": "jess_b1130_chair.jpg"},
              {"scene": "s3", "line": 2, "image": "jess_b1130_walter.jpg"},
              {"scene": "s3", "line": 3, "image": "jess_b1130_mom.jpg"},
              {"scene": "s3", "line": 4, "image": "jess_b1130_two.jpg"},
              {"scene": "sv", "line": 0, "image": "jess_b1130_two.jpg"},
              {"scene": "sv", "line": 1, "image": "jess_b1130_hook.jpg"}],
    "cover_image": "jess_b1130_mop.jpg"})
save("jess_bonus_1130", c)

# ---------------- Theo: Mom padlocked the suit (code = his finals grade). Vote open: IntelliStudy vs tell Maya (tell Maya leads 1-0).
c = load("theo_bonus_1129")
c.update({
    "image": "theo_b1130_hook.jpg", "pill": "SEASON 1  •  MONDAY MORNING",
    "hook": ["Mom padlocked", "his suit.", "Code = his grade."], "hook_emoji": "🔒",
    "name_line": "Monday morning.", "sub_line": "Bonus  •  Day 14 drops tonight",
    "options": [["📚", "Study on IntelliStudy"], ["💬", "Tell Maya"]],
    "notif": {"from": "Mom", "msg": "finals FRIDAY. no B = no party", "emoji": "", "color": [52, 199, 89]}, "notif_line": 4, "notif_y": 380,
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "18", "color": YEL}, {"label": "GLOW-UP", "value": "82%", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "script": {
        "s1": [[0.1, "Theo's mom padlocked the suit for his ex's Christmas party. The code is his finals grade."],
               [0.1, "Finals are Friday."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Maya: my mom says your mom locked your suit?"],
               [0.1, "Theo: it's fine."]],
        "s3": [[0.1, "Code one: zero zero zero zero. Beep. No."],
               [0.1, "Code two: his birthday. Beep. No."],
               [0.1, "Code three: Maya's birthday. Beep. From the kitchen, Mom: I knew it."],
               [0.1, "Then a note under his door. Friday. B or no suit."],
               [0.1, "Codes tried: three. Suit: still locked. Mom: still right."]],
        "sv": [[0.1, "Study for finals on IntelliStudy, or tell Maya the suit is for her? What should Theo do?"]]},
    "captions": {"scenes": ["s3"], "y": 1180, "keywords": ["zero", "beep", "no", "birthday", "maya's", "knew", "friday", "suit", "three", "locked", "mom"]},
    "comments": [card("s1", 0, "ivannn_720", "Tell maya", 0, 1450, hold=2.2), card("sv", 0, "ivannn_720", "Tell maya", 0, 1650, hold=2.6, delay=0.3)],
    "stickers": [
        st("s1", 1, "FRIDAY", RED, 560, 110, angle=-5, delay=0.1, hold=1.4),
        st("sc", 1, "IT'S NOT FINE", GREY, 1000, 80, fg=[20, 20, 20], angle=4, delay=0.4, hold=1.3),
        st("s3", 0, "BEEP", RED, 560, 110, angle=4, delay=1.2, hold=1.2),
        st("s3", 1, "BEEP", RED, 560, 110, angle=-4, delay=1.2, hold=1.2),
        st("s3", 2, "-8,000 AURA", RED, 640, 90, angle=4, delay=2.6, hold=1.4),
        st("s3", 4, "CODES TRIED: 3", DARK, 800, 80, fg=YEL, angle=-3, delay=0.4, hold=1.4),
        st("sv", 0, "TELL MAYA LEADS 1-0", YEL, 585, 66, fg=BLK, angle=-3, delay=0.4, hold=2.0),
        st("sv", 0, "SEND TO THE FRIEND WHOSE PASSWORD IS THEIR EX'S BDAY", YEL, 1290, 34, fg=BLK, angle=-3, delay=2.4, hold=3.0)],
    "cover_title": ["BONUS", "THE CODE WAS MAYA"],
    "chat": {"name": "Maya", "sub": "", "msgs": [["them", "my mom says ur mom LOCKED ur suit"], ["them", "?? theo"], ["me", "it's fine"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "STUDY (INTELLISTUDY)  or  TELL MAYA"},
    "beats": [{"scene": "sc", "line": 0, "image": "theo_b1130_maya.jpg"},
              {"scene": "s3", "line": 0, "image": "theo_b1130_c1.jpg"},
              {"scene": "s3", "line": 1, "image": "theo_b1130_c2.jpg"},
              {"scene": "s3", "line": 2, "image": "theo_b1130_c3.jpg"},
              {"scene": "s3", "line": 3, "image": "theo_b1130_note.jpg"},
              {"scene": "s3", "line": 4, "image": "theo_b1130_hook.jpg"},
              {"scene": "sv", "line": 0, "image": "theo_b1130_hook.jpg"}],
    "cover_image": "theo_b1130_c3.jpg"})
save("theo_bonus_1130", c)

# ---------------- Danny: Tara booked a $90-a-plate steakhouse for Friday; he has $101. Vote open: dinner 1, truth 1.
c = load("danny_bonus_1129")
c.update({
    "image": "danny_b1130_hook.jpg", "pill": "DAY 9 / 30  •  BONUS",
    "hook": ["Tara picked", "a $90 steakhouse.", "He has $101."], "hook_emoji": "🥩",
    "name_line": "Monday morning.", "sub_line": "Bonus  •  Day 10 drops tonight",
    "options": [["💌", "Dinner with Tara"], ["🗣️", "Tell her the truth"]],
    "notif": {"from": "Bank", "msg": "Balance: $101.00", "emoji": "", "color": [52, 199, 89]}, "notif_line": 4, "notif_y": 380,
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "22", "color": YEL}, {"label": "MONEY", "value": "6/10", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "script": {
        "s1": [[0.1, "Tara picked the restaurant for Friday. Ninety dollars a plate. Danny has a hundred and one."],
               [0.1, "He owes her brother two thousand two hundred eighty."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Tara: booked it! The steakhouse on Fifth. CEOs love steak, right?"],
               [0.1, "Danny: love it."]],
        "s3": [[0.1, "Plan one: menu math. Steak for her. Tap water for him. Bread is free. Bread is nine dollars."],
               [0.1, "Plan two: twelve more cocoas. Plus twelve dollars."],
               [0.1, "Plan three: Mom. A loan? For the CEO? No."],
               [0.1, "Then Brock: booked the table next to yours. CEO pays, right?"],
               [0.1, "Bank: a hundred thirteen. Steak: ninety. Brock: watching."]],
        "sv": [[0.1, "Say yes to dinner with Tara, or tell her the CEO thing is a lie? What should Danny do?"]]},
    "captions": {"scenes": ["s3"], "y": 1200, "keywords": ["steak", "water", "bread", "nine", "twelve", "cocoas", "mom", "loan", "ceo", "brock", "table", "ninety", "watching"]},
    "comments": [card("s1", 1, "certified._hitman", "Definitely dinner", 0, 1450, hold=2.2, delay=0.2),
                 card("sv", 0, "certified._hitman", "Definitely dinner", 0, 1560, hold=2.6, delay=0.3),
                 card("sv", 0, "h.nguy3n07", "Always be honest", 0, 1720, hold=2.6, delay=0.6)],
    "stickers": [
        st("s1", 0, "$90 A PLATE", RED, 560, 90, angle=-4, delay=0.1, hold=1.4),
        st("sc", 1, "HE DOES NOT LOVE IT", GREY, 1000, 64, fg=[20, 20, 20], angle=4, delay=0.4, hold=1.3),
        st("s3", 0, "BREAD: $9", RED, 560, 90, angle=5, delay=2.6, hold=1.3),
        st("s3", 1, "+$12", GREEN, 560, 110, angle=-4, delay=0.8, hold=1.3),
        st("s3", 2, "-3,000 AURA", RED, 560, 90, angle=4, delay=1.2, hold=1.3),
        st("sv", 0, "DINNER 1  TRUTH 1", YEL, 585, 66, fg=BLK, angle=-3, delay=0.3, hold=2.0),
        st("sv", 0, "SEND TO YOUR FRIEND WHO \"JUST HAS WATER\"", YEL, 1290, 40, fg=BLK, angle=-3, delay=2.6, hold=3.0)],
    "cover_title": ["BONUS", "BREAD IS $9"],
    "chat": {"name": "Tara", "sub": "Brock's sister", "msgs": [["them", "booked it!! steakhouse on 5th"], ["them", "ceos love steak right?"], ["me", "love it"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "DINNER W/ TARA  or  TELL THE TRUTH"},
    "beats": [{"scene": "sc", "line": 0, "image": "danny_b1130_tara.jpg"},
              {"scene": "s3", "line": 0, "image": "danny_b1130_bread.jpg"},
              {"scene": "s3", "line": 1, "image": "danny_b1130_cocoa.jpg"},
              {"scene": "s3", "line": 2, "image": "danny_b1130_mom.jpg"},
              {"scene": "s3", "line": 3, "image": "danny_b1130_brock.jpg"},
              {"scene": "s3", "line": 4, "image": "danny_b1130_hook.jpg"},
              {"scene": "sv", "line": 0, "image": "danny_b1130_hook.jpg"}],
    "cover_image": "danny_b1130_bread.jpg"})
save("danny_bonus_1130", c)

# ---------------- Wes: the Wrapper Wraith (new boss) wore his vest. Vote open: truce with Cole vs night patrol with Brooke (0 votes, 0 hauls).
c = load("horde_story_bonus_1129")
c.update({
    "image": "wes_b1130_hook.jpg", "pill": "THE TRASH HORDE  •  BONUS",
    "hook": ["A wrapper ghost", "stole his vest.", "It wears it better."], "hook_emoji": "🍬",
    "name_line": "Monday, 6 AM.", "sub_line": "Bonus  •  Day 7 tonight",
    "options": [["🤝", "Truce with Cole"], ["🔦", "Patrol with Brooke"]],
    "notif": {"from": "Brooke", "msg": "is that a ghost in ur vest", "emoji": "", "color": [236, 110, 160]}, "notif_line": 3, "notif_y": 380,
    "script": {
        "s1": [[0.1, "The new boss showed up overnight. The Wrapper Wraith. A ghost made of candy wrappers."],
               [0.1, "It's wearing Wes's vest."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ranger Cole: Wes. Why is a wrapper wearing your vest."],
               [0.1, "And why is it doing it better."]],
        "s3": [[0.1, "Wes picked up one wrapper. Three blew back."],
               [0.1, "He chased the Wraith. Two laps of the pond. It stopped to pick up litter. He didn't."],
               [0.1, "Then Brooke: patrol tonight? I'll bring the flashlight. And your vest."],
               [0.1, "Then Cole: Wes. Truce talk. My office. Six P M. Same time."]],
        "sv": [[0.1, "Ask Cole for a truce, or night patrol with Brooke? What should Wes do?"],
               [0.1, "And the real Wraith only takes real hits. Pick up litter for sixty seconds, then comment your haul and city."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "24", "color": YEL}, {"label": "PARK CLEAN", "value": "12%", "color": [120, 225, 120]},
                      {"label": "HORDE HP", "value": "2,200", "color": RED}]},
    "captions": {"scenes": ["s3"], "y": 1200, "keywords": ["one", "three", "blew", "chased", "two", "laps", "brooke", "flashlight", "vest", "cole", "truce", "six"]},
    "comments": [],
    "stickers": [
        st("s1", 1, "NEW BOSS: 2,200 HP", RED, 560, 70, angle=-4, delay=0.1, hold=1.6),
        st("sc", 1, "ALL CAPS COLE", GREY, 1000, 80, fg=[20, 20, 20], angle=4, delay=0.6, hold=1.3),
        st("s3", 0, "#1 CLEANUP ITEM IN 2024: WRAPPERS", YEL, 560, 40, fg=BLK, angle=3, delay=0.4, hold=2.6),
        st("s3", 1, "-2,000 AURA", RED, 560, 90, angle=4, delay=2.2, hold=1.3),
        st("s3", 3, "6 PM vs 6 PM", DARK, 800, 80, fg=YEL, angle=-3, delay=1.4, hold=1.4),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, delay=0.3, hold=2.0),
        st("sv", 1, "60-SEC CHALLENGE: COMMENT HAUL + CITY", YEL, 1290, 36, fg=BLK, angle=-3, delay=0.3, hold=3.2)],
    "cover_title": ["BONUS", "GHOST TOOK MY VEST"],
    "chat": {"name": "Ranger Cole", "sub": "his boss (her bf)", "msgs": [["them", "WES."], ["them", "WHY IS A WRAPPER WEARING YOUR VEST."], ["them", "AND WHY IS IT DOING IT BETTER."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TRUCE  or  PATROL W/ BROOKE"},
    "beats": [{"scene": "sc", "line": 0, "image": "wes_b1130_cole.jpg"},
              {"scene": "s3", "line": 0, "image": "wes_b1130_one.jpg"},
              {"scene": "s3", "line": 1, "image": "wes_b1130_chase.jpg"},
              {"scene": "s3", "line": 2, "image": "wes_b1130_brooke.jpg"},
              {"scene": "s3", "line": 3, "image": "wes_b1130_truce.jpg"},
              {"scene": "sv", "line": 0, "image": "wes_b1130_hook.jpg"}],
    "cover_image": "wes_b1130_hook.jpg"})
save("horde_story_bonus_1130", c)
