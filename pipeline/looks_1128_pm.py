"""Nov 28 evening main run: looks for Jess D7-8 (full glam by Sienna), Theo D11-12 (the brow, for real),
Danny D7 (side hustle), Malik D11-12 (study with Jada), Rosie D11 (confront the dishwasher), Wes D4-5 (Brooke helps).
Run: python3 -I pipeline/looks_1128_pm.py [filter]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
A = os.path.join(HERE, "assets")
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

JL = {"hair_style": "long_waves", "top": "dress", "top_color": "#8a2846", "top_dark": "#6a1d35", "earrings": True,
      "makeup": 1, "phone": False, "bags": False}
def jl(**k):
    d = dict(JL); d.update(k); return d

def lash_wink(x, y):
    # one eye glued shut: skin lid over the eye + a thick lash strip
    return (f'<ellipse cx="{x}" cy="{y}" rx="50" ry="52" fill="#f0c4a0"/>' + f'<path d="M{x - 70} {y} Q{x} {y + 30} {x + 70} {y}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
            + ''.join(f'<line x1="{x - 60 + k * 20}" y1="{y + 10}" x2="{x - 70 + k * 22}" y2="{y + 50}" stroke="{INK}" stroke-width="6"/>' for k in range(7)))
def contour(x, y):
    return (f'<path d="M{x - 150} {y} q10 60 50 100" fill="none" stroke="#6b3b22" stroke-width="34" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M{x + 150} {y} q-10 60 -50 100" fill="none" stroke="#6b3b22" stroke-width="34" stroke-linecap="round" opacity=".8"/>')

specs = []
# ---------------- Jess D7-8 (full glam; the only glam artist free is Sienna, Ryan's girlfriend)
specs += [
    {"out": f"{A}/jess_d07_hook.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=14, sweat=True),
     "extra": phone(560, 1200, ["Glam trial booked!", "Artist: SIENNA", "", "(ryan's gf)"], title="BOOKING", w=340, h=330, size=32, angle=-4, title_bg="#e05a8c")
              + burst(830, 960, "OH NO", r=115, size=40)},
    {"out": f"{A}/jess_d07_ha.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="flat", brow_tilt=-6, gaze=1),
     "extra": phone(560, 1200, ["sienna says", "ur her 2pm", "be nice", "", "you: ha"], title="RYAN", w=320, h=340, size=32, angle=-4)},
    {"out": f"{A}/jess_d07_lash.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="sad", brow_tilt=16),
     "extra": lash_wink(458, 892) + sign(560, 1130, ["LASH GLUE:", "LEFT EYE SHUT"], bg="#fff8e7", fg="#c0504d", size=44, angle=-4)
              + burst(830, 960, "WINK MODE", r=115, size=30)},
    {"out": f"{A}/jess_d07_contour.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="flat", brow_tilt=10, tired=0.3),
     "extra": contour(540, 905) + sign(560, 1130, ["CONTOUR:", "\"a referee\" - MOM"], bg="#fff8e7", fg="#c0504d", size=40, angle=4)},
    {"out": f"{A}/jess_d07_glow.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="smile", brow_tilt=-10, makeup=2),
     "extra": sign(560, 1130, ["DAY 8: THE REDO", "...she looks GOOD"], bg="#ffd166", fg=INK, size=40, angle=-3)},
    {"out": f"{A}/jess_d07_sienna.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=12, makeup=2, gaze=-1),
     "extra": phone(560, 1200, ["honestly?", "ryan never", "shuts up", "about you"], title="SIENNA", w=320, h=340, size=34, angle=5, title_bg="#e05a8c")},
]
# ---------------- Theo D11-12 (3D base, PIL/SVG overlays): Sharpie brow -> pro tint -> both brows (theo_teeth_clean)
TB = f"{A}/theo_b1128_base.jpg"
TC = f"{A}/theo_teeth_clean.jpg"
GREY = '<path d="M548 628 Q640 528 742 598" fill="none" stroke="#7d8590" stroke-width="44" stroke-linecap="round" opacity=".85"/>'
ORANGE = '<path d="M548 628 Q640 528 742 598" fill="none" stroke="#d9772b" stroke-width="30" stroke-linecap="round"/>'
theo = [
    {"base": TB, "out": f"{A}/theo_d11_hook.jpg",
     "svg": GREY + sign(540, 1220, ["SHARPIE BROW", "+ SCRUBBING", "= STORM CLOUD"], bg="#fff8e7", fg="#c0504d", size=44, angle=-4)},
    {"base": TB, "out": f"{A}/theo_d11_chat.jpg",
     "svg": phone(540, 1210, ["so who is the", "suit for", "", "also what is", "ur eyebrow"], title="MAYA", w=360, h=380, size=34, angle=-4)},
    {"base": TB, "out": f"{A}/theo_d11_orange.jpg",
     "svg": ORANGE + sign(540, 1220, ["MOM'S PENCIL:", "\"AUTUMN BLAZE\""], bg="#fff8e7", fg="#c0504d", size=44, angle=4)},
    {"base": TB, "out": f"{A}/theo_d11_serum.jpg",
     "svg": sign(540, 1200, ["BROW SERUM", "RESULTS IN:", "6 WEEKS"], bg="#fff8e7", fg="#c0504d", size=46, angle=-3)
            + chip(540, 1400, "PARTY IN 18 DAYS", bg="#d62828", fg="#fff", size=42, angle=4)},
    {"base": TC, "out": f"{A}/theo_d11_fixed.jpg",
     "svg": sign(540, 1220, ["DAY 12: PRO TINT", "BOTH BROWS. REAL."], bg="#ffd166", fg=INK, size=42, angle=-3)},
    {"base": TC, "out": f"{A}/theo_d11_maya.jpg",
     "svg": phone(540, 1210, ["wait.", "theo??", "ur brows", "", "ok who is the", "suit FOR"], title="MAYA (2 chairs over)", w=380, h=420, size=32, angle=4)},
]
# ---------------- Danny D7 (side hustle for the $1,140 bar tab)
def cocoa(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -70 L60 -70 L48 80 L-48 80 Z" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-60" y="-90" width="120" height="26" rx="8" fill="#7a4a2b" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-20 -110 q10 -30 0 -50 M20 -110 q10 -30 0 -50" fill="none" stroke="#9aa0a6" stroke-width="6"/></g>')
specs += [
    {"out": f"{A}/danny_d07_hook.jpg", "who": "danny", "scene": "danny_bedroom", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": sign(330, 1250, ["BAR TAB: $1,140", "DANNY: $11"], bg="#fff8e7", fg="#c0504d", size=42, angle=-4)
              + chip(760, 1340, "SIDE HUSTLE", bg="#e5484d", fg="#fff", size=40, angle=5)},
    {"out": f"{A}/danny_d07_dogs.jpg", "who": "danny", "scene": "race", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": 1},
     "extra": sign(360, 1260, ["DOG WALKING:", "6 DOGS. 1 DANNY."], bg="#fff8e7", fg="#c0504d", size=40, angle=-4)
              + burst(780, 1070, "FOUNTAIN", r=120, size=34)},
    {"out": f"{A}/danny_d07_brock.jpg", "who": "danny", "scene": "store", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": phone(560, 1250, ["heard u sell", "cocoa now", "", "see u tomorrow.", "100."], title="BROCK", w=340, h=360, size=32, angle=-5, title_bg="#e5484d")},
    {"out": f"{A}/danny_d07_cocoa.jpg", "who": "danny", "scene": "store", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": cocoa(330, 1260, 1.1) + sign(690, 1250, ["COCOA $3", "CEO-MADE"], bg="#ffd166", fg=INK, size=40, angle=4)},
    {"out": f"{A}/danny_d07_review.jpg", "who": "danny", "scene": "store", "look": {"mouth": "sad", "brow_tilt": 14},
     "extra": phone(560, 1250, ["★☆☆☆☆  Brock", "\"Hot. Rude.", "Would come back.\""], title="REVIEWS", w=360, h=320, size=32, angle=-4, title_bg="#e5484d")},
    {"out": f"{A}/danny_d07_tara.jpg", "who": "danny", "scene": "store", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": 1},
     "extra": phone(560, 1250, ["30 cocoas for", "my run club", "", "is this a date", "or a business"], title="TARA", w=340, h=360, size=32, angle=5, title_bg="#e05a8c")},
]
# ---------------- Malik D11-12 (study with Jada; chem test Monday; tourney Dec 4 vs Dez)
def flashcards(x, y):
    g = ""
    for k, (dx, ang, t) in enumerate(((-120, -10, "2H2 + O2"), (0, 4, "-> 2H2O"), (120, 12, "MOLE?"))):
        g += (f'<g transform="translate({x + dx} {y}) rotate({ang})"><rect x="-90" y="-60" width="180" height="120" rx="10" fill="#fff8e7" stroke="{INK}" stroke-width="6"/>'
              f'<text x="0" y="12" font-family="Inter" font-weight="900" font-size="30" text-anchor="middle" fill="{INK}">{t}</text></g>')
    return g
specs += [
    {"out": f"{A}/malik_d11_hook.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": sign(330, 1250, ["STUDY DATE", "W/ HIS EX"], bg="#fff8e7", fg="#c0504d", size=46, angle=-4)
              + chip(760, 1340, "TEST: MONDAY", bg="#e5484d", fg="#fff", size=40, angle=5)},
    {"out": f"{A}/malik_d11_jada.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "flat", "gaze": 1, "brow_tilt": -4},
     "extra": phone(560, 1250, ["library. 2pm.", "bring ur notes", "", "and ur LEFT hand", "lol"], title="JADA", w=340, h=360, size=32, angle=-5, title_bg="#e05a8c")},
    {"out": f"{A}/malik_d11_left.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "sad", "brow_tilt": 14, "sweat": True},
     "extra": sign(540, 1260, ["LEFT-HAND NOTES:", "\"m0l3 = ???\""], bg="#fff8e7", fg="#c0504d", size=42, angle=4)},
    {"out": f"{A}/malik_d11_tyler.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 14, "gaze": -1},
     "extra": phone(560, 1250, ["is this a DATE", "", "i'm at table 3", "watching"], title="TYLER", w=320, h=330, size=34, angle=5)},
    {"out": f"{A}/malik_d11_cards.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": flashcards(540, 1250) + chip(540, 1420, "5 OUT OF 5", bg="#2a9d8f", fg="#fff", size=44, angle=-3)},
    {"out": f"{A}/malik_d11_dez.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": 1},
     "extra": phone(560, 1250, ["DEZ:", "u studying", "with HIM??"], title="JADA'S PHONE", w=330, h=320, size=36, angle=-4, title_bg="#e5484d")},
]
# ---------------- Rosie D11 (confront the dishwasher: Milo, Julian's little brother)
def grilled_cheese(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 -90 L120 -90 L120 60 L-120 60 Z" fill="#e9a14b" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-120 60 L120 60 L120 90 L-120 90 Z" fill="#f2c14e" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-90 90 q10 30 0 50 M40 90 q10 26 0 40" fill="none" stroke="#f2c14e" stroke-width="16" stroke-linecap="round"/></g>')
specs += [
    {"out": f"{A}/rosie_d11_hook.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "flat", "brow_tilt": -16, "gaze": 1},
     "extra": sign(330, 1250, ["THE LEAK:", "THE DISHWASHER"], bg="#fff8e7", fg="#c0504d", size=44, angle=-4)
              + chip(760, 1340, "HE'S 16", bg="#e5484d", fg="#fff", size=42, angle=5)},
    {"out": f"{A}/rosie_d11_julian.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 12},
     "extra": phone(560, 1250, ["heard ur", "\"confronting\"", "my brother", "", "be nice. he's 16"], title="JULIAN", w=340, h=360, size=32, angle=-5, title_bg="#4a6cf7")},
    {"out": f"{A}/rosie_d11_cry.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "sad", "brow_tilt": 14},
     "extra": sign(540, 1260, ["MILO: *sobbing*", "ROSIE: I said HI"], bg="#fff8e7", fg="#c0504d", size=42, angle=4)},
    {"out": f"{A}/rosie_d11_five.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": sign(540, 1260, ["JULIAN PAYS:", "$5 PER TIP"], bg="#fff8e7", fg="#c0504d", size=46, angle=-3)},
    {"out": f"{A}/rosie_d11_cheese.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smirk", "brow_tilt": -12, "gaze": 1},
     "extra": grilled_cheese(480, 1170, 0.8) + chip(640, 1330, "COUNTER-OFFER", bg="#2a9d8f", fg="#fff", size=38, angle=5)},
    {"out": f"{A}/rosie_d11_ramen.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": phone(560, 1250, ["RAMEN??", "she's making", "RAMEN??", "", "milo answer me"], title="JULIAN", w=340, h=360, size=32, angle=5, title_bg="#4a6cf7")},
]
# ---------------- Wes D4-5 (Brooke helps; Cole's ALL CAPS)
def pond(x, y):
    return (f'<g><ellipse cx="{x}" cy="{y}" rx="230" ry="70" fill="#5aa9e6" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M{x - 150} {y - 10} q30 -20 60 0 M{x + 40} {y + 10} q30 -20 60 0" fill="none" stroke="#fff" stroke-width="6"/></g>')
specs += [
    {"out": f"{A}/wes_d04_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": sign(330, 1250, ["BROOKE: 40 PIECES", "WES: 1 (A HAT)"], bg="#fff8e7", fg="#c0504d", size=40, angle=-4)
              + chip(760, 1340, "10 MINUTES", bg="#1f1b2d", fg="#ffd166", size=40, angle=5)},
    {"out": f"{A}/wes_d04_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 8, "gaze": 1},
     "extra": phone(560, 1260, ["WES.", "WHY IS SHE", "LAUGHING.", "STOP BEING", "FUNNY."], title="RANGER COLE", w=340, h=380, size=32, angle=-5, title_bg="#2f6b3a")},
    {"out": f"{A}/wes_d04_pond.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 16, "sweat": True},
     "extra": pond(540, 1300) + burst(800, 1070, "SPLASH", r=115, size=40)},
    {"out": f"{A}/wes_d04_clean.jpg", "who": "wes", "scene": "street", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": sign(540, 1260, ["PLAYGROUND:", "SPOTLESS"], bg="#ffd166", fg=INK, size=48, angle=-3)},
    {"out": f"{A}/wes_d04_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "gaze": -1},
     "extra": phone(560, 1260, ["same time", "tomorrow?", "", "also why DID", "u throw the cup"], title="BROOKE", w=340, h=380, size=32, angle=5, title_bg="#e05a8c")},
]
if ONLY:
    specs = [s for s in specs if ONLY in s["out"]]; theo = [t for t in theo if ONLY in t["out"]]
props.render_many(specs)
if theo: props.overlay_many(theo)
outs = [s["out"] for s in specs] + [t["out"] for t in theo]
props.strip(outs, "/tmp/claude-0/looks_1128pm.jpg", w=140)
print("ok", len(outs))
