"""Nov 29 evening main run: looks for Jess D9 (dance lessons with Walter), Theo D13 (a real haircut),
Danny D8-9 (Tara coaches the push-up rematch), Malik D13 (ask Jada to the tourney), Rosie D12 (classic ramen),
Wes D6 (tell Brooke why he threw the cup; Butt Goblin result).
Run: python3 -I pipeline/looks_1129_pm.py [filter]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
A = os.path.join(HERE, "assets")
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

def shoe(x, y, ang=0, crack=False):
    g = (f'<g transform="translate({x} {y}) rotate({ang})"><path d="M-90 20 Q-90 -40 -30 -40 L40 -30 Q90 -20 95 20 Z" fill="#2b2b2b" stroke="{INK}" stroke-width="7"/>'
         f'<rect x="-95" y="18" width="195" height="16" rx="6" fill="#d9d9d9" stroke="{INK}" stroke-width="5"/>')
    if crack: g += f'<path d="M0 -36 L-12 -10 L8 0 L-6 24" fill="none" stroke="#ffd166" stroke-width="7"/>'
    return g + '</g>'

def lawnchair(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-80" y="-120" width="160" height="120" rx="10" fill="#4cc9a0" stroke="{INK}" stroke-width="6"/>'
            f'<line x1="-80" y1="-90" x2="80" y2="-90" stroke="#fff" stroke-width="8"/><line x1="-80" y1="-50" x2="80" y2="-50" stroke="#fff" stroke-width="8"/>'
            f'<line x1="-70" y1="0" x2="-90" y2="70" stroke="{INK}" stroke-width="8"/><line x1="70" y1="0" x2="90" y2="70" stroke="{INK}" stroke-width="8"/></g>')

specs = []
# ---------------- Jess D9 (dance lessons with Walter, 81; then: the bridal party dance = maid of honor + best man)
JD = {"hair_style": "bun_bangs", "top": "hoodie", "top_color": "#e78fb3", "top_dark": "#c56f93", "makeup": 1, "phone": False, "bags": False}
def jd(**k):
    d = dict(JD); d.update(k); return d
specs += [
    {"out": f"{A}/jess_d09_hook.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="shock", brow_tilt=14, sweat=True),
     "extra": shoe(560, 1310, -8, crack=True) + sign(560, 1170, ["WALTER'S SHOE:", "BROKEN"], bg="#fff8e7", fg="#c0504d", size=40, angle=-4)
              + burst(820, 1000, "STEP #14", r=110, size=32)},
    {"out": f"{A}/jess_d09_chat.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="flat", brow_tilt=-6, gaze=1),
     "extra": phone(560, 1210, ["chloe sent the", "schedule", "", "bridal party dance:", "u and me"], title="RYAN", w=340, h=360, size=30, angle=-4)},
    {"out": f"{A}/jess_d09_steps.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="sad", brow_tilt=16, sweat=True),
     "extra": props.footprints(540, 1270, 0.8) + chip(540, 1130, "STEPPED ON: 14", bg="#e5484d", fg="#fff", size=40, angle=-3)},
    {"out": f"{A}/jess_d09_dip.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="shock", brow_tilt=12, gaze=-1),
     "extra": sign(560, 1170, ["THE DIP:", "*CLICK*  *CLICK*"], bg="#fff8e7", fg="#c0504d", size=44, angle=4)
              + chip(560, 1300, "BOTH BACKS", bg="#1f1b2d", fg="#ffd166", size=36, angle=-3)},
    {"out": f"{A}/jess_d09_grandma.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="flat", brow_tilt=8, gaze=1),
     "extra": lawnchair(250, 1300) + sign(600, 1180, ["GRANDMA:", "\"COUNT OUT LOUD,", "JESSICA\""], bg="#fff8e7", fg="#c0504d", size=34, angle=-3)},
    {"out": f"{A}/jess_d09_box.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="smile", brow_tilt=-10, makeup=2),
     "extra": sign(560, 1170, ["ONE CLEAN", "BOX STEP"], bg="#ffd166", fg=INK, size=48, angle=-3)
              + chip(560, 1290, "WALTER: \"NOW THE YOUNG MAN\"", bg="#2a9d8f", fg="#fff", size=28, angle=3)},
    {"out": f"{A}/jess_d09_sienna.jpg", "who": "jess", "scene": "dining", "look": jd(mouth="shock", brow_tilt=12, makeup=2, gaze=-1),
     "extra": phone(560, 1210, ["ryan asked ME", "to teach HIM", "", "he has two", "left feet lol"], title="SIENNA", w=340, h=360, size=30, angle=5, title_bg="#e05a8c")},
]
# ---------------- Theo D13 (3D base + overlays; theo_haircut.jpg = the trimmed version, made with /tmp trim warp)
TC = f"{A}/theo_teeth_clean.jpg"; TH = f"{A}/theo_haircut.jpg"
STRIPE = '<path d="M488 250 Q525 360 552 455" fill="none" stroke="#d8a07e" stroke-width="46" stroke-linecap="round" opacity=".93"/><path d="M488 250 Q525 360 552 455" fill="none" stroke="#c48a6a" stroke-width="10" stroke-linecap="round" opacity=".5"/>'
def cape():
    return (f'<path d="M180 1120 Q540 980 900 1120 L1000 1920 L80 1920 Z" fill="#1f2a44" stroke="{INK}" stroke-width="8" opacity=".95"/>'
            f'<path d="M420 1050 Q540 1090 660 1050" fill="none" stroke="#fff" stroke-width="10"/>')
def clippers(x, y, ang=-20):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-40" y="-120" width="80" height="220" rx="30" fill="#c0c4cc" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-46" y="-140" width="92" height="30" rx="6" fill="#555" stroke="{INK}" stroke-width="6"/></g>')
theo = [
    {"base": TC, "out": f"{A}/theo_d13_hook.jpg", "svg": STRIPE + sign(540, 1220, ["THE BARBER", "SNEEZED"], bg="#fff8e7", fg="#c0504d", size=50, angle=-4)
     + chip(540, 1400, "RACING STRIPE", bg="#d62828", fg="#fff", size=44, angle=4)},
    {"base": TC, "out": f"{A}/theo_d13_chat.jpg", "svg": STRIPE + phone(540, 1210, ["my mom says u", "booked a barber", "", "for the suit", "person??"], title="MAYA", w=360, h=380, size=32, angle=-4)},
    {"base": TC, "out": f"{A}/theo_d13_cheap.jpg", "svg": cape() + clippers(820, 760) + sign(540, 1250, ["$8 CUTS", "NO REFUNDS"], bg="#fff8e7", fg="#c0504d", size=50, angle=3)},
    {"base": TC, "out": f"{A}/theo_d13_hat.jpg", "svg": STRIPE + '<path d="M250 360 Q540 60 830 360 Z" fill="#c0504d" stroke="#1f1b2d" stroke-width="8"/><rect x="230" y="340" width="620" height="60" rx="20" fill="#a83c3a" stroke="#1f1b2d" stroke-width="8"/>'
     + sign(540, 1230, ["MAYA'S MOM:", "\"HATS OFF AT", "THE PARTY, HONEY\""], bg="#fff8e7", fg="#c0504d", size=40, angle=-3)},
    {"base": TC, "out": f"{A}/theo_d13_jake.jpg", "svg": STRIPE + cape() + sign(540, 1240, ["ONLY OPEN CHAIR:", "NEXT TO JAKE"], bg="#fff8e7", fg="#c0504d", size=44, angle=4)},
    {"base": TH, "out": f"{A}/theo_d13_fade.jpg", "svg": cape() + sign(540, 1240, ["REAL BARBER.", "REAL FADE."], bg="#ffd166", fg=INK, size=52, angle=-3)},
    {"base": TH, "out": f"{A}/theo_d13_maya.jpg", "svg": phone(540, 1220, ["jake says u got", "a haircut for", "someone", "", "is it me"], title="MAYA", w=360, h=400, size=32, angle=4)},
]
# ---------------- Danny D8-9 (Tara coaches; rematch at the old high school gym; 52 vs 100)
specs += [
    {"out": f"{A}/danny_d08_hook.jpg", "who": "danny", "scene": "gym", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": sign(330, 1250, ["DANNY: 52", "BROCK: 100"], bg="#fff8e7", fg="#c0504d", size=48, angle=-4)
              + chip(760, 1340, "ONE ARM", bg="#e5484d", fg="#fff", size=42, angle=5)},
    {"out": f"{A}/danny_d08_brock.jpg", "who": "danny", "scene": "gym", "look": {"mouth": "sad", "brow_tilt": 14, "gaze": 1},
     "extra": phone(560, 1250, ["52?", "", "tab's double now", "$2,280 ceo"], title="BROCK", w=330, h=340, size=34, angle=-5, title_bg="#e5484d")},
    {"out": f"{A}/danny_d08_coach.jpg", "who": "danny", "scene": "danny_bedroom", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": sign(540, 1250, ["COACH TARA", "RULE 1: NO COCOA"], bg="#fff8e7", fg="#c0504d", size=44, angle=-3)},
    {"out": f"{A}/danny_d08_chamber.jpg", "who": "danny", "scene": "danny_bedroom", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True},
     "extra": sign(540, 1250, ["THE CHAMBER:", "HER GARAGE, 90°F"], bg="#fff8e7", fg="#c0504d", size=44, angle=4)
              + chip(540, 1410, "IDEA: @h.nguy3n07", bg="#1f1b2d", fg="#ffd166", size=36, angle=-3)},
    {"out": f"{A}/danny_d08_mat.jpg", "who": "danny", "scene": "gym", "look": {"mouth": "sad", "brow_tilt": 18, "sweat": True},
     "extra": sign(540, 1260, ["PUSH-UP 52:", "FACE, MEET MAT"], bg="#fff8e7", fg="#c0504d", size=44, angle=-3)},
    {"out": f"{A}/danny_d08_wallet.jpg", "who": "danny", "scene": "gym", "look": {"mouth": "flat", "brow_tilt": 10},
     "extra": sign(540, 1250, ["OWES: $2,280", "HAS: $101"], bg="#fff8e7", fg="#c0504d", size=48, angle=4)},
    {"out": f"{A}/danny_d08_tara.jpg", "who": "danny", "scene": "gym", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": 1},
     "extra": phone(560, 1250, ["52 is a record", "in my garage", "", "dinner friday?", "NOT a business mtg"], title="TARA", w=350, h=370, size=30, angle=5, title_bg="#e05a8c")},
    {"out": f"{A}/danny_d08_coming.jpg", "who": "danny", "scene": "gym", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": -1},
     "extra": phone(560, 1250, ["she told me.", "friday.", "", "i'm coming."], title="BROCK", w=320, h=320, size=36, angle=-4, title_bg="#e5484d")},
]
# ---------------- Malik D13 (ask Jada to the tourney; left hand only; chem test tomorrow)
def note(x, y, lines, ang=-6):
    t = "".join(f'<text x="0" y="{-30 + i * 52}" font-family="Comic Sans MS, Inter" font-weight="700" font-size="40" text-anchor="middle" fill="#2b4fa3">{l}</text>' for i, l in enumerate(lines))
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-190" y="-90" width="380" height="200" fill="#fffbe6" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<line x1="-190" y1="{-60 + k * 40}" x2="190" y2="{-60 + k * 40}" stroke="#9cc3e6" stroke-width="3"/>' for k in range(5)) + t + '</g>')
def balls(x, y, n=5):
    return "".join(f'<circle cx="{x - (n - 1) * 45 + k * 90}" cy="{y}" r="40" fill="#e8772e" stroke="{INK}" stroke-width="6"/><path d="M{x - (n - 1) * 45 + k * 90 - 40} {y} L{x - (n - 1) * 45 + k * 90 + 40} {y}" stroke="{INK}" stroke-width="4"/>' for k in range(n))
specs += [
    {"out": f"{A}/malik_d13_hook.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": note(540, 1240, ["c0me 2 my", "t0urney??"]) + chip(540, 1420, "LEFT HAND ONLY", bg="#e5484d", fg="#fff", size=40, angle=4)},
    {"out": f"{A}/malik_d13_jada.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": phone(560, 1250, ["did u write", "this w ur foot", "", "come to ur", "TURKEY??"], title="JADA", w=340, h=360, size=32, angle=-5, title_bg="#e05a8c")},
    {"out": f"{A}/malik_d13_balls.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "sad", "brow_tilt": 14, "sweat": True},
     "extra": balls(540, 1330, 5) + sign(540, 1170, ["\"COME TO MY T\"", "(OUT OF BALLS)"], bg="#fff8e7", fg="#c0504d", size=40, angle=-3)},
    {"out": f"{A}/malik_d13_shh.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": -1},
     "extra": sign(540, 1250, ["LIBRARIAN:", "\"SHHHHHH\""], bg="#fff8e7", fg="#c0504d", size=50, angle=4)},
    {"out": f"{A}/malik_d13_yes.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "grin", "brow_tilt": -12},
     "extra": phone(560, 1250, ["okay.", "front row.", "", "ace ur test", "first"], title="JADA", w=320, h=340, size=36, angle=4, title_bg="#e05a8c")},
    {"out": f"{A}/malik_d13_dez.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": 1},
     "extra": phone(560, 1250, ["DEZ:", "saved u a seat", "on OUR side"], title="JADA'S PHONE", w=330, h=320, size=34, angle=-4, title_bg="#e5484d")},
]
# ---------------- Rosie D12 (classic ramen for real)
def bowl(x, y, s=1.0, mud=False, egg=None):
    broth = "#a58a5a" if mud else "#c9894a"
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -30 L170 -30 Q160 120 0 140 Q-160 120 -170 -30 Z" fill="#f7f4ee" stroke="{INK}" stroke-width="8"/>'
         f'<ellipse cx="0" cy="-30" rx="170" ry="40" fill="{broth}" stroke="{INK}" stroke-width="7"/>'
         + "".join(f'<path d="M{-110 + k * 40} -40 q15 -15 30 0 t30 0" fill="none" stroke="#f2d27a" stroke-width="7"/>' for k in range(5)))
    if egg == "jammy":
        g += f'<ellipse cx="80" cy="-42" rx="42" ry="26" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="80" cy="-42" rx="20" ry="13" fill="#f4a300"/>'
    elif egg == "rubber":
        g += f'<ellipse cx="80" cy="-42" rx="42" ry="26" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="80" cy="-42" rx="20" ry="13" fill="#e8d36a" stroke="#7aa05a" stroke-width="4"/>'
    if not mud:
        g += f'<path d="M-60 -50 l12 -8 M-30 -48 l10 -10 M0 -52 l12 -6" stroke="#3a9d4f" stroke-width="8"/>'
    return g + '</g>'
specs += [
    {"out": f"{A}/rosie_d12_hook.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": bowl(540, 1330, 0.85, mud=True) + sign(540, 1160, ["NOODLES IN THE", "BROTH = MUD"], bg="#fff8e7", fg="#c0504d", size=40, angle=-4)},
    {"out": f"{A}/rosie_d12_julian.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smirk", "brow_tilt": -12, "gaze": 1},
     "extra": phone(560, 1250, ["milo says the", "ramen is fake", "", "so why does ur", "kitchen smell", "like ramen"], title="JULIAN", w=340, h=400, size=30, angle=-5, title_bg="#4a6cf7")},
    {"out": f"{A}/rosie_d12_egg.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "sad", "brow_tilt": 14},
     "extra": bowl(540, 1330, 0.85, egg="rubber") + sign(540, 1160, ["EGG #1: 12 MIN", "= RUBBER BALL"], bg="#fff8e7", fg="#c0504d", size=40, angle=4)},
    {"out": f"{A}/rosie_d12_jammy.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": bowl(540, 1330, 0.85, egg="jammy") + sign(540, 1160, ["EGG #2: 6.5 MIN", "+ ICE BATH"], bg="#ffd166", fg=INK, size=40, angle=-3)},
    {"out": f"{A}/rosie_d12_marco.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": -1},
     "extra": bowl(540, 1340, 0.8, egg="jammy") + sign(540, 1160, ["MARCO:", "\"WHO TAUGHT YOU THIS?\""], bg="#fff8e7", fg="#c0504d", size=36, angle=4)},
    {"out": f"{A}/rosie_d12_door.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": 1},
     "extra": sign(540, 1180, ["BACK DOOR:", "JULIAN"], bg="#fff8e7", fg="#c0504d", size=52, angle=-3) + chip(540, 1330, "\"MILO. HOME. NOW.\"", bg="#4a6cf7", fg="#fff", size=40, angle=3)},
]
# ---------------- Wes D6 (tells Brooke why; Butt Goblin survives Sunday)
def cup(x, y, s=1.0, txt="B + W"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -90 L60 -90 L45 90 L-45 90 Z" fill="#ffe066" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-66" y="-108" width="132" height="24" rx="8" fill="#fff" stroke="{INK}" stroke-width="6"/><line x1="20" y1="-108" x2="40" y2="-170" stroke="#e5484d" stroke-width="10"/>'
            f'<text x="0" y="20" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="#c0504d">{txt}</text></g>')
specs += [
    {"out": f"{A}/wes_d06_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 14, "sweat": True},
     "extra": cup(330, 1230, 1.0) + sign(700, 1230, ["OUR FIRST", "DATE ORDER"], bg="#fff8e7", fg="#c0504d", size=40, angle=4)},
    {"out": f"{A}/wes_d06_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 8, "gaze": 1},
     "extra": phone(560, 1260, ["ok. playground.", "6pm.", "", "the truth this", "time"], title="BROOKE", w=340, h=360, size=32, angle=-5, title_bg="#e05a8c")},
    {"out": f"{A}/wes_d06_can.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 6},
     "extra": sign(540, 1260, ["REHEARSAL #9:", "THE TRASH CAN"], bg="#fff8e7", fg="#c0504d", size=44, angle=-3)},
    {"out": f"{A}/wes_d06_light.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 16},
     "extra": sign(540, 1250, ["RED LIGHT.", "HER. HIS TRUCK.", "THE CUP."], bg="#fff8e7", fg="#c0504d", size=42, angle=4)},
    {"out": f"{A}/wes_d06_told.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 12, "gaze": -1},
     "extra": phone(560, 1260, ["u threw OUR", "cup", "at my", "boyfriend??"], title="BROOKE", w=330, h=340, size=34, angle=4, title_bg="#e05a8c")},
    {"out": f"{A}/wes_d06_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True},
     "extra": phone(560, 1260, ["WES.", "IS SHE CRYING", "OR LAUGHING.", "WHICH ONE."], title="RANGER COLE", w=340, h=360, size=32, angle=-4, title_bg="#2f6b3a")},
    {"out": f"{A}/wes_d06_goblin.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True, "gaze": 1},
     "extra": sign(540, 1240, ["BUTT GOBLIN:", "SURVIVED (0 HITS)"], bg="#1f1b2d", fg="#8fe36b", size=42, angle=-3)
              + chip(540, 1400, "NEXT: WRAPPER WRAITH", bg="#e5484d", fg="#fff", size=38, angle=3)},
]
if ONLY:
    specs = [s for s in specs if ONLY in s["out"]]; theo = [t for t in theo if ONLY in t["out"]]
props.render_many(specs)
if theo: props.overlay_many(theo)
outs = [s["out"] for s in specs] + [t["out"] for t in theo]
props.strip(outs, "/tmp/claude-0/looks_1129pm.jpg", w=140)
print("ok", len(outs))
