"""Builds the Nov 29 midday episode configs from the Nov 28 midday configs (same engine keys)."""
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

# ---------------- Malik: chem test tomorrow, Mom froze his basketball (vote stays open: Ask Jada vs Dez's film)
KENNY = {"user": "kennydaakidd", "text": "Jada ig", "likes": 1}
c = load("malik_bonus_1128")
c.update({
    "image": "malik_b1129m_hook.jpg", "pill": "SEASON 1  •  BONUS",
    "hook": ["Chem test tomorrow.", "Mom froze his ball.", "Ransom: 10/10."], "hook_emoji": "🧊",
    "name_line": "Sunday.", "sub_line": "Bonus  •  5 days to the tourney",
    "notif": {"from": "Dez", "msg": "film's still up. scared?", "emoji": "", "color": [235, 80, 95]}, "notif_line": 3, "notif_y": 380,
    "script": {
        "s1": [[0.1, "Chem test tomorrow. No C, no tourney. So Mom froze his basketball."],
               [0.1, "Ransom: ten out of ten on moles."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Mom: ten out of ten, or it stays in the freezer. Love you."]],
        "s3": [[0.1, "Quiz one. Four out of ten. The ball got frost."],
               [0.1, "Quiz two. Tyler on FaceTime got eight. Tyler doesn't take chem."],
               [0.1, "Quiz three. One mole: six point oh two times ten to the twenty-third. Nine. That's nine."],
               [0.1, "Then Jada: good luck tomorrow. And Dez: film's still up. Scared?"]],
        "sv": [[0.1, "Ask Jada to the tourney, or watch Dez's film? What should Malik do?"]]},
    "hud": {"tiles": [{"label": "DAY", "value": "12/30", "color": YEL}, {"label": "OVR", "value": "78", "color": [255, 150, 60]},
                      {"label": "HYPE", "value": "37/100", "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["chem", "test", "tomorrow", "freezer", "ten", "moles", "four", "frost", "tyler", "eight", "mole", "nine", "jada", "dez", "film"]},
    "comments": [dict(KENNY, scene="s1", line=0, delay=0.15, y=1450, hold=2.2),
                 dict(KENNY, scene="s3", line=1, delay=0.2, y=1450, hold=2.2)],
    "stickers": [
        {"scene": "s1", "line": 1, "delay": 0.4, "kind": "calendar", "text": "5", "label": "TOURNEY IN", "x": 230, "y": 1480, "hold": 2.0},
        st("s1", 1, "BALL: FROZEN", BLUE, 600, 90, angle=4, delay=0.3),
        st("sc", 0, "LOVE U (THREATENING)", YEL, 640, 56, fg=BLK, angle=-4, hold=1.8, delay=1.6),
        st("s3", 0, "-1,500 AURA", RED, 800, 96, angle=5, delay=0.3),
        st("s3", 1, "HE DOESN'T TAKE CHEM", DARK, 800, 60, fg=WHT, angle=-3, delay=2.2),
        st("s3", 2, "THE TRICK: 1 MOLE = 6.022 x 10^23 PARTICLES", YEL, 800, 40, fg=BLK, angle=-3, hold=2.4, delay=0.6),
        st("s3", 2, "THAT'S NINE...", DARK, 960, 70, fg=WHT, angle=3, delay=2.6),
        st("sv", 0, "ASK JADA LEADS 1-0", DARK, 1170, 56, fg=WHT, angle=-2, hold=3.0, delay=0.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO STUDIES THE NIGHT BEFORE", YEL, 1340, 36, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["BONUS", "BALL IN THE FREEZER"],
    "chat": {"name": "Mom", "sub": "chem test tmrw", "msgs": [["them", "ball's in the freezer."], ["them", "10/10 on moles or it stays there."], ["them", "love u"]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "ASK JADA  or  DEZ'S FILM"},
    "beats": [{"scene": "sc", "line": 0, "image": "malik_b1129m_phone.jpg"}, {"scene": "s3", "line": 0, "image": "malik_b1129m_four.jpg"},
              {"scene": "s3", "line": 1, "image": "malik_b1129m_tyler.jpg"}, {"scene": "s3", "line": 2, "image": "malik_b1129m_nine.jpg"},
              {"scene": "s3", "line": 3, "image": "malik_b1129m_two.jpg"}, {"scene": "sv", "line": 0, "image": "malik_b1129m_hook.jpg"}],
    "cover_image": "malik_b1129m_hook.jpg", "motion": True})
save("malik_bonus_1129", c)

# ---------------- Rosie: Dee's onion test, 6 AM (vote stays open: ramen for real vs more fake tips)
JESS = {"user": "i_jess_1996_i", "text": "Ramen", "likes": 0}
c = load("rosie_bonus_1128")
c.update({
    "image": "rosie_b1129m_hook.jpg", "pill": "SEASON 1  •  BONUS",
    "hook": ["6 AM. The judge.", "One onion.", "Eyes: dry."], "hook_emoji": "🧅",
    "name_line": "Sunday.", "sub_line": "Bonus  •  20 days to the cook-off",
    "notif": {"from": "Julian", "msg": "heard u SOBBED at dee's test lol", "emoji": "", "color": [90, 150, 240]}, "notif_line": 2, "notif_y": 380,
    "script": {
        "s1": [[0.1, "Six A M. A cook-off judge watched her dice one onion. No crying allowed."],
               [0.1, "Sharp knife. Slow cuts. Her eyes: dry."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Dee texted. Good. Now forty more. Same rule."]],
        "s3": [[0.1, "Onion twelve. Still dry. Chef Marco walked in and started sobbing."],
               [0.1, "Onion forty. Milo walked in. He cried too. He always cries."],
               [0.1, "Then Julian texted. Heard you sobbed at Dee's test. Milo told me."],
               [0.1, "Milo told him that. Fake tip number two. Rosie didn't even smile. Much."]],
        "sv": [[0.1, "Make the ramen for real, or feed Julian more fake tips? What should Rosie do?"]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "20", "color": YEL}, {"label": "SKILL", "value": "80%", "color": GREEN},
                      {"label": "BUZZ", "value": "51/100", "color": [236, 110, 180]}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["six", "judge", "onion", "crying", "sharp", "knife", "slow", "dry", "forty", "marco", "sobbing", "milo", "julian", "dee", "fake", "tip"]},
    "comments": [dict(JESS, scene="s1", line=0, delay=0.15, y=1450, hold=2.2),
                 dict(JESS, scene="s3", line=0, delay=0.3, y=1450, hold=2.2)],
    "stickers": [
        {"scene": "s1", "line": 1, "delay": 0.6, "kind": "calendar", "text": "20", "label": "COOK-OFF IN", "x": 230, "y": 1480, "hold": 2.0},
        st("s1", 1, "TEARS: 0", GREEN, 600, 96, angle=-5, delay=0.6, fg=BLK),
        st("sc", 0, "40. MORE. ONIONS.", YEL, 640, 64, fg=BLK, angle=-4, hold=1.8, delay=1.2),
        st("s3", 0, "+900 AURA", GREEN, 600, 96, angle=4, delay=0.3, fg=BLK),
        st("s3", 0, "MARCO: SOBBING", BLUE, 800, 70, angle=-4, delay=2.0),
        st("s3", 1, "MILO: SOBBING (AGAIN)", BLUE, 600, 64, angle=4, delay=1.6),
        st("s3", 1, "THE TRICK: SHARP KNIFE, SLOW CUTS", YEL, 800, 48, fg=BLK, angle=-3, hold=2.2, delay=1.4),
        st("s3", 3, "FAKE TIP #2", BLUE, 800, 84, angle=4, delay=0.3),
        st("sv", 0, "RAMEN LEADS 1-0", DARK, 1170, 56, fg=WHT, angle=-2, hold=3.0, delay=0.2),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO CRIES AT ONIONS", YEL, 1340, 42, fg=BLK, angle=-3, hold=3.0, delay=1.2)],
    "cover_title": ["BONUS", "40 ONIONS. 0 TEARS"],
    "chat": {"name": "Dee", "sub": "cook-off judge, 12 yrs", "msgs": [["them", "good."], ["them", "now 40 more."], ["them", "same rule."]]},
    "open_vote": {"title": "HER MOVE?", "hint": "RAMEN  or  MORE FAKE TIPS"},
    "beats": [{"scene": "sc", "line": 0, "image": "rosie_b1129m_phone.jpg"}, {"scene": "s3", "line": 0, "image": "rosie_b1129m_marco.jpg"},
              {"scene": "s3", "line": 1, "image": "rosie_b1129m_milo.jpg"}, {"scene": "s3", "line": 2, "image": "rosie_b1129m_julian.jpg"},
              {"scene": "sv", "line": 0, "image": "rosie_b1129m_hook.jpg"}],
    "cover_image": "rosie_b1129m_marco.jpg", "motion": True})
save("rosie_bonus_1129", c)

# ---------------- Wes midday short beat (<= 20 s): Cole's office at noon (vote stays open)
c = load("horde_story_midday_1128")
c.update({
    "image": "wes_b1129m_hook.jpg", "pill": "THE TRASH HORDE  •  BONUS",
    "hook": ["Noon. Cole's office.", "No Cole.", "Just the cup."], "hook_emoji": "🥤",
    "script": {
        "s1": [[0.1, "Noon. Cole's office. Cole wasn't there. The cup was. In his chair."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "Ranger Cole: Don't sit in my chair. I'm at lunch."]],
        "s3": [[0.1, "Then Brooke texted. Cole's having lunch at my place. Why did you throw the cup?"],
               [0.1, "The cup sat in Cole's chair. Smiling."]],
        "sv": [[0.1, "Tell Brooke why, or ask Cole for a truce? What should Wes do? And real litter you pick up hits the Horde."]]},
    "hud": {"tiles": [{"label": "DAYS LEFT", "value": "25", "color": YEL}, {"label": "PARK CLEAN", "value": "9%", "color": GREEN},
                      {"label": "HORDE HP", "value": "2,700", "color": RED}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["noon", "cole", "office", "cup", "chair", "lunch", "brooke", "throw", "smiling"]},
    "chat": {"name": "Ranger Cole", "sub": "his boss (her bf)", "msgs": [["them", "WES."], ["them", "DON'T SIT IN MY CHAIR."], ["them", "I'M AT LUNCH."]]},
    "open_vote": {"title": "WHAT NOW?", "hint": "TELL BROOKE WHY  or  TRUCE W/ COLE"},
    "stickers": [
        st("s1", 0, "WHERE'S COLE?", DARK, 600, 80, fg=WHT, angle=4, delay=1.2),
        st("sc", 0, "ALL CAPS AGAIN", YEL, 640, 64, fg=BLK, angle=-4, hold=1.6, delay=1.4),
        st("s3", 0, "AT HIS EX'S PLACE??", RED, 800, 76, angle=-4, delay=2.0),
        st("s3", 1, "BUTT GOBLIN: 2,700 HP. DEADLINE TONIGHT", YEL, 1420, 36, fg=BLK, angle=3, hold=2.0, delay=0.4),
        st("sv", 0, "VOTES SO FAR: 0", YEL, 585, 66, fg=BLK, angle=-3, hold=2.0),
        st("sv", 0, "SEND TO THE FRIEND WHOSE EX MOVED ON FAST", YEL, 1250, 36, fg=BLK, angle=-3, hold=2.6, delay=0.6)],
    "cover_title": ["BONUS", "THE CUP TOOK HIS CHAIR"],
    "beats": [{"scene": "sc", "line": 0, "image": "wes_b1129m_cole.jpg"}, {"scene": "s3", "line": 0, "image": "wes_b1129m_brooke.jpg"},
              {"scene": "s3", "line": 1, "image": "wes_b1129m_chair.jpg"}, {"scene": "sv", "line": 0, "image": "wes_b1129m_hook.jpg"}],
    "cover_image": "wes_b1129m_hook.jpg", "comments": [],
    "notif": {"from": "Brooke", "msg": "cole's having lunch at my place", "emoji": "", "color": [236, 110, 160]}, "notif_line": 0, "notif_y": 380})
save("horde_story_midday_1129", c)

# ---------------- History #9 (Gus): the Great Stink, 1858
c = load("history_e08")
c.update({
    "image": "gus_e09_point_wharf.jpg", "pill": "THAT REALLY HAPPENED  •  STORY #9",
    "hook": ["London's river", "smelled so bad,", "Parliament panicked."], "hook_emoji": "🤢",
    "script": {
        "s1": [[0.1, "1858. London's river smelled so bad, Parliament panicked."],
               [0.1, "A hot summer. London's sewage flowed into the Thames. Right past Parliament."]],
        "s2": [[0.1, "x"]], "s4": [[0.1, "x"]], "s5": [[0.1, "x"]],
        "sc": [[0.1, "The director texted. Gus. Stop talking to the exhibits."]],
        "s3": [[0.1, "First fix: curtains soaked in chloride of lime. Didn't work."],
               [0.1, "The Times: members fled the library, handkerchiefs to their noses."],
               [0.1, "So they rushed a bill through. Law in eighteen days."],
               [0.1, "Engineer Joseph Bazalgette built brick sewer tunnels. London still uses them."]],
        "sv": [[0.1, "That really happened. Which true story tomorrow night?"]]},
    "hud": {"tiles": [{"label": "YEAR", "value": "1858", "color": YEL}, {"label": "BILL TO LAW", "value": "18 DAYS", "color": GREEN}]},
    "captions": {"scenes": ["s1", "s3"], "y": 1200, "keywords": ["1858", "london", "river", "thames", "parliament", "sewage", "curtains", "lime", "times", "handkerchief", "eighteen", "days", "bazalgette", "sewer"]},
    "comments": [],
    "stickers": [
        st("s1", 1, "THE GREAT STINK, SUMMER 1858", DARK, 560, 56, fg=WHT, angle=-3, delay=0.4),
        st("s3", 0, "-10,000 AURA (THE RIVER)", RED, 800, 60, angle=4, delay=0.3),
        st("s3", 1, "HANDKERCHIEFS: OUT", BLUE, 800, 70, angle=-4, delay=1.2),
        st("s3", 2, "RECORD TIME", YEL, 800, 56, fg=BLK, angle=3, delay=1.0),
        st("s3", 3, "STILL IN USE", GREEN, 800, 80, fg=BLK, angle=-3, hold=2.0, delay=1.6),
        st("sv", 0, "SEND THIS TO THE FRIEND WHO ONLY CLEANS WHEN IT STINKS", YEL, 1250, 36, fg=BLK, angle=-3, hold=3.0, delay=1.0)],
    "cover_title": ["1858", "THE GREAT STINK"],
    "chat": {"name": "Museum Director", "sub": "boss", "msgs": [["them", "GUS."], ["them", "STOP TALKING TO THE EXHIBITS."], ["me", "this one's about sewage"], ["them", "IT'S 2 AM, GUS."]]},
    "open_vote": {"title": "NEXT TRUE STORY?", "hint": "NAME A STORY YOU WANT"},
    "beats": [{"scene": "s1", "line": 1, "image": "gus_e09_ex_wharf.jpg"}, {"scene": "sc", "line": 0, "image": "gus_e09_phone.jpg"},
              {"scene": "s3", "line": 0, "image": "gus_e09_curtains.jpg"}, {"scene": "s3", "line": 1, "image": "gus_e09_ex_parl.jpg"},
              {"scene": "s3", "line": 2, "image": "gus_e09_law.jpg"}, {"scene": "s3", "line": 3, "image": "gus_e09_ex_monet.jpg"},
              {"scene": "sv", "line": 0, "image": "gus_e09_point_wharf.jpg"}],
    "cover_image": "gus_e09_point_wharf.jpg", "motion": True,
    "notif": {"from": "Museum Director", "msg": "GUS. WHAT IS THAT SMELL.", "emoji": "", "color": [236, 110, 180]}, "notif_line": 3, "notif_y": 380})
save("history_e09", c)
