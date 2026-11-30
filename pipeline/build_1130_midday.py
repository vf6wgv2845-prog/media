"""Builds the Nov 30 midday episode configs from the Nov 29 midday configs (same engine keys)."""
import json, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes")
def load(n): return json.load(open(os.path.join(E, n + ".json")))
def save(n, c): json.dump(c, open(os.path.join(E, n + ".json"), "w"), indent=1, ensure_ascii=False); print(n)
YEL, RED, BLUE, DARK, GREEN = [255, 214, 102], [235, 80, 95], [90, 150, 240], [40, 40, 48], [120, 225, 120]
BLK = [15, 15, 15]; WHT = [255, 255, 255]
def st(scene, line, text, bg, y, size, angle=-3, hold=1.6, delay=0.3, fg=None, **kw):
    d = {"scene": scene, "line": line, "text": text, "bg": bg, "y": y, "angle": angle, "size": size, "hold": hold, "delay": delay}
    if fg: d["fg"] = fg
    d.update(kw); return d

# ---------------- Malik: test day; the printer ate the chem test (moved to tomorrow); lunch: he tries 'both' (a real comment)
YC = {"user": "y0ungest1ncharg3", "text": "do chem while watching snippets of his film", "likes": 0}
c = load("malik_bonus_1129")
c.update({
    "image": "malik_b1130m_hook.jpg", "pill": "SEASON 1  •  BONUS",
    "hook": ["Chem test day.", "Printer ate it.", "32 copies."], "hook_emoji": "🖨️",
    "name_line": "Monday.", "sub_line": "Bonus  •  4 days to the tourney",
    "notif": {"from": "Dez", "msg": "film's still up. 6pm. scared?", "emoji": "", "color": [235, 80, 95]}, "notif_line": 3, "notif_y": 380,
    "script": {
        "s1": [[0.1, "Chem test day. He was ready. The printer ate all thirty-two copies."],
               [0.1, "Test moved to tomorrow."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Tyler texted. Test moved? Cram at mine tonight. I have four snacks."]],
        "s3": [[0.1, "One of you said: do both. So at lunch he tried. Film and flashcards."],
               [0.1, "Dez crossed a guy up. Malik's notes: crossover equals one mole."],
               [0.1, "Coach Reyes walked by. That's one. That's two. Two notes on Dez, zero on chem."],
               [0.1, "Then Jada: ace it tomorrow. Dez: film's still up. Scared?"]],
        "sv": [[0.1, "Cram with Tyler tonight, or watch Dez's film? What should Malik do?"]]},
    "hud": {"tiles": [{"label": "DAY", "value": "13/30", "color": YEL}, {"label": "OVR", "value": "78", "color": [255, 150, 60]},
                      {"label": "HYPE", "value": "85/100", "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["chem", "test", "printer", "thirty-two", "tomorrow", "both", "lunch", "dez", "film", "flashcards", "crossover", "reyes", "one", "two", "zero", "jada"]},
    "comments": [dict(YC, scene="s1", line=0, delay=0.15, y=1450, hold=2.2),
                 dict(YC, scene="s3", line=0, delay=0.1, y=560, hold=2.2)],
    "stickers": [
        {"scene": "s1", "line": 1, "delay": 0.3, "kind": "calendar", "text": "4", "label": "TOURNEY IN", "x": 230, "y": 1480, "hold": 1.8},
        st("s1", 1, "TEST: TOMORROW", BLUE, 600, 80, angle=4, delay=0.2),
        st("sc", 0, "4 SNACKS (SERIOUS)", YEL, 640, 60, fg=BLK, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "TRYING BOTH", DARK, 580, 72, fg=WHT, angle=-3, delay=2.5),
        st("s3", 1, "THAT'S NOT A UNIT", RED, 580, 70, angle=4, delay=2.4),
        st("s3", 2, "-1,200 AURA", RED, 580, 90, angle=-5, delay=0.6),
        st("s3", 2, "THAT'S TWO...", DARK, 760, 66, fg=WHT, angle=3, delay=2.0),
        st("sv", 0, "1 OF YOU SAID: BOTH", DARK, 1170, 54, fg=WHT, angle=-2, hold=3.0, delay=0.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO STUDIES WITH YOUTUBE ON", YEL, 1340, 34, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["BONUS", "THE PRINTER ATE IT"],
    "chat": {"name": "Tyler", "sub": "best friend", "msgs": [["them", "TEST MOVED??"], ["them", "cram at mine tonight?"], ["them", "i have 4 snacks"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "CRAM W/ TYLER  or  DEZ'S FILM"},
    "beats": [{"scene": "sc", "line": 0, "image": "malik_b1130m_phone.jpg"}, {"scene": "s3", "line": 0, "image": "malik_b1130m_both.jpg"},
              {"scene": "s3", "line": 1, "image": "malik_b1130m_notes.jpg"}, {"scene": "s3", "line": 3, "image": "malik_b1130m_jada.jpg"},
              {"scene": "sv", "line": 0, "image": "malik_b1130m_hook.jpg"}],
    "cover_image": "malik_b1130m_hook.jpg", "motion": True})
save("malik_bonus_1130", c)

# ---------------- Rosie: Milo is grounded, came to his dish shift anyway in a nori mustache (vote stays open)
c = load("rosie_bonus_1129")
c.update({
    "image": "rosie_b1130m_hook.jpg", "pill": "SEASON 1  •  BONUS",
    "hook": ["Milo's grounded.", "He came anyway.", "Nori mustache."], "hook_emoji": "🥸",
    "name_line": "Monday.", "sub_line": "Bonus  •  19 days to the cook-off",
    "notif": {"from": "Dee", "msg": "heard u made ramen. who's tasting it?", "emoji": "", "color": [108, 61, 145]}, "notif_line": 3, "notif_y": 380,
    "script": {
        "s1": [[0.1, "Julian grounded Milo. Milo came to his dish shift anyway. In disguise."],
               [0.1, "A mustache. Made of seaweed."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Julian: is Milo there? He said he's at the library. Milo doesn't go to the library."]],
        "s3": [[0.1, "Marco: why does the dishwasher have a mustache."],
               [0.1, "Disguise two: Marco's hat. Covered his whole face. He washed one board. Twice."],
               [0.1, "Rosie gave him a ramen egg. Soy and mirin, overnight. He cried. Always."],
               [0.1, "Milo whispered: I can still spy. Then Dee: heard you made ramen. Who's tasting it?"]],
        "sv": [[0.1, "Invite judge Dee to taste it, or send Milo to spy on Julian? What should Rosie do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "19", "color": YEL}, {"label": "SKILL", "value": "82%", "color": GREEN},
                      {"label": "BUZZ", "value": "95/100", "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["julian", "grounded", "milo", "disguise", "mustache", "seaweed", "marco", "hat", "twice", "egg", "soy", "mirin", "overnight", "cried", "spy", "dee", "ramen"]},
    "comments": [],
    "stickers": [
        {"scene": "s1", "line": 1, "delay": 0.5, "kind": "calendar", "text": "19", "label": "COOK-OFF IN", "x": 230, "y": 1480, "hold": 1.8},
        st("s1", 1, "VERY CONVINCING", GREEN, 600, 80, angle=-5, delay=0.4, fg=BLK),
        st("sc", 0, "HE HAS NEVER BEEN", YEL, 640, 60, fg=BLK, angle=-4, hold=1.8, delay=3.0),
        st("s3", 0, "-800 AURA", RED, 580, 90, angle=4, delay=0.3),
        st("s3", 1, "DISGUISE #2", BLUE, 580, 76, angle=-4, delay=0.4),
        st("s3", 2, "THE TRICK: SOAK JAMMY EGGS IN SOY + MIRIN OVERNIGHT", YEL, 560, 32, fg=BLK, angle=-3, hold=2.4, delay=0.6),
        st("s3", 2, "HE CRIED", BLUE, 700, 84, angle=4, delay=3.1),
        st("sv", 0, "VOTES SO FAR: 0", DARK, 1170, 56, fg=WHT, angle=-2, hold=3.0, delay=0.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO'S \"AT THE LIBRARY\"", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["BONUS", "THE NORI MUSTACHE"],
    "chat": {"name": "Julian", "sub": "the ex · the favorite", "msgs": [["them", "is milo there"], ["them", "he said he's at the library"], ["them", "milo doesn't go to the library"]]},
    "open_vote": {"title": "HER MOVE?", "hint": "DEE TASTES IT  or  MILO SPIES"},
    "beats": [{"scene": "sc", "line": 0, "image": "rosie_b1130m_phone.jpg"}, {"scene": "s3", "line": 0, "image": "rosie_b1130m_hook.jpg"}, {"scene": "s3", "line": 1, "image": "rosie_b1130m_hat.jpg"},
              {"scene": "s3", "line": 2, "image": "rosie_b1130m_egg.jpg"}, {"scene": "s3", "line": 3, "image": "rosie_b1130m_dee.jpg"},
              {"scene": "sv", "line": 0, "image": "rosie_b1130m_hook.jpg"}],
    "cover_image": "rosie_b1130m_hook.jpg", "motion": True})
save("rosie_bonus_1130", c)

# ---------------- Wes midday short beat (<= 20 s): 6 PM double-booked -> a trash-bag decoy (vote stays open)
c = load("horde_story_midday_1129")
c.update({
    "image": "wes_b1130m_hook.jpg", "pill": "THE TRASH HORDE  •  BONUS",
    "hook": ["Booked twice.", "So: a decoy.", "Made of trash bags."], "hook_emoji": "🗑️",
    "script": {
        "s1": [[0.1, "Six P M: Cole's office and Brooke's patrol. Same time. So Wes built a decoy. Out of trash bags."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ranger Cole: Why is a trash bag in my chair. It has better posture than you."]],
        "s3": [[0.1, "Then the Wrapper Wraith stole the decoy's vest. Now it has two."]],
        "sv": [[0.1, "Truce with Cole, or patrol with Brooke? What should Wes do? Real litter you pick up hits the Wraith."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "24", "color": YEL}, {"label": "PARK CLEAN", "value": "12%", "color": GREEN},
                      {"label": "HORDE HP", "value": "2,200", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["six", "cole", "brooke", "decoy", "trash", "bags", "wraith", "vest", "two"]},
    "chat": {"name": "Ranger Cole", "sub": "his boss (her bf)", "msgs": [["them", "WES."], ["them", "WHY IS A TRASH BAG IN MY CHAIR."], ["them", "IT HAS BETTER POSTURE THAN YOU."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TRUCE  or  PATROL W/ BROOKE"},
    "stickers": [
        st("s1", 0, "DECOY WES (BETTER)", DARK, 600, 70, fg=WHT, angle=4, delay=3.4),
        st("sc", 0, "ALL CAPS AGAIN", YEL, 640, 64, fg=BLK, angle=-4, hold=1.6, delay=1.4),
        st("s3", 0, "VESTS STOLEN: 2", RED, 1420, 70, angle=-4, delay=2.3),
        st("s3", 0, "WRAPPER WRAITH: 2,200 HP. REAL HITS: 0", YEL, 1420, 34, fg=BLK, angle=3, hold=1.9, delay=0.3),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, hold=2.0),
        st("sv", 0, "SEND TO THE FRIEND WHO DOUBLE-BOOKS EVERYTHING", YEL, 1250, 34, fg=BLK, angle=-3, hold=2.6, delay=0.6)],
    "cover_title": ["BONUS", "DECOY WES"],
    "beats": [{"scene": "sc", "line": 0, "image": "wes_b1130m_cole.jpg"}, {"scene": "s3", "line": 0, "image": "wes_b1130m_wraith.jpg"},
              {"scene": "sv", "line": 0, "image": "wes_b1130m_hook.jpg"}],
    "cover_image": "wes_b1130m_hook.jpg", "comments": [],
    "notif": {"from": "Brooke", "msg": "6pm patrol. don't be late", "emoji": "", "color": [236, 110, 160]}, "notif_line": 0, "notif_y": 380})
save("horde_story_midday_1130", c)

# ---------------- History #10 (Gus): the Great Moon Hoax, 1835
c = load("history_e09")
c.update({
    "image": "gus_e10_point_news.jpg", "pill": "THAT REALLY HAPPENED  •  STORY #10",
    "hook": ["1835: a newspaper", "found bat-people", "on the moon."], "hook_emoji": "🌕",
    "script": {
        "s1": [[0.1, "1835. A New York newspaper reported bat-people on the moon."],
               [0.1, "Seen through a giant telescope, it said."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "The director texted. Gus. Stop talking to the exhibits."]],
        "s3": [[0.1, "Tiny bison. Beavers on two legs. Then winged people. Half bat."],
               [0.1, "Edgar Allan Poe: not one person in ten discredited it."],
               [0.1, "Yale scientists came for the source journal. It had stopped printing years before."],
               [0.1, "September sixteenth: The Sun admitted the hoax. Sales didn't suffer."]],
        "sv": [[0.1, "That really happened. Which true story tomorrow night?"]]},
    "hud": {"tiles": [{"label": "YEAR", "value": "1835", "color": YEL}, {"label": "ARTICLES", "value": "6", "color": GREEN}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["1835", "newspaper", "bat-people", "moon", "sun", "telescope", "six", "bison", "beavers", "two", "legs", "bat", "poe", "ten", "yale", "journal", "hoax", "sales"]},
    "comments": [],
    "stickers": [
        st("s1", 1, "THE GREAT MOON HOAX, AUG 1835", DARK, 560, 54, fg=WHT, angle=-3, delay=0.4),
        st("s3", 0, "BEAVERS: UPRIGHT", BLUE, 800, 70, angle=4, delay=1.2, hold=1.5),
        st("s3", 0, "+10,000 AURA (THE BATS)", GREEN, 800, 60, fg=BLK, angle=-4, delay=3.1, hold=1.0),
        st("s3", 2, "-5,000 AURA (YALE)", RED, 980, 60, angle=3, delay=2.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO BELIEVES EVERY HEADLINE", YEL, 1250, 36, fg=BLK, angle=-3, hold=3.0, delay=1.0)],
    "cover_title": ["1835", "MOON BAT-PEOPLE"],
    "chat": {"name": "Museum Director", "sub": "boss", "msgs": [["them", "GUS."], ["them", "STOP TALKING TO THE EXHIBITS."], ["me", "this one has moon beavers"], ["them", "...go on."]]},
    "open_vote": {"title": "NEXT TRUE STORY?", "hint": "NAME A STORY YOU WANT"},
    "beats": [{"scene": "s1", "line": 1, "image": "gus_e10_ex_news.jpg"}, {"scene": "sc", "line": 0, "image": "gus_e10_phone.jpg"},
              {"scene": "s3", "line": 0, "image": "gus_e10_ex_moon.jpg"}, {"scene": "s3", "line": 0, "image": "gus_e10_ex_beavers.jpg", "delay": 1.0},
              {"scene": "s3", "line": 0, "image": "gus_e10_ex_bat.jpg", "delay": 2.9}, {"scene": "s3", "line": 1, "image": "gus_e10_poe.jpg"},
              {"scene": "s3", "line": 2, "image": "gus_e10_yale.jpg"}, {"scene": "s3", "line": 3, "image": "gus_e10_admit.jpg"},
              {"scene": "sv", "line": 0, "image": "gus_e10_point_news.jpg"}],
    "cover_image": "gus_e10_point_news.jpg", "motion": True,
    "notif": {"from": "Museum Director", "msg": "GUS. ARE U WHISPERING?", "emoji": "", "color": [236, 110, 180]}, "notif_line": 3, "notif_y": 380})
save("history_e10", c)
