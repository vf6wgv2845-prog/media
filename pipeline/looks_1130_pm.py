"""Nov 30 evening main run: looks for Jess D10-11 (brunch with Sienna -> the tea: Ryan's speech), Theo D14 (tell Maya),
Danny D10 (dinner with Tara; she knew), Malik D14 (cram with Tyler, film as the reward), Rosie D13 (Dee tastes it),
Wes D7-8 (night patrol with Brooke).
Run: python3 -I pipeline/looks_1130_pm.py [filter]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
A = os.path.join(HERE, "assets")
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

def mug(x, y, spill=False, label=""):
    g = (f'<g transform="translate({x} {y})"><rect x="-70" y="-80" width="140" height="150" rx="16" fill="#fff" stroke="{INK}" stroke-width="7"/>'
         f'<path d="M70 -40 Q120 -40 120 0 Q120 40 70 40" fill="none" stroke="{INK}" stroke-width="7"/>'
         f'<ellipse cx="0" cy="-80" rx="70" ry="16" fill="#b5835a" stroke="{INK}" stroke-width="6"/>')
    if label: g += f'<text x="0" y="10" font-family="Inter" font-weight="900" font-size="30" text-anchor="middle" fill="#c0504d">{label}</text>'
    if spill: g += f'<path d="M-60 70 Q-120 120 -40 140 Q40 160 110 120 Q60 90 40 70 Z" fill="#b5835a" stroke="{INK}" stroke-width="5" opacity=".9"/>'
    return g + '</g>'

def paper(x, y, lines, ang=-5, w=400):
    h = 90 + 50 * len(lines)
    t = "".join(f'<text x="0" y="{-h / 2 + 70 + i * 50}" font-family="Comic Sans MS, Inter" font-weight="700" font-size="36" text-anchor="middle" fill="#2b4fa3">{l}</text>' for i, l in enumerate(lines))
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#fffbe6" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<line x1="{-w / 2}" y1="{-h / 2 + 40 + k * 50}" x2="{w / 2}" y2="{-h / 2 + 40 + k * 50}" stroke="#9cc3e6" stroke-width="3"/>' for k in range(len(lines) + 1)) + t + '</g>')

def bread(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-130 0 L130 0 L100 80 L-100 80 Z" fill="#b5835a" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="-40" cy="-10" rx="60" ry="34" fill="#e9b872" stroke="{INK}" stroke-width="5"/><ellipse cx="40" cy="-14" rx="60" ry="34" fill="#dca55e" stroke="{INK}" stroke-width="5"/></g>')

specs = []
# ---------------- Jess D10-11 (brunch with Sienna; the tea = Ryan's best-man speech is about "the one that got away")
JD = {"hair_style": "bun_bangs", "top": "hoodie", "top_color": "#e78fb3", "top_dark": "#c56f93", "makeup": 2, "phone": False, "bags": False}
def jd(**k):
    d = dict(JD); d.update(k); return d
specs += [
    {"out": f"{A}/jess_d10_hook.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="shock", brow_tilt=14, sweat=True),
     "extra": mug(560, 1330, spill=True) + sign(560, 1150, ["THE TEA:", "ON HER HOODIE"], bg="#fff8e7", fg="#c0504d", size=42, angle=-4)
              + burst(830, 980, "SPLASH", r=110, size=36)},
    {"out": f"{A}/jess_d10_chat.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="flat", brow_tilt=-6, gaze=1),
     "extra": phone(560, 1210, ["missed u at", "practice", "", "the mat was", "lonely"], title="RYAN", w=340, h=360, size=30, angle=-4)},
    {"out": f"{A}/jess_d10_menu.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="sad", brow_tilt=12),
     "extra": sign(560, 1180, ["WAITER:", "\"OUR 9 BENEDICTS...\""], bg="#fff8e7", fg="#c0504d", size=40, angle=3)
              + chip(560, 1330, "40 MIN OF MENU", bg="#1f1b2d", fg="#ffd166", size=38, angle=-3)},
    {"out": f"{A}/jess_d10_grandma.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="shock", brow_tilt=10, gaze=-1),
     "extra": phone(560, 1220, ["GRANDMA", "(speaker)", "", "\"IS SHE THERE?", "IS SHE PRETTY?\""], title="CALLING...", w=340, h=380, size=30, angle=5, title_bg="#2a9d8f")},
    {"out": f"{A}/jess_d10_basket.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="smirk", brow_tilt=-10),
     "extra": bread(560, 1330) + sign(560, 1160, ["BOTH PHONES:", "IN THE BREAD"], bg="#ffd166", fg=INK, size=42, angle=-3)},
    {"out": f"{A}/jess_d10_tea.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="shock", brow_tilt=16, gaze=1),
     "extra": paper(560, 1240, ["BEST MAN SPEECH", "(draft 4)", "\"...the one", "that got away\""], ang=-4)},
    {"out": f"{A}/jess_d10_chloe.jpg", "who": "jess", "scene": "jess_bedroom", "look": jd(mouth="shock", brow_tilt=14, sweat=True, gaze=-1),
     "extra": phone(560, 1210, ["ryan's practicing", "his speech", "tonight", "", "at OUR house"], title="CHLOE", w=340, h=380, size=30, angle=-4, title_bg="#e05a8c")},
    {"out": f"{A}/jess_d10_mirror.jpg", "who": "jess", "scene": "jess_bedroom", "look": jd(mouth="smile", brow_tilt=-8, makeup=3),
     "extra": sign(560, 1180, ["SIENNA'S RULE:", "\"CHIN UP. HOODIE OFF.\""], bg="#fff8e7", fg="#c0504d", size=36, angle=3)},
]
# ---------------- Theo D14 (3D base theo_haircut.jpg + overlays): tell Maya the suit is for her
TH = f"{A}/theo_haircut.jpg"
def lock(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-50 -20 L-50 -80 Q0 -140 50 -80 L50 -20" fill="none" stroke="#9aa0a6" stroke-width="18"/>'
            f'<rect x="-80" y="-30" width="160" height="130" rx="18" fill="#d9a520" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="30" r="16" fill="{INK}"/></g>')
theo = [
    {"base": TH, "out": f"{A}/theo_d14_hook.jpg", "svg": phone(540, 1220, ["the suit is", "for Uncle"], title="SENT TO: MAYA", w=380, h=300, size=40, angle=-4, title_bg="#e5484d")
     + chip(540, 1430, "AUTOCORRECT", bg="#d62828", fg="#fff", size=44, angle=4)},
    {"base": TH, "out": f"{A}/theo_d14_chat.jpg", "svg": phone(540, 1230, ["uncle who??", "", "ur uncle is", "in florida"], title="MAYA", w=360, h=380, size=34, angle=4)},
    {"base": TH, "out": f"{A}/theo_d14_locker.jpg", "svg": sign(540, 1230, ["PLAN 2: HER LOCKER", "JAKE'S LOCKER", "IS NEXT TO HERS"], bg="#fff8e7", fg="#c0504d", size=40, angle=-3)},
    {"base": TH, "out": f"{A}/theo_d14_note.jpg", "svg": sign(540, 1230, ["PLAN 3: A NOTE", "IN HER BACKPACK"], bg="#fff8e7", fg="#c0504d", size=44, angle=3)
     + chip(540, 1400, "IT WAS JAKE'S BACKPACK", bg="#1f1b2d", fg="#ffd166", size=36, angle=-3)},
    {"base": TH, "out": f"{A}/theo_d14_said.jpg", "svg": sign(540, 1240, ["BUS STOP.", "\"THE SUIT'S FOR YOU.\""], bg="#ffd166", fg=INK, size=46, angle=-3)},
    {"base": TH, "out": f"{A}/theo_d14_maya.jpg", "svg": phone(540, 1220, ["i know.", "ur mom told", "my mom", "", "pass finals.", "then ask me"], title="MAYA", w=360, h=440, size=32, angle=-4)},
    {"base": TH, "out": f"{A}/theo_d14_jake.jpg", "svg": lock(800, 1050) + phone(500, 1250, ["heard u asked", "maya", "", "cute.", "i'm asking her", "friday"], title="JAKE", w=360, h=440, size=30, angle=4, title_bg="#e5484d")},
]
# ---------------- Danny D10 (dinner with Tara at the $90 steakhouse; Brock at the next table; Tara knew all along)
def steak(x, y):
    return (props.plate(x, y, food="#8a4b2a", rx=150) + f'<path d="M{x - 15} {y - 60} L{x - 15} {y + 40} M{x + 25} {y - 60} L{x + 25} {y + 40}" stroke="#c0c4cc" stroke-width="10"/>')
specs += [
    {"out": f"{A}/danny_d10_hook.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": sign(540, 1220, ["SPARKLING WATER:", "$8"], bg="#fff8e7", fg="#c0504d", size=48, angle=-4) + chip(540, 1390, "HAS: $113", bg="#e5484d", fg="#fff", size=42, angle=4)},
    {"out": f"{A}/danny_d10_brock.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "sad", "brow_tilt": 14, "gaze": 1},
     "extra": phone(560, 1250, ["table 6.", "right behind u", "", "ordered the", "lobster. ur tab?"], title="BROCK", w=340, h=380, size=32, angle=-5, title_bg="#e5484d")},
    {"out": f"{A}/danny_d10_lobster.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": -1},
     "extra": sign(540, 1230, ["LOBSTER: $64", "SENT BACK. TWICE."], bg="#fff8e7", fg="#c0504d", size=44, angle=3)},
    {"out": f"{A}/danny_d10_forks.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "smile", "brow_tilt": -6, "gaze": 1},
     "extra": steak(540, 1330) + sign(540, 1130, ["ONE STEAK.", "TWO FORKS."], bg="#ffd166", fg=INK, size=44, angle=-3)},
    {"out": f"{A}/danny_d10_check.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 12},
     "extra": sign(540, 1230, ["THE CHECK:", "TARA WAS FASTER"], bg="#fff8e7", fg="#c0504d", size=44, angle=-4)},
    {"out": f"{A}/danny_d10_knew.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 18, "sweat": True, "gaze": 1},
     "extra": phone(560, 1250, ["i googled u", "on day one", "", "phone kiosk.", "5th street."], title="TARA", w=340, h=380, size=32, angle=4, title_bg="#e05a8c")},
    {"out": f"{A}/danny_d10_ceo.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": sign(540, 1220, ["TARA:", "\"$101 IN COCOA", "TO SPITE MY BROTHER?", "THAT'S A CEO.\""], bg="#fff8e7", fg="#c0504d", size=34, angle=-3)},
    {"out": f"{A}/danny_d10_smiling.jpg", "who": "danny", "scene": "dining", "look": {"mouth": "smirk", "brow_tilt": -6, "gaze": -1},
     "extra": phone(560, 1250, ["why is she", "smiling", "", "what did u do"], title="BROCK", w=320, h=330, size=36, angle=-4, title_bg="#e5484d")},
]
# ---------------- Malik D14 (crowd's choice: cram chem with Tyler; @y0ungest1ncharg3's idea = film as the reward)
def card_(x, y, front, ang=-5):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-200" y="-110" width="400" height="220" rx="14" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            f'<line x1="-200" y1="-60" x2="200" y2="-60" stroke="#e5484d" stroke-width="4"/>'
            + "".join(f'<text x="0" y="{-10 + i * 50}" font-family="Inter" font-weight="900" font-size="38" text-anchor="middle" fill="{INK}">{l}</text>' for i, l in enumerate(front)) + '</g>')
def tv(x, y, lines):
    return (f'<g transform="translate({x} {y})"><rect x="-210" y="-140" width="420" height="260" rx="16" fill="#1f1b2d" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-190" y="-120" width="380" height="220" fill="#2d6a4f"/>'
            + "".join(f'<text x="0" y="{-40 + i * 56}" font-family="Inter" font-weight="900" font-size="40" text-anchor="middle" fill="#fff">{l}</text>' for i, l in enumerate(lines)) + '</g>')
specs += [
    {"out": f"{A}/malik_d14_hook.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": card_(540, 1240, ["1 MOLE =", "?"]) + chip(540, 1420, "TYLER'S SISTER, 9: \"6.02 x 10²³\"", bg="#e5484d", fg="#fff", size=32, angle=4)},
    {"out": f"{A}/malik_d14_tyler.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": phone(560, 1250, ["the rule:", "1 right answer", "= 10 sec of", "dez's film"], title="TYLER", w=340, h=380, size=32, angle=-5, title_bg="#4a6cf7")},
    {"out": f"{A}/malik_d14_snacks.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "sad", "brow_tilt": 14},
     "extra": sign(540, 1230, ["SNACKS: 4", "SNACKS LEFT: 0", "RIGHT ANSWERS: 0"], bg="#fff8e7", fg="#c0504d", size=40, angle=3)},
    {"out": f"{A}/malik_d14_mom.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": -1},
     "extra": sign(540, 1230, ["TYLER'S MOM", "QUIZZES. LOUDLY."], bg="#fff8e7", fg="#c0504d", size=44, angle=-3)},
    {"out": f"{A}/malik_d14_film.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "grin", "brow_tilt": -10, "gaze": 1},
     "extra": tv(540, 1240, ["DEZ: ALWAYS", "GOES LEFT"]) + chip(540, 1420, "12 RIGHT = 2 MIN OF FILM", bg="#2a9d8f", fg="#fff", size=34, angle=3)},
    {"out": f"{A}/malik_d14_dez.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True},
     "extra": phone(560, 1250, ["nice notes", "", "who told u", "i go left"], title="DEZ", w=330, h=330, size=36, angle=4, title_bg="#e5484d")},
]
# ---------------- Rosie D13 (crowd's choice: judge Dee tastes the ramen; she says Julian made her the SAME egg)
def bowl(x, y, s=1.0, egg="jammy", salty=False):
    broth = "#7a4e2a" if salty else "#c9894a"
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -30 L170 -30 Q160 120 0 140 Q-160 120 -170 -30 Z" fill="#f7f4ee" stroke="{INK}" stroke-width="8"/>'
         f'<ellipse cx="0" cy="-30" rx="170" ry="40" fill="{broth}" stroke="{INK}" stroke-width="7"/>'
         + "".join(f'<path d="M{-110 + k * 40} -40 q15 -15 30 0 t30 0" fill="none" stroke="#f2d27a" stroke-width="7"/>' for k in range(5)))
    if egg:
        g += f'<ellipse cx="80" cy="-42" rx="42" ry="26" fill="#d9a05b" stroke="{INK}" stroke-width="5"/><ellipse cx="80" cy="-42" rx="20" ry="13" fill="#f4a300"/>'
    g += f'<path d="M-60 -50 l12 -8 M-30 -48 l10 -10 M0 -52 l12 -6" stroke="#3a9d4f" stroke-width="8"/>'
    return g + '</g>'
specs += [
    {"out": f"{A}/rosie_d13_hook.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True},
     "extra": bowl(540, 1330, 0.85) + sign(540, 1150, ["DEE: \"JULIAN MADE", "ME THIS EGG.\""], bg="#fff8e7", fg="#c0504d", size=40, angle=-4)},
    {"out": f"{A}/rosie_d13_julian.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smirk", "brow_tilt": -12, "gaze": 1},
     "extra": phone(560, 1250, ["heard dee's", "coming over", "", "tell her i", "said hi ;)"], title="JULIAN", w=340, h=380, size=32, angle=-5, title_bg="#4a6cf7")},
    {"out": f"{A}/rosie_d13_early.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True, "gaze": -1},
     "extra": sign(540, 1230, ["DEE: 40 MIN EARLY", "BROTH: 40 MIN LATE"], bg="#fff8e7", fg="#c0504d", size=40, angle=3)},
    {"out": f"{A}/rosie_d13_salty.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "sad", "brow_tilt": 14},
     "extra": bowl(540, 1330, 0.85, salty=True) + sign(540, 1150, ["BOWL 1: MILO", "\"SEASONED\" IT"], bg="#fff8e7", fg="#c0504d", size=40, angle=-3)},
    {"out": f"{A}/rosie_d13_egg.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": bowl(540, 1330, 0.85) + sign(540, 1150, ["SOY + MIRIN EGG", "8 HOURS"], bg="#ffd166", fg=INK, size=42, angle=4)},
    {"out": f"{A}/rosie_d13_dee.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smile", "brow_tilt": -6, "gaze": 1},
     "extra": sign(540, 1230, ["DEE: \"THE EGG? 10/10.", "THE BROTH? GIVE IT", "A WEEK.\""], bg="#fff8e7", fg="#c0504d", size=36, angle=-3)},
    {"out": f"{A}/rosie_d13_milo.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 16, "gaze": -1},
     "extra": sign(540, 1180, ["MILO'S PHONE:", "1 NEW MSG"], bg="#fff8e7", fg="#c0504d", size=44, angle=3) + chip(540, 1330, "JULIAN: \"good work, agent\"", bg="#4a6cf7", fg="#fff", size=34, angle=-3)},
]
# ---------------- Wes D7-8 (crowd's choice: night patrol with Brooke; Cole catches them; the Wraith returns the vest with a note)
def flashlight(x, y, ang=-20):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><path d="M0 0 L-260 -120 L-260 120 Z" fill="#fff6b0" opacity=".55"/>'
            f'<rect x="0" y="-30" width="170" height="60" rx="14" fill="#3a3a48" stroke="{INK}" stroke-width="6"/><rect x="-10" y="-40" width="30" height="80" rx="8" fill="#c0c4cc" stroke="{INK}" stroke-width="6"/></g>')
def wrappers(x, y, n=6):
    cols = ["#e5484d", "#ffd166", "#4a6cf7", "#2a9d8f", "#e78fb3", "#f4a261"]
    return "".join(f'<g transform="translate({x - 250 + (k % 6) * 100} {y + (k // 6) * 70}) rotate({(k * 37) % 60 - 30})"><rect x="-38" y="-20" width="76" height="40" rx="6" fill="{cols[k % 6]}" stroke="{INK}" stroke-width="5"/>'
                   f'<path d="M-38 -20 L-52 -30 L-52 30 L-38 20 M38 -20 L52 -30 L52 30 L38 20" fill="{cols[k % 6]}" stroke="{INK}" stroke-width="4"/></g>' for k in range(n))
specs += [
    {"out": f"{A}/wes_d07_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": wrappers(540, 1260, 6) + sign(540, 1120, ["CANDY BAR TRAP:", "IT ATE THE CANDY"], bg="#fff8e7", fg="#c0504d", size=40, angle=-4)},
    {"out": f"{A}/wes_d07_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": phone(560, 1260, ["outside the gate", "brought 2", "flashlights", "", "and ur vest?? no"], title="BROOKE", w=340, h=380, size=30, angle=-5, title_bg="#e05a8c")},
    {"out": f"{A}/wes_d07_light.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": -1},
     "extra": flashlight(820, 1150) + sign(420, 1300, ["THE WRAITH", "HATES LIGHT"], bg="#1f1b2d", fg="#8fe36b", size=40, angle=3)},
    {"out": f"{A}/wes_d07_blower.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 16, "sweat": True},
     "extra": wrappers(540, 1200, 12) + sign(540, 1420, ["LEAF BLOWER:", "WRONG WAY"], bg="#fff8e7", fg="#c0504d", size=40, angle=-3)},
    {"out": f"{A}/wes_d07_bags.jpg", "who": "wes", "scene": "street", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": sign(540, 1230, ["2 A.M.", "41 WRAPPERS. 2 BAGS."], bg="#ffd166", fg=INK, size=44, angle=4)},
    {"out": f"{A}/wes_d07_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 18, "sweat": True, "gaze": 1},
     "extra": phone(560, 1260, ["WES.", "WHY IS MY", "GIRLFRIEND IN", "MY PARK AT 2AM."], title="RANGER COLE", w=350, h=380, size=32, angle=-4, title_bg="#2f6b3a")},
    {"out": f"{A}/wes_d07_note.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 12, "gaze": -1},
     "extra": paper(540, 1240, ["VEST RETURNED.", "REAL HITS ONLY.", "-W"], ang=4, w=380)},
]
if ONLY:
    specs = [s for s in specs if ONLY in s["out"]]; theo = [t for t in theo if ONLY in t["out"]]
props.render_many(specs)
if theo: props.overlay_many(theo)
outs = [s["out"] for s in specs] + [t["out"] for t in theo]
props.strip(outs, "/tmp/claude-0/looks_1130pm.jpg", w=140)
print("ok", len(outs))
