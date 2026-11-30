"""Nov 30 evening main run: Day episode configs (Jess D10-11, Theo D14, Danny D10, Malik D14, Rosie D13, Wes D7-8).
Votes: Jess brunch with Sienna 1-0 (lucyjtaylor73 '1'); Theo tell Maya 1-1 vs IntelliStudy (ivannn_720 02:02 UTC vs 5sta.r.angel
19:03 UTC; tie -> earliest comment = tell Maya; IntelliStudy lost); Danny dinner 1-1 vs truth (certified._hitman 23:52 UTC Nov 29 vs
h.nguy3n07 00:35 UTC; tie -> earliest = dinner; the truth comes out anyway because Tara already knew); Malik 0 clean votes ->
crowd's choice cram with Tyler, with y0ungest1ncharg3's 'both' idea as the rule (right answers earn film); Rosie 0-0 -> crowd's
choice Dee tastes it; Wes 0-0 -> crowd's choice night patrol with Brooke. Time jumps: Jess (Days 10-11), Wes (Days 7-8).
IntelliStudy option today: Malik only (Day 15 vote, chem test Tuesday)."""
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

# ---------------- JESS Days 10-11 (major twist; 35-40 s baseline: af_bella 1.18, no motion, captions s3 y1500; T5 natural question adopted)
c = load("jess_d09")
c.update({
    "image": "jess_d10_hook.jpg", "pill": "DAYS 10-11 / 30",
    "hook": ["Brunch for the tea.", "Sienna spilled it.", "On Jess. Literally."], "hook_emoji": "",
    "name_line": "Days 10-11: The tea.", "sub_line": "You voted  •  brunch with Sienna",
    "stats": [["Hair", 6], ["Skin", 8], ["Style", 7], ["Fitness", 6], ["Confidence", 10]],
    "notif": {"from": "Chloe", "msg": "ryan's practicing his speech tonight. at OUR house", "emoji": "", "color": [224, 90, 140]}, "notif_line": 4, "notif_y": -600,
    "options": [["📝", "Sneak a look at Ryan's speech"], ["🗣️", "Ask Ryan who it's about"]],
    "script": {
        "s1": [[0.1, "You voted: brunch with Sienna. She promised tea. She spilled it. On Jess. Actual tea."],
               [0.1, "Then the real tea."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "First, Ryan texted. Missed you at practice. The mat was lonely."],
               [0.1, "She sent: ha. Fifteenth time."]],
        "s3": [[0.1, "Attempt one: Sienna started. The waiter came. Forty minutes of menu."],
               [0.1, "Attempt two: Grandma called. On speaker. Is she there? Is she pretty?"],
               [0.1, "Attempt three: Jess put both phones in the bread basket."],
               [0.1, "Sienna: Ryan's best man speech. Draft four. It's about the one that got away."],
               [0.1, "Day eleven. Chloe texted. Ryan's practicing his speech tonight. At our house."],
               [0.1, "Sienna's rule: chin up. Hoodie off."]],
        "sv": [[0.1, "Sneak a look at his speech, or ask Ryan who it's about? What should Jess do?"],
               [0.1, "Because he just rang the doorbell."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "20", "from": "22", "at": ["s3", 4], "color": YEL},
                      {"label": "GLOW-UP", "value": "74%", "from": "70%", "at": ["s3", 5], "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "captions": {"scenes": ["s3"], "y": 1500, "keywords": ["sienna", "waiter", "forty", "menu", "grandma", "speaker", "pretty", "phones", "bread", "basket", "ryan's", "best", "man", "speech", "draft", "four", "got", "away", "chloe", "tonight", "house", "chin", "hoodie"]},
    "comments": [card("s1", 0, "lucyjtaylor73", "1", 0, 1450, hold=2.2),
                 card("s3", 3, "lucyjtaylor73", "1", 0, 1650, hold=2.0, delay=0.3)],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "22", "y": 1400, "hold": 2.0},
        st("s1", 1, "SPLASH", RED, 520, 100, angle=-5, delay=0.2, hold=1.4),
        st("sc", 1, "HA #15", GREY, 1000, 100, fg=[20, 20, 20], angle=-4, hold=1.6, delay=0.2),
        st("s3", 0, "40 MIN OF MENU", RED, 540, 76, angle=4, delay=1.6, hold=1.4),
        st("s3", 1, "-5,000 AURA", RED, 540, 84, angle=-4, delay=2.0, hold=1.4),
        st("s3", 2, "PHONES: BREADED", YEL, 540, 76, fg=BLK, angle=3, delay=1.2, hold=1.4),
        st("s3", 3, "THE ONE THAT GOT AWAY", PINK, 540, 64, angle=-3, delay=2.6, hold=1.8),
        st("s3", 5, "GLOW-UP +4%", GREEN, 540, 84, angle=3, delay=0.8, hold=1.4),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO ALWAYS HAS TEA", YEL, 580, 42, fg=BLK, angle=-3, delay=0.3, hold=2.6)],
    "cover_title": ["DAY 11", "THE TEA"],
    "chat": {"name": "Ryan", "sub": "the ex · best man", "msgs": [["them", "missed u at practice"], ["them", "the mat was lonely"], ["me", "ha"]]},
    "open_vote": {"title": "HER MOVE?", "hint": "READ HIS SPEECH  or  ASK RYAN"},
    "beats": [{"scene": "sc", "line": 0, "image": "jess_d10_chat.jpg"},
              {"scene": "s3", "line": 0, "image": "jess_d10_menu.jpg"},
              {"scene": "s3", "line": 1, "image": "jess_d10_grandma.jpg"},
              {"scene": "s3", "line": 2, "image": "jess_d10_basket.jpg"},
              {"scene": "s3", "line": 3, "image": "jess_d10_tea.jpg"},
              {"scene": "s3", "line": 4, "image": "jess_d10_chloe.jpg"},
              {"scene": "s3", "line": 5, "image": "jess_d10_mirror.jpg"},
              {"scene": "sv", "line": 0, "image": "jess_d10_hook.jpg"}],
    "cover_image": "jess_d10_hook.jpg"})
save("jess_d10", c)

# ---------------- THEO Day 14: tell Maya (ivannn_720; won the 1-1 tie vs IntelliStudy on the earlier comment)
c = load("theo_d13")
c.update({
    "image": "theo_d14_hook.jpg", "pill": "SEASON 1  •  DAY 14 / 30",
    "hook": ["He told Maya.", "Autocorrect:", "\"for Uncle.\""],
    "name_line": "Day 14: Tell Maya.", "sub_line": "You voted  •  tell Maya",
    "stats": [["Hair", 9], ["Skin", 7], ["Style", 8], ["Fitness", 8], ["Confidence", 10]],
    "notif": {"from": "Jake", "msg": "heard u asked maya. cute. i'm asking her friday", "emoji": "", "color": [235, 80, 95]}, "notif_line": 5,
    "options": [["📚", "Study with Maya for finals"], ["🧵", "Get the suit tailored before Friday"]],
    "script": {
        "s1": [[0.1, "You voted: tell Maya the suit is for her. He typed it. Autocorrect sent: the suit is for Uncle."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Maya texted. Uncle who? Your uncle is in Florida."]],
        "s3": [[0.1, "Plan two: tell her at her locker. Jake's locker is next to hers."],
               [0.1, "Plan three: a note in her backpack. It was Jake's backpack."],
               [0.1, "Plan four: the bus stop. Out loud. The suit's for you."],
               [0.1, "Maya: I know. Your mom told my mom. Pass finals. Then ask me properly."],
               [0.1, "Glow-up plus two. Then Jake: heard you asked Maya. Cute."],
               [0.1, "I'm asking her Friday."]],
        "sv": [[0.1, "Study with Maya for finals, or get the suit tailored before Friday? What should Theo do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "17", "color": YEL},
                      {"label": "GLOW-UP", "value": "84%", "from": "82%", "at": ["s3", 4], "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1180, "keywords": ["maya", "autocorrect", "uncle", "locker", "jake's", "note", "backpack", "bus", "stop", "suit's", "you", "mom", "finals", "properly", "plus", "two", "cute", "friday"]},
    "comments": [card("s1", 0, "ivannn_720", "Tell maya", 0, 470, hold=2.2),
                 card("s3", 3, "ivannn_720", "Tell maya", 0, 470, hold=2.0, delay=0.3)],
    "stickers": [
        cal("17", "PARTY IN"),
        st("sc", 0, "-7,000 AURA", RED, 640, 90, angle=4, delay=1.6),
        st("s3", 0, "JAKE. AGAIN.", RED, 580, 90, angle=-5, delay=1.2),
        st("s3", 1, "WRONG BACKPACK", YEL, 580, 76, fg=BLK, angle=4, delay=1.4),
        st("s3", 2, "+3,000 AURA", GREEN, 580, 86, delay=1.6),
        st("s3", 3, "PROPERLY??", PINK, 580, 96, angle=-4, delay=2.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO GOT AUTOCORRECTED", YEL, 1340, 36, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 14", "FOR UNCLE"],
    "chat": {"name": "Maya", "sub": "the ex", "msgs": [["me", "the suit is for Uncle"], ["them", "uncle who??"], ["them", "ur uncle is in florida"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "STUDY W/ MAYA  or  TAILOR THE SUIT"},
    "beats": [{"scene": "sc", "line": 0, "image": "theo_d14_chat.jpg"}, {"scene": "s3", "line": 0, "image": "theo_d14_locker.jpg"},
              {"scene": "s3", "line": 1, "image": "theo_d14_note.jpg"}, {"scene": "s3", "line": 2, "image": "theo_d14_said.jpg"},
              {"scene": "s3", "line": 3, "image": "theo_d14_maya.jpg"}, {"scene": "s3", "line": 4, "image": "theo_d14_jake.jpg"},
              {"scene": "sv", "line": 0, "image": "theo_d14_hook.jpg"}],
    "cover_image": "theo_d14_hook.jpg"})
save("theo_d14", c)

# ---------------- DANNY Day 10 (major twist): dinner with Tara (1-1 tie, earliest comment = dinner); Tara already knew
c = load("danny_d08")
c.update({
    "image": "danny_d10_hook.jpg", "pill": "DAY 10 / 30",
    "hook": ["$90 steakhouse.", "He has $113.", "Brock sat behind him."],
    "name_line": "Day 10: Dinner with Tara.", "sub_line": "You voted  •  dinner with Tara",
    "stats": [["Body", 6], ["Money", 6], ["Style", 4], ["Lies", 8], ["Confidence", 9]],
    "notif": {"from": "Brock", "msg": "why is she smiling. what did u do", "emoji": "", "color": [235, 80, 95]}, "notif_line": 5,
    "options": [["📣", "Tell the reunion group chat the truth"], ["🤫", "Keep the secret and make the lies real with Tara"]],
    "script": {
        "s1": [[0.1, "You voted: dinner with Tara. Ninety dollar steakhouse. He has a hundred thirteen. Sparkling water: eight."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Brock texted. Table six. Right behind you. Ordered the lobster. Your tab, CEO?"]],
        "s3": [[0.1, "Brock sent the lobster back. Twice."],
               [0.1, "Tara ordered for both. One steak. Two forks."],
               [0.1, "The check came. Danny reached. Tara was faster."],
               [0.1, "Then she said it. I googled you on day one. Phone kiosk. Fifth Street."],
               [0.1, "You made a hundred and one dollars in cocoa to spite my brother? That's a CEO."],
               [0.1, "Then Brock. Why is she smiling. What did you do."]],
        "sv": [[0.1, "Tell the reunion chat the truth, or keep the secret and make the lies real with Tara? What should Danny do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "21", "color": YEL},
                      {"label": "MONEY", "value": "6/10", "color": [120, 225, 120]},
                      {"label": "AURA", "value": "100/100", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["lobster", "twice", "tara", "steak", "forks", "check", "faster", "googled", "day", "one", "kiosk", "fifth", "cocoa", "spite", "ceo", "brock", "smiling"]},
    "comments": [card("s1", 0, "certified._hitman", "Definitely dinner", 0, 470, hold=2.2),
                 card("s3", 3, "h.nguy3n07", "Always be honest", 0, 470, hold=2.2, delay=0.3)],
    "stickers": [
        cal("21", "REUNION IN"),
        st("sc", 0, "LOBSTER: $64", RED, 640, 90, angle=-4, hold=1.8, delay=1.8),
        st("s3", 0, "-8,000 AURA", RED, 580, 90, angle=5, delay=0.6),
        st("s3", 1, "TWO FORKS", PINK, 580, 96, angle=-4, delay=1.0),
        st("s3", 2, "TOO SLOW", DARK, 580, 96, fg=WHT, angle=4, delay=1.0),
        st("s3", 3, "SHE KNEW", RED, 580, 100, angle=-3, delay=2.2),
        st("s3", 4, "+10,000 AURA", GREEN, 580, 84, angle=4, delay=2.4),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO SPLITS ONE STEAK", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 10", "SHE KNEW"],
    "chat": {"name": "Brock", "sub": "the bully", "msgs": [["them", "table 6. right behind u"], ["them", "ordered the lobster"], ["them", "ur tab ceo?"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TELL THE CHAT  or  KEEP THE SECRET"},
    "beats": [{"scene": "sc", "line": 0, "image": "danny_d10_brock.jpg"}, {"scene": "s3", "line": 0, "image": "danny_d10_lobster.jpg"},
              {"scene": "s3", "line": 1, "image": "danny_d10_forks.jpg"}, {"scene": "s3", "line": 2, "image": "danny_d10_check.jpg"},
              {"scene": "s3", "line": 3, "image": "danny_d10_knew.jpg"}, {"scene": "s3", "line": 4, "image": "danny_d10_ceo.jpg"},
              {"scene": "s3", "line": 5, "image": "danny_d10_smiling.jpg"}, {"scene": "sv", "line": 0, "image": "danny_d10_ceo.jpg"}],
    "cover_image": "danny_d10_knew.jpg"})
save("danny_d10", c)

# ---------------- MALIK Day 14: crowd's choice cram with Tyler + y0ungest1ncharg3's 'both' idea as the rule. IntelliStudy in the Day 15 vote.
c = load("malik_d13")
c.update({
    "image": "malik_d14_hook.jpg", "pill": "SEASON 1  •  DAY 14 / 30",
    "hook": ["Chem test tomorrow.", "Tyler's sister is 9.", "She knows more."],
    "name_line": "Day 14: Cram with Tyler.", "sub_line": "Crowd's choice  •  cram, film = reward",
    "notif": {"from": "Dez", "msg": "nice notes. who told u i go left", "emoji": "", "color": [235, 80, 95]}, "notif_line": 3,
    "options": [["📱", "Last-minute chem review on IntelliStudy"], ["🚌", "Ask Jada to quiz him at the bus stop"]],
    "script": {
        "s1": [[0.1, "No clean votes, so the crowd's choice: cram chem at Tyler's. Chem test is tomorrow. Tyler's sister is nine. She knows more."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Tyler's rule, from one of you: one right answer, ten seconds of Dez's film."]],
        "s3": [[0.1, "Hour one. Four snacks. Zero snacks left. Zero right answers."],
               [0.1, "Tyler's mom took over. Loudly. One mole? Six point oh two times ten to the twenty-third."],
               [0.1, "Twelve right. Two minutes of film. Dez always goes left. Coach Reyes: that's one."],
               [0.1, "Then Dez texted. Nice notes. Who told you I go left?"]],
        "sv": [[0.1, "A last-minute chem review on IntelliStudy, or Jada quizzes him at the bus stop? What should Malik do?"]]},
    "hud": {"tiles": [{"label": "DAY", "value": "14/30", "color": YEL},
                      {"label": "OVR", "value": "79", "from": "78", "at": ["s3", 2], "color": [255, 150, 60]},
                      {"label": "HYPE", "value": "100/100", "from": "85/100", "at": ["s1", 0], "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["chem", "tomorrow", "tyler's", "nine", "snacks", "zero", "mom", "mole", "six", "point", "twelve", "film", "dez", "left", "one"]},
    "comments": [card("sc", 0, "y0ungest1ncharg3", "do chem while watching snippets of his film", 0, 470, hold=2.6, delay=0.2)],
    "stickers": [
        cal("4", "TOURNEY IN"),
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("s3", 0, "SNACKS: 0", RED, 580, 90, angle=5, delay=1.4),
        st("s3", 1, "6.02 x 10^23", YEL, 580, 84, fg=BLK, angle=-4, delay=2.6),
        st("s3", 2, "THAT'S ONE.", GREEN, 580, 90, angle=-3, delay=2.6),
        st("s3", 3, "HOW??", RED, 580, 100, angle=4, delay=1.6),
        st("sv", 0, "SEND THIS TO THE FRIEND CRAMMING TONIGHT", YEL, 1340, 40, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 14", "SHE'S NINE"],
    "chat": {"name": "Tyler", "sub": "teammate", "msgs": [["them", "the rule:"], ["them", "1 right answer = 10 sec of dez's film"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "INTELLISTUDY  or  JADA QUIZZES HIM"},
    "beats": [{"scene": "sc", "line": 0, "image": "malik_d14_tyler.jpg"}, {"scene": "s3", "line": 0, "image": "malik_d14_snacks.jpg"},
              {"scene": "s3", "line": 1, "image": "malik_d14_mom.jpg"}, {"scene": "s3", "line": 2, "image": "malik_d14_film.jpg"},
              {"scene": "s3", "line": 3, "image": "malik_d14_dez.jpg"}, {"scene": "sv", "line": 0, "image": "malik_d14_hook.jpg"}],
    "cover_image": "malik_d14_hook.jpg"})
save("malik_d14", c)

# ---------------- ROSIE Day 13: crowd's choice judge Dee tastes it (0-0). Recipe: ajitama (soy-marinated ramen eggs) in caption.
c = load("rosie_d12")
c.update({
    "image": "rosie_d13_hook.jpg", "pill": "DAY 13 / 30",
    "hook": ["Judge Dee tasted it.", "Then: \"Julian made", "me the SAME egg.\""],
    "name_line": "Day 13: Dee tastes it.", "sub_line": "Crowd's choice  •  Dee tastes it",
    "stats": [["Knife skills", 6], ["Flavor", 10], ["Plating", 9], ["Speed", 8], ["Confidence", 9]],
    "notif": {"from": "Julian", "msg": "good work, agent", "emoji": "", "color": [74, 108, 247]}, "notif_line": 5,
    "options": [["🕵️", "Confront Milo about the texts"], ["🔁", "Change her cook-off dish"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: judge Dee tastes the ramen. Her first words: Julian made me the same egg."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "An hour before, Julian texted. Heard Dee's coming over. Tell her I said hi."]],
        "s3": [[0.1, "Dee came forty minutes early. The broth was forty minutes late."],
               [0.1, "Bowl one: Milo seasoned it. With half the soy sauce."],
               [0.1, "Bowl two: the egg. Soy and mirin, eight hours. Jammy."],
               [0.1, "Dee: the egg? Ten out of ten. The broth? Give it a week."],
               [0.1, "How does Julian know? Then Milo's phone lit up."],
               [0.1, "Julian: good work, agent."]],
        "sv": [[0.1, "Confront Milo, or change her cook-off dish? What should Rosie do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "18", "color": YEL},
                      {"label": "SKILL", "value": "84%", "from": "82%", "at": ["s3", 3], "color": [120, 225, 120]},
                      {"label": "BUZZ", "value": "100/100", "from": "95/100", "at": ["s1", 0], "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["dee", "forty", "early", "late", "milo", "soy", "mirin", "eight", "jammy", "ten", "week", "julian", "agent"]},
    "comments": [],
    "stickers": [
        cal("18", "COOK-OFF IN"),
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "HOW DOES HE KNOW", RED, 640, 70, angle=-4, hold=1.8, delay=2.0),
        st("s3", 1, "-6,000 AURA", RED, 580, 90, angle=5, delay=1.2),
        st("s3", 2, "THE TRICK: SOY + MIRIN, 8 HRS", YEL, 580, 46, fg=BLK, angle=-3, hold=2.2, delay=0.6),
        st("s3", 3, "EGG: 10/10", GREEN, 580, 90, angle=4, delay=1.4),
        st("s3", 5, "AGENT??", [74, 108, 247], 580, 100, angle=-3, delay=0.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO SPILLS EVERYTHING", YEL, 1340, 36, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 13", "THE SAME EGG"],
    "chat": {"name": "Julian", "sub": "the ex · the favorite", "msgs": [["them", "heard dee's coming over"], ["them", "tell her i said hi ;)"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "CONFRONT MILO  or  CHANGE THE DISH"},
    "beats": [{"scene": "sc", "line": 0, "image": "rosie_d13_julian.jpg"}, {"scene": "s3", "line": 0, "image": "rosie_d13_early.jpg"},
              {"scene": "s3", "line": 1, "image": "rosie_d13_salty.jpg"}, {"scene": "s3", "line": 2, "image": "rosie_d13_egg.jpg"},
              {"scene": "s3", "line": 3, "image": "rosie_d13_dee.jpg"}, {"scene": "s3", "line": 4, "image": "rosie_d13_milo.jpg"},
              {"scene": "sv", "line": 0, "image": "rosie_d13_hook.jpg"}],
    "cover_image": "rosie_d13_hook.jpg"})
save("rosie_d13", c)

# ---------------- WES Days 7-8 (time jump): crowd's choice night patrol with Brooke (0-0). 0 real hauls -> HORDE HP stays 2,200.
c = load("horde_story_d06")
c.update({
    "image": "wes_d07_hook.jpg", "pill": "SEASON 1  •  DAYS 7-8 / 30",
    "hook": ["Candy bar trap.", "The Wraith ate it.", "Left the wrapper."],
    "name_line": "Days 7-8: Night patrol.", "sub_line": "Crowd's choice  •  patrol with Brooke",
    "notif": {"from": "Ranger Cole", "msg": "WES. WHY IS MY GIRLFRIEND IN MY PARK AT 2AM.", "emoji": "", "color": [60, 110, 71]}, "notif_line": 4,
    "options": [["🤝", "Ask Cole for a truce"], ["🦺", "Recruit Brooke for the day shift too"]],
    "script": {
        "s1": [[0.1, "Nobody voted, so the crowd's choice: night patrol with Brooke. His trap: a candy bar. The Wraith ate it. Left the wrapper."]],
        "s2": X, "s4": X, "s5": X,
        "sc": [[0.1, "Brooke texted. Outside the gate. Brought two flashlights. And your vest? No."]],
        "s3": [[0.1, "Then Brooke found out: the Wraith hates light."],
               [0.1, "Wes grabbed a leaf blower. Wrong way. Forty wrappers. In his face."],
               [0.1, "Two A M: forty-one wrappers. Two bags. Park cleaner."],
               [0.1, "Day eight. Headlights. Cole. Wes. Why is my girlfriend in my park at two A M."],
               [0.1, "Then, on the bench: his vest. And a note. Real hits only. W."]],
        "sv": [[0.1, "Ask Cole for a truce, or recruit Brooke for the day shift too? What should Wes do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "22", "from": "24", "at": ["s3", 3], "color": YEL},
                      {"label": "PARK CLEAN", "value": "16%", "from": "12%", "at": ["s3", 2], "color": [120, 225, 120]},
                      {"label": "HORDE HP", "value": "2,200", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["brooke", "wraith", "light", "leaf", "blower", "wrong", "forty", "face", "forty-one", "bags", "cole", "girlfriend", "two", "vest", "note", "real", "hits"]},
    "comments": [],
    "stickers": [
        cal("24", "DAYS LEFT"),
        st("s1", 0, "VOTES SO FAR: 0", DARK, 470, 56, fg=WHT, angle=-2, hold=2.2, delay=0.1),
        st("sc", 0, "NO VEST", [224, 90, 140], 640, 90, angle=-4, hold=1.8, delay=2.0),
        st("s3", 0, "IT HATES LIGHT", YEL, 580, 76, fg=BLK, angle=5, delay=0.8),
        st("s3", 1, "-9,000 AURA", RED, 580, 90, angle=-4, delay=1.4),
        st("s3", 2, "PARK CLEAN +4%", GREEN, 580, 80, angle=4, delay=1.2),
        st("s3", 4, "REAL HAULS ONLY: COMMENT YOURS + CITY", YEL, 760, 40, fg=BLK, angle=-3, hold=2.4, delay=2.0),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO'D BRING THE FLASHLIGHT", YEL, 1340, 34, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["DAY 8", "IT ATE THE TRAP"],
    "chat": {"name": "Brooke", "sub": "the ex", "msgs": [["them", "outside the gate"], ["them", "brought 2 flashlights"], ["them", "and ur vest?? no"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TRUCE  or  BROOKE ON DAYS"},
    "beats": [{"scene": "sc", "line": 0, "image": "wes_d07_brooke.jpg"}, {"scene": "s3", "line": 0, "image": "wes_d07_light.jpg"},
              {"scene": "s3", "line": 1, "image": "wes_d07_blower.jpg"}, {"scene": "s3", "line": 2, "image": "wes_d07_bags.jpg"},
              {"scene": "s3", "line": 3, "image": "wes_d07_cole.jpg"}, {"scene": "s3", "line": 4, "image": "wes_d07_note.jpg"},
              {"scene": "sv", "line": 0, "image": "wes_d07_hook.jpg"}],
    "cover_image": "wes_d07_hook.jpg"})
save("horde_story_d07", c)
