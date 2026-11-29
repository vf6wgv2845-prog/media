"""Nov 29 morning extras: looks for Jess (3 AM replay of Sienna's line), Theo (suit pickup: everyone asks who it's for),
Danny (rematch morning: push-ups + cocoa at once), Wes (the cup came back). Run: python3 -I pipeline/looks_1129_am.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
A = os.path.join(HERE, "assets")
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

# Jess at 3 AM: hoodie, hair down, last night's glam still on (makeup 1)
JL = {"hair_style": "long_waves", "top": "hoodie", "top_color": "#e78fb3", "top_dark": "#c96d93", "earrings": False,
      "makeup": 1, "phone": False, "bags": False}
def jl(**k):
    d = dict(JL); d.update(k); return d

def clock(x, y, t, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-55" width="240" height="110" rx="18" fill="#1f1b2d" stroke="{INK}" stroke-width="7"/>'
            f'<text x="0" y="24" font-family="Inter" font-weight="900" font-size="68" text-anchor="middle" fill="#ff5d73">{t}</text></g>')

specs = []
specs += [
    {"out": f"{A}/jess_b1129_hook.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=14, tired=0.6),
     "extra": sign(560, 1110, ["\"ryan never shuts", "up about you\"", "REPLAYS: 212"], bg="#fff8e7", fg="#c0504d", size=34, angle=-4)},
    {"out": f"{A}/jess_b1129_ha.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="flat", brow_tilt=-6, gaze=1, tired=0.5),
     "extra": phone(560, 1110, ["u up", "sienna showed me", "ur glam pic", "u looked", "you: ha"], title="RYAN  3:04 AM", w=330, h=360, size=30, angle=-4)},
    {"out": f"{A}/jess_b1129_mom.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="sad", brow_tilt=12, tired=0.5),
     "extra": phone(560, 1110, ["he means pretty.", "also it's 3am", "GO TO SLEEP"], title="MOM", w=330, h=320, size=32, angle=-5, title_bg="#34c759")},
    {"out": f"{A}/jess_b1129_tabs.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=16, gaze=1, tired=0.7),
     "extra": phone(560, 1110, ["\"u looked\" meaning", "\"u looked\" + dots", "ex said u looked", "...", "TABS: 40"], title="SEARCH", w=340, h=360, size=28, angle=4, title_bg="#4a6cf7")},
    {"out": f"{A}/jess_b1129_hover.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="flat", brow_tilt=10, tired=0.6),
     "extra": phone(560, 1110, ["what EXACTLY", "did he say", "", "[ SEND ]"], title="TO: SIENNA", w=330, h=330, size=32, angle=-4, title_bg="#e05a8c")
              + chip(730, 950, "1 HOUR", bg="#1f1b2d", fg="#ffd166", size=40, angle=6)},
    {"out": f"{A}/jess_b1129_walter.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=12, gaze=-1, tired=0.4),
     "extra": phone(560, 1110, ["lesson one: 10am", "wear flat shoes.", "bringing the", "blush tie. - W"], title="WALTER (81)", w=330, h=350, size=30, angle=5, title_bg="#2f9e8f")
              + clock(730, 960, "7:00", 0.8)},
    {"out": f"{A}/jess_b1129_brunch.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=14, gaze=1, tired=0.4),
     "extra": phone(370, 1110, ["brunch?", "i have tea"], title="SIENNA", w=260, h=280, size=32, angle=-7, title_bg="#e05a8c")
              + phone(730, 1120, ["u looked", "typing..."], title="RYAN", w=260, h=280, size=32, angle=6)},
]

# ---------------- Theo (3D base, both brows fixed): suit pickup Sunday
TC = f"{A}/theo_teeth_clean.jpg"
def suitbag(x, y, s=1.0, tag="THEO"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 -200 L130 -200 L150 220 L-150 220 Z" fill="#2b2d42" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M0 -260 Q30 -260 30 -230 L0 -200" fill="none" stroke="#c9ccd5" stroke-width="10"/>'
            f'<rect x="-80" y="-40" width="160" height="70" rx="10" fill="#fff8e7" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="10" font-family="Inter" font-weight="900" font-size="36" text-anchor="middle" fill="{INK}">{tag}</text></g>')
theo = [
    {"base": TC, "out": f"{A}/theo_b1129_hook.jpg",
     "svg": suitbag(330, 1230, 0.85) + sign(720, 1200, ["WHO IS IT FOR?", "ASKED: 4", "ANSWERED: 0"], bg="#fff8e7", fg="#c0504d", size=38, angle=4)},
    {"base": TC, "out": f"{A}/theo_b1129_tailor.jpg",
     "svg": sign(540, 1200, ["MAYA'S MOM (pins in mouth):", "\"mmf. who's it", "for, honey?\""], bg="#fff8e7", fg="#7a4b8c", size=40, angle=-3)
            + chip(540, 1390, "HEM: DONE", bg="#2f9e8f", fg="#fff", size=44, angle=3)},
    {"base": TC, "out": f"{A}/theo_b1129_jake.jpg",
     "svg": phone(540, 1210, ["nice suit champ", "who's it for", "", "(seen 9:12)"], title="JAKE", w=360, h=330, size=36, angle=-4, title_bg="#e5484d")},
    {"base": TC, "out": f"{A}/theo_b1129_mirror.jpg",
     "svg": sign(540, 1190, ["SUIT: 10/10", "BROWS: 10/10", "HAIR: DAY 1"], bg="#fff8e7", fg="#c0504d", size=50, angle=-3)},
    {"base": TC, "out": f"{A}/theo_b1129_shame.jpg",
     "svg": sign(540, 1200, ["TAILOR:", "\"nice suit.", "shame about the hair.\""], bg="#fff8e7", fg="#7a4b8c", size=42, angle=4)
            + burst(800, 1050, "OOF", r=100, size=50)},
    {"base": TC, "out": f"{A}/theo_b1129_maya.jpg",
     "svg": phone(540, 1210, ["my mom says", "ur suit is done", "so...?", "typing..."], title="MAYA", w=360, h=360, size=36, angle=4)},
]

# ---------------- Danny (store scene = his cocoa stand / kiosk): rematch day, h.nguy3n07's schedule
def cocoa(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -60 L50 -60 L40 70 L-40 70 Z" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-55" y="-75" width="110" height="20" rx="6" fill="#8d5a3b" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-15 -95 Q-5 -120 -15 -140 M15 -95 Q25 -120 15 -140" stroke="#9aa0a6" stroke-width="5" fill="none"/></g>')
specs += [
    {"out": f"{A}/danny_b1129_hook.jpg", "who": "danny", "scene": "store", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": sign(330, 1230, ["8 HRS PUSH-UPS", "8 HRS COCOA", "SAME 8 HRS"], bg="#fff8e7", fg="#c0504d", size=36, angle=-4)
              + cocoa(770, 1260, 1.1)},
    {"out": f"{A}/danny_b1129_brock.jpg", "who": "danny", "scene": "store", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": phone(560, 1230, ["noon.", "bring ur wallet", "ceo"], title="BROCK", w=320, h=320, size=38, angle=-5, title_bg="#e5484d")},
    {"out": f"{A}/danny_b1129_pour.jpg", "who": "danny", "scene": "store", "look": {"mouth": "sad", "brow_tilt": 16, "sweat": True},
     "extra": cocoa(420, 1250, 1.1) + burst(720, 1100, "SPLASH", r=120, size=40)
              + chip(560, 1420, "PUSH-UP 1, COCOA 1", bg="#e5484d", fg="#fff", size=34, angle=-3)},
    {"out": f"{A}/danny_b1129_review.jpg", "who": "danny", "scene": "store", "look": {"mouth": "shock", "brow_tilt": 12, "gaze": 1},
     "extra": phone(560, 1230, ["★☆☆☆☆", "Still hot. Still", "rude. See u at", "noon. - Brock"], title="REVIEWS", w=340, h=340, size=32, angle=4, title_bg="#ffb703")},
    {"out": f"{A}/danny_b1129_tara.jpg", "who": "danny", "scene": "store", "look": {"mouth": "grin", "brow_tilt": -8, "gaze": 1},
     "extra": phone(560, 1230, ["noon right?", "want a coach?", "(not for free)"], title="TARA", w=320, h=320, size=36, angle=-5, title_bg="#e05a8c")},
    {"out": f"{A}/danny_b1129_tally.jpg", "who": "danny", "scene": "store", "look": {"mouth": "flat", "brow_tilt": -4, "tired": 0.6, "sweat": True},
     "extra": sign(330, 1240, ["PUSH-UPS: 31", "COCOAS: 9", "BURNS: 1"], bg="#fff8e7", fg="#c0504d", size=40, angle=-3)
              + chip(760, 1330, "NOON", bg="#1f1b2d", fg="#ffd166", size=50, angle=5)},
]

# ---------------- Wes: the cup came back (street = the park)
def cup(x, y, s=1.0, alive=True, name="WES"):
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -110 L70 -110 L50 110 L-50 110 Z" fill="#f4efe6" stroke="{INK}" stroke-width="7"/>'
         f'<rect x="-80" y="-135" width="160" height="30" rx="8" fill="#ffd166" stroke="{INK}" stroke-width="6"/>'
         f'<line x1="20" y1="-135" x2="45" y2="-210" stroke="#e5484d" stroke-width="12" stroke-linecap="round"/>'
         f'<text x="0" y="70" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="#c0504d">{name}</text>')
    if alive:
        g += (f'<circle cx="-22" cy="-40" r="13" fill="#8fe36b" stroke="{INK}" stroke-width="4"/><circle cx="22" cy="-40" r="13" fill="#8fe36b" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M-20 0 Q0 15 20 0" fill="none" stroke="{INK}" stroke-width="6"/>'
              f'<line x1="-30" y1="110" x2="-40" y2="150" stroke="{INK}" stroke-width="8"/><line x1="30" y1="110" x2="40" y2="150" stroke="{INK}" stroke-width="8"/>')
    return g + '</g>'
def bin_(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 -100 L90 -100 L75 130 L-75 130 Z" fill="#2f6b3a" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-100" y="-125" width="200" height="30" rx="8" fill="#245a2f" stroke="{INK}" stroke-width="6"/>'
            f'<text x="0" y="20" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="#fff">TRASH</text></g>')
specs += [
    {"out": f"{A}/wes_b1129_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": cup(330, 1230, 1.0) + chip(730, 1320, "IT CAME BACK", bg="#e5484d", fg="#fff", size=40, angle=5)},
    {"out": f"{A}/wes_b1129_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 8, "gaze": 1},
     "extra": phone(560, 1250, ["WES.", "THERE'S A CUP", "AT MY DOOR.", "IT HAS YOUR NAME"], title="RANGER COLE", w=360, h=360, size=32, angle=-5, title_bg="#2f6b3a")},
    {"out": f"{A}/wes_b1129_bin.jpg", "who": "wes", "scene": "street", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": bin_(360, 1260, 0.9) + cup(700, 1250, 0.8) + chip(540, 1440, "CLIMBED OUT", bg="#e5484d", fg="#fff", size=40, angle=-3)},
    {"out": f"{A}/wes_b1129_pocket.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 16, "sweat": True},
     "extra": cup(700, 1230, 0.75) + sign(330, 1230, ["IN HIS HOODIE", "POCKET. IT", "WAS WAITING."], bg="#fff8e7", fg="#c0504d", size=34, angle=-4)},
    {"out": f"{A}/wes_b1129_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 12, "gaze": -1},
     "extra": phone(560, 1250, ["so?", "why did u", "throw the cup", "call me"], title="BROOKE", w=340, h=340, size=34, angle=4, title_bg="#e05a8c")
              + cup(820, 1080, 0.5)},
    {"out": f"{A}/wes_b1129_goblin.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1},
     "extra": phone(420, 1250, ["WES.", "MY OFFICE.", "NOON."], title="RANGER COLE", w=280, h=300, size=34, angle=-6, title_bg="#2f6b3a")
              + chip(740, 1330, "HORDE HP 2,700", bg="#e5484d", fg="#fff", size=36, angle=5)},
]

if ONLY:
    specs = [s for s in specs if ONLY in s["out"]]; theo = [t for t in theo if ONLY in t["out"]]
props.render_many(specs)
if theo: props.overlay_many(theo)
outs = [s["out"] for s in specs] + [t["out"] for t in theo]
props.strip(outs, "/tmp/claude-0/looks_1129am.jpg", w=140)
