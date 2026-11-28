"""Builds the Nov 28 midday episode configs from the proven Nov 27 midday configs (same engine keys)."""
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

# ---------------- Malik: left hand only, all day (vote stays open: Study with Jada Sunday vs Dez's film)
c = load("malik_bonus_1127")
c.update({
    "image": "malik_b1128_hook.jpg", "pill": "SEASON 1  •  BONUS",
    "hook": ["Left hand only.", "All day.", "Cereal: floor."], "hook_emoji": "🥣",
    "name_line": "Saturday.", "sub_line": "Bonus  •  6 days to the tourney",
    "notif": {"from": "Dez", "msg": "film's still up", "emoji": "", "color": [235, 80, 95]}, "notif_line": 3, "notif_y": 380,
    "script": {
        "s1": [[0.1, "Saturday. His coach said: left hand only. All day."],
               [0.1, "Breakfast. The cereal went on the table. Then the floor."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Coach Reyes texted. Left hand only. That includes your phone."]],
        "s3": [[0.1, "Toothbrush. Left hand. Straight into the gums."],
               [0.1, "The park. First left-handed layup. It went in. That's one."],
               [0.1, "Then he texted Tyler, left-handed. You're going down. It went to Jada."],
               [0.1, "Jada: excuse me? Sunday still? And Dez: film's still up."]],
        "sv": [[0.1, "Study with Jada on Sunday, or scout Dez's film? What should Malik do?"]]},
    "hud": {"tiles": [{"label": "DAY", "value": "10/30", "color": YEL}, {"label": "OVR", "value": "76", "color": [255, 150, 60]},
                      {"label": "HYPE", "value": "36/100", "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["left", "hand", "cereal", "floor", "toothbrush", "gums", "layup", "one", "tyler", "jada", "sunday", "dez", "film"]},
    "comments": [],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 2.6, "kind": "calendar", "text": "6", "label": "TOURNEY IN", "x": 230, "y": 1480, "hold": 2.0},
        st("s1", 1, "*CRUNCH*", RED, 600, 96, angle=4, delay=0.4),
        st("sc", 0, "EVEN THE PHONE", YEL, 640, 64, fg=BLK, angle=-4, hold=1.8, delay=1.2),
        st("s3", 0, "-400 AURA", RED, 600, 100, angle=5, delay=0.3),
        st("s3", 1, "THAT'S ONE...", DARK, 600, 72, fg=WHT, angle=-3, delay=1.2),
        st("s3", 2, "WRONG CHAT", RED, 600, 100, angle=-5, delay=1.6),
        st("s3", 2, "-2,000 AURA", YEL, 780, 80, fg=BLK, angle=4, delay=2.2),
        st("sv", 0, "VOTES SO FAR: 0", DARK, 1170, 56, fg=WHT, angle=-2, hold=3.0, delay=0.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO TEXTS THE WRONG CHAT", YEL, 1340, 38, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["BONUS", "WRONG CHAT"],
    "chat": {"name": "Coach Reyes", "sub": "JV coach", "msgs": [["them", "left hand only today. all day."], ["them", "that includes ur phone."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "STUDY W/ JADA  or  DEZ'S FILM"},
    "beats": [{"scene": "sc", "line": 0, "image": "malik_b1128_phone.jpg"}, {"scene": "s3", "line": 0, "image": "malik_b1128_teeth.jpg"},
              {"scene": "s3", "line": 1, "image": "malik_b1128_layup.jpg"}, {"scene": "s3", "line": 2, "image": "malik_b1128_jada.jpg"},
              {"scene": "s3", "line": 3, "image": "malik_b1128_two.jpg"}, {"scene": "sv", "line": 0, "image": "malik_b1128_hook.jpg"}],
    "cover_image": "malik_b1128_jada.jpg", "motion": True})
save("malik_bonus_1128", c)

# ---------------- Rosie: Dee's onion test (vote stays open: IntelliStudy vs confront the dishwasher)
c = load("rosie_bonus_1127")
c.update({
    "image": "rosie_b1128_hook.jpg", "pill": "SEASON 1  •  BONUS",
    "hook": ["Onion test. 6 AM.", "No crying.", "Onion #1: sobbing."], "hook_emoji": "🧅",
    "name_line": "Saturday.", "sub_line": "Bonus  •  19 days to the cook-off",
    "notif": {"from": "Julian", "msg": "dee's onion test? sharpen ur knife.", "emoji": "", "color": [90, 150, 240]}, "notif_line": 2, "notif_y": 380,
    "script": {
        "s1": [[0.1, "Tomorrow at six, a cook-off judge watches her dice an onion. No crying."],
               [0.1, "Practice onion number one. She was sobbing by the second cut."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Dee: six A M. Dice an onion in front of me. No crying."]],
        "s3": [[0.1, "Onion two. Pink ski goggles. Chef Marco asked who died."],
               [0.1, "Onion three. Sharp knife. Slow cuts. Dry eyes."],
               [0.1, "Then Julian texted. Dee's onion test? Sharpen your knife. She told no one."],
               [0.1, "Marco: How does Julian know about Dee? In the dish pit, a phone lit up."]],
        "sv": [[0.1, "Study food science on IntelliStudy, or confront the dishwasher? What should Rosie do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "19", "color": YEL}, {"label": "SKILL", "value": "78%", "color": GREEN},
                      {"label": "BUZZ", "value": "35/100", "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["dee", "onion", "crying", "sobbing", "goggles", "marco", "sharp", "knife", "slow", "julian", "dish", "pit", "six"]},
    "comments": [],
    "stickers": [
        {"scene": "s1", "line": 0, "delay": 3.0, "kind": "calendar", "text": "19", "label": "COOK-OFF IN", "x": 230, "y": 1480, "hold": 2.0},
        st("s1", 1, "-900 AURA", RED, 600, 100, angle=-5, delay=0.6),
        st("sc", 0, "THE JUDGE. AT 6 AM.", YEL, 640, 62, fg=BLK, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "WHO DIED?", DARK, 600, 90, fg=WHT, angle=4, delay=1.4),
        st("s3", 1, "THE TRICK: SHARP KNIFE, SLOW CUTS", YEL, 760, 52, fg=BLK, angle=-3, hold=2.4, delay=0.4),
        st("s3", 1, "(CORNELL STUDY, 2025)", DARK, 880, 40, fg=WHT, angle=-3, hold=2.0, delay=1.0),
        st("s3", 3, "HOW DOES JULIAN KNOW? (x4)", BLUE, 600, 60, angle=4, delay=0.8),
        st("sv", 0, "VOTES SO FAR: 0", DARK, 1170, 56, fg=WHT, angle=-2, hold=3.0, delay=0.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO CRIES AT ONIONS", YEL, 1340, 42, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["BONUS", "THE ONION TEST"],
    "chat": {"name": "Dee", "sub": "cook-off judge, 12 yrs", "msgs": [["them", "tomorrow. 6am."], ["them", "dice an onion in front of me."], ["them", "no crying."]]},
    "open_vote": {"title": "HER MOVE?", "hint": "INTELLISTUDY  or  CONFRONT HIM"},
    "beats": [{"scene": "sc", "line": 0, "image": "rosie_b1128_phone.jpg"}, {"scene": "s3", "line": 0, "image": "rosie_b1128_goggles.jpg"},
              {"scene": "s3", "line": 1, "image": "rosie_b1128_knife.jpg"}, {"scene": "s3", "line": 2, "image": "rosie_b1128_julian.jpg"},
              {"scene": "s3", "line": 3, "image": "rosie_b1128_pit.jpg"}, {"scene": "sv", "line": 0, "image": "rosie_b1128_hook.jpg"}],
    "cover_image": "rosie_b1128_goggles.jpg", "motion": True})
save("rosie_bonus_1128", c)

# ---------------- Wes midday short beat (<= 20 s): 4 hours behind the trash can (vote stays open)
c = load("horde_story_midday_1127")
c.update({
    "image": "wes_b1128m_hide.jpg", "pill": "THE TRASH HORDE  •  BONUS",
    "hook": ["His ex came", "to help.", "He hid. 4 hours."], "hook_emoji": "🗑️",
    "script": {
        "s1": [[0.1, "His ex came to help at nine. He hid behind a trash can."],
               [0.1, "It's one P M. She's still in the car."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ranger Cole: She's been in the car four hours. Decide."]],
        "s3": [[0.1, "Then Brooke texted. I can see you behind the trash can."],
               [0.1, "The trash can winked."]],
        "sv": [[0.1, "Let Brooke help, or tell her no? What should Wes do? And real litter you pick up hits the Horde."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "27", "color": YEL}, {"label": "PARK CLEAN", "value": "4%", "color": GREEN},
                      {"label": "HORDE HP", "value": "2,600", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["ex", "nine", "trash", "can", "car", "four", "hours", "cole", "brooke", "winked"]},
    "chat": {"name": "Ranger Cole", "sub": "his boss (her bf)", "msgs": [["them", "WES."], ["them", "SHE'S BEEN IN THE CAR 4 HOURS."], ["them", "DECIDE."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "LET BROOKE HELP  or  TELL HER NO"},
    "stickers": [
        st("s1", 1, "HIDING: 4 HRS", RED, 600, 84, angle=4, delay=0.4),
        st("sc", 0, "ALL CAPS AGAIN", YEL, 640, 64, fg=BLK, angle=-4, hold=1.6, delay=1.4),
        st("s3", 1, "-5,000 AURA", RED, 600, 96, angle=-4, delay=0.2),
        st("s3", 1, "BUTT GOBLIN: 2,600 HP. DEADLINE TOMORROW", YEL, 1420, 36, fg=BLK, angle=3, hold=2.0, delay=0.5),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, hold=2.0),
        st("sv", 0, "SEND TO THE FRIEND WHO HIDES FROM THEIR EX", YEL, 1250, 36, fg=BLK, angle=-3, hold=2.6, delay=0.6)],
    "cover_title": ["BONUS", "HID FOR 4 HOURS"],
    "beats": [{"scene": "s1", "line": 1, "image": "wes_b1128m_car.jpg"}, {"scene": "sc", "line": 0, "image": "wes_b1128m_cole.jpg"},
              {"scene": "s3", "line": 0, "image": "wes_b1128m_brooke.jpg"}, {"scene": "s3", "line": 1, "image": "wes_b1128m_hide.jpg"}, {"scene": "sv", "line": 0, "image": "wes_b1128m_hide.jpg"}],
    "cover_image": "wes_b1128m_hide.jpg", "comments": [],
    "notif": {"from": "Brooke", "msg": "i can see u behind the trash can", "emoji": "", "color": [236, 110, 160]}, "notif_line": 0, "notif_y": 380})
save("horde_story_midday_1128", c)

# ---------------- History #8 (Gus): the Pig War, 1859
c = load("history_e07")
c.update({
    "image": "gus_e08_point_pig.jpg", "pill": "THAT REALLY HAPPENED  •  STORY #8",
    "hook": ["The US and Britain", "almost went to war", "over one pig."], "hook_emoji": "🐖",
    "script": {
        "s1": [[0.1, "1859. The US and Britain almost went to war. Over one pig."],
               [0.1, "An island both claimed. An American farmer shot a British company's pig in his garden."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "The director texted. Gus. Stop talking to the exhibits."]],
        "s3": [[0.1, "He offered ten dollars. They wanted more."],
               [0.1, "America sent soldiers. Britain sent warships."],
               [0.1, "By late August: four hundred sixty one soldiers. Fourteen cannons."],
               [0.1, "The British admiral refused to fight over a squabble about a pig. The only casualty: the pig."]],
        "sv": [[0.1, "That really happened. Which true story should I tell tomorrow night?"]]},
    "hud": {"tiles": [{"label": "YEAR", "value": "1859", "color": YEL}, {"label": "CASUALTIES", "value": "1 PIG", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["pig", "war", "1859", "britain", "san", "juan", "island", "ten", "dollars", "warships", "cannons", "admiral", "kaiser", "casualty"]},
    "comments": [],
    "stickers": [
        st("s1", 1, "SAN JUAN ISLAND, JUNE 15, 1859", DARK, 560, 56, fg=WHT, angle=-3, delay=0.4),
        st("s3", 0, "OFFER: $10", BLUE, 560, 90, angle=4, delay=0.3),
        st("s3", 1, "ESCALATING...", RED, 560, 84, angle=-4, delay=1.6),
        st("s3", 2, "ALL FOR 1 PIG", YEL, 760, 84, fg=BLK, angle=3, delay=2.0),
        st("s3", 3, "\"A SQUABBLE ABOUT A PIG\"", DARK, 560, 62, fg=WHT, angle=-3, hold=2.2, delay=0.4),
        st("s3", 3, "ONLY CASUALTY: THE PIG", RED, 760, 66, angle=3, hold=2.2, delay=3.8),
        st("sv", 0, "SEND THIS TO YOUR PETTY FRIEND", YEL, 1250, 48, fg=BLK, angle=-3, hold=3.0, delay=1.0)],
    "cover_title": ["1859", "A WAR OVER A PIG"],
    "chat": {"name": "Museum Director", "sub": "boss", "msgs": [["them", "GUS."], ["them", "STOP TALKING TO THE EXHIBITS."], ["me", "this one's about a pig"], ["them", "IT'S 2 AM, GUS."]]},
    "open_vote": {"title": "NEXT TRUE STORY?", "hint": "NAME A STORY YOU WANT"},
    "beats": [{"scene": "s1", "line": 1, "image": "gus_e08_ex_pig.jpg"}, {"scene": "sc", "line": 0, "image": "gus_e08_phone.jpg"},
              {"scene": "s3", "line": 0, "image": "gus_e08_bill.jpg"}, {"scene": "s3", "line": 1, "image": "gus_e08_ex_ships.jpg"},
              {"scene": "s3", "line": 2, "image": "gus_e08_score.jpg"}, {"scene": "s3", "line": 3, "image": "gus_e08_ex_herd.jpg"},
              {"scene": "sv", "line": 0, "image": "gus_e08_point_pig.jpg"}],
    "cover_image": "gus_e08_point_pig.jpg", "motion": True,
    "notif": {"from": "Museum Director", "msg": "GUS. WHY IS THERE A PIG IN THE GALLERY.", "emoji": "", "color": [236, 110, 180]}, "notif_line": 3, "notif_y": 380})
c["script"]["sv"] = [[0.1, "That really happened. Which true story tomorrow night?"]]
save("history_e08", c)
