"""Nov 30 (Mon) morning extras: looks for Jess (the bridal dance has a LIFT), Theo (Mom padlocked the suit: code = his
finals grade), Danny (Tara booked a $90 steakhouse; he has $101), Wes (the Wrapper Wraith wore his vest).
Run: python3 -I pipeline/looks_1130_am.py [filter]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
A = os.path.join(HERE, "assets")
ONLY = sys.argv[1] if len(sys.argv) > 1 else None

def mop(x, y, ang=-12):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><line x1="0" y1="-300" x2="0" y2="120" stroke="#a0673f" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-70 110 Q0 90 70 110 L90 230 Q0 250 -90 230 Z" fill="#e9e3d3" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<line x1="{k}" y1="120" x2="{k * 1.25}" y2="235" stroke="{INK}" stroke-width="4"/>' for k in (-50, -25, 0, 25, 50)) + '</g>')
def folded_chair(x, y, ang=-20, sc=1.0):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({sc})"><rect x="-110" y="-30" width="220" height="50" rx="10" fill="#4cc9a0" stroke="{INK}" stroke-width="6"/>'
            f'<line x1="-100" y1="-5" x2="100" y2="-5" stroke="#fff" stroke-width="7"/>'
            f'<line x1="-90" y1="20" x2="90" y2="-60" stroke="{INK}" stroke-width="8"/><line x1="-90" y1="-60" x2="90" y2="20" stroke="{INK}" stroke-width="8"/></g>')

specs = []
# ---------------- Jess (T6 seamless loop test): Monday 7 AM, Chloe added a LIFT to the bridal party dance
JL = {"hair_style": "long_waves", "top": "hoodie", "top_color": "#e78fb3", "top_dark": "#c96d93", "earrings": False,
      "makeup": 1, "phone": False, "bags": False}
def jl(**k):
    d = dict(JL); d.update(k); return d
specs += [
    {"out": f"{A}/jess_b1130_hook.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=16, tired=0.3),
     "extra": phone(560, 1150, ["bridal party dance:", "NEW PART", "", "ryan lifts jess", "(it's cute!!)"], title="CHLOE (BRIDE)", w=360, h=380, size=30, angle=-4, title_bg="#e05a8c")
              + burst(760, 960, "A LIFT?!", r=105, size=34)},
    {"out": f"{A}/jess_b1130_ha.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="flat", brow_tilt=-6, gaze=1),
     "extra": phone(560, 1150, ["chloe says", "there's a lift", "who lifts who", "asking for my back", "you: ha"], title="RYAN", w=340, h=400, size=30, angle=-4)},
    {"out": f"{A}/jess_b1130_mop.jpg", "who": "jess", "scene": "dining", "look": jl(mouth="shock", brow_tilt=14, sweat=True),
     "extra": mop(300, 1000, -18) + chip(560, 1120, "MOP 1, JESS 0", bg="#e5484d", fg="#fff", size=38, angle=4)},
    {"out": f"{A}/jess_b1130_chair.jpg", "who": "jess", "scene": "dining", "look": jl(mouth="sad", brow_tilt=16, gaze=-1),
     "extra": folded_chair(330, 1180, -20, 1.5) + sign(640, 1080, ["GRANDMA:", "\"I'M FINE.", "GET ME OUT.\""], bg="#fff8e7", fg="#c0504d", size=32, angle=4)},
    {"out": f"{A}/jess_b1130_walter.jpg", "who": "jess", "scene": "dining", "look": jl(mouth="shock", brow_tilt=12, gaze=1),
     "extra": sign(560, 1110, ["WALTER (81):", "\"I'LL DO IT.\"", "HIS BACK: \"NO.\""], bg="#fff8e7", fg="#7a4b8c", size=36, angle=-3)},
    {"out": f"{A}/jess_b1130_mom.jpg", "who": "jess", "scene": "dining", "look": jl(mouth="flat", brow_tilt=8, gaze=-1),
     "extra": phone(560, 1150, ["mom sent a video", "", "LOL x 42", "- the family chat"], title="FAMILY CHAT", w=340, h=330, size=32, angle=5, title_bg="#34c759")},
    {"out": f"{A}/jess_b1130_two.jpg", "who": "jess", "scene": "jess_bedroom", "look": jl(mouth="shock", brow_tilt=14, gaze=1),
     "extra": phone(380, 1150, ["brunch tmrw 11?", "i have tea"], title="SIENNA", w=270, h=280, size=30, angle=-7, title_bg="#e05a8c")
              + phone(700, 1160, ["practice tmrw 11?", "i have a mat"], title="RYAN", w=270, h=280, size=30, angle=6)
              + chip(540, 1330, "SAME. MINUTE.", bg="#1f1b2d", fg="#ffd166", size=40, angle=-3)},
]

# ---------------- Theo (3D, real fade = theo_haircut.jpg): Mom padlocked the suit, code = his finals grade
TH = f"{A}/theo_haircut.jpg"
def lockedbag(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 -200 L130 -200 L150 220 L-150 220 Z" fill="#2b2d42" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M0 -260 Q30 -260 30 -230 L0 -200" fill="none" stroke="#c9ccd5" stroke-width="10"/>'
            f'<rect x="-80" y="-150" width="160" height="60" rx="10" fill="#fff8e7" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="-108" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="{INK}">SUIT</text>'
            f'<path d="M-40 10 L-40 -30 Q0 -80 40 -30 L40 10" fill="none" stroke="#c9ccd5" stroke-width="16"/>'
            f'<rect x="-70" y="0" width="140" height="120" rx="16" fill="#ffd166" stroke="{INK}" stroke-width="7"/>'
            f'<text x="0" y="78" font-family="Inter" font-weight="900" font-size="40" text-anchor="middle" fill="{INK}">_ _ _ _</text></g>')
def keypad(x, y, txt, color="#e5484d", fs=64):
    return (f'<g transform="translate({x} {y})"><rect x="-200" y="-80" width="400" height="160" rx="20" fill="#1f1b2d" stroke="{INK}" stroke-width="7"/>'
            f'<text x="0" y="22" font-family="Inter" font-weight="900" font-size="{fs}" text-anchor="middle" fill="{color}">{txt}</text></g>')
theo = [
    {"base": TH, "out": f"{A}/theo_b1130_hook.jpg",
     "svg": lockedbag(330, 1330, 0.8) + sign(690, 1330, ["CODE =", "HIS FINALS", "GRADE"], bg="#fff8e7", fg="#c0504d", size=40, angle=4)},
    {"base": TH, "out": f"{A}/theo_b1130_maya.jpg",
     "svg": phone(540, 1350, ["my mom says ur", "mom LOCKED ur suit", "?? theo", "you: it's fine"], title="MAYA", w=380, h=360, size=32, angle=-4)},
    {"base": TH, "out": f"{A}/theo_b1130_c1.jpg",
     "svg": keypad(540, 1330, "0000") + chip(540, 1460, "BEEP. NO.", bg="#e5484d", fg="#fff", size=40, angle=-3)},
    {"base": TH, "out": f"{A}/theo_b1130_c2.jpg",
     "svg": keypad(540, 1330, "HIS BDAY", "#ffd166") + chip(540, 1460, "BEEP. NO.", bg="#e5484d", fg="#fff", size=40, angle=3)},
    {"base": TH, "out": f"{A}/theo_b1130_c3.jpg",
     "svg": keypad(400, 1330, "MAYA'S BDAY", "#7bd389", 50) + burst(690, 1170, "I KNEW IT", r=120, size=34)},
    {"base": TH, "out": f"{A}/theo_b1130_note.jpg",
     "svg": sign(540, 1340, ["MOM:", "FRIDAY.", "B OR NO SUIT."], bg="#fff8e7", fg="#c0504d", size=46, angle=-3)},
]

# ---------------- Danny (store = his cocoa stand): Tara booked a $90-a-plate steakhouse; he has $101 (owes Brock $2,280)
specs += [
    {"out": f"{A}/danny_b1130_hook.jpg", "who": "danny", "scene": "store", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": sign(540, 1330, ["STEAK: $90", "DANNY: $101", "OWES BROCK: $2,280"], bg="#fff8e7", fg="#c0504d", size=38, angle=-3)},
    {"out": f"{A}/danny_b1130_tara.jpg", "who": "danny", "scene": "store", "look": {"mouth": "grin", "brow_tilt": -6, "gaze": 1, "sweat": True},
     "extra": phone(540, 1340, ["booked it!!", "steakhouse on 5th", "ceos love steak", "right?", "you: love it"], title="TARA", w=340, h=360, size=30, angle=-5, title_bg="#e05a8c")},
    {"out": f"{A}/danny_b1130_bread.jpg", "who": "danny", "scene": "store", "look": {"mouth": "sad", "brow_tilt": 16, "sweat": True},
     "extra": sign(540, 1330, ["HER: STEAK", "HIM: TAP WATER", "BREAD: $9 (?!)"], bg="#fff8e7", fg="#c0504d", size=40, angle=4)},
    {"out": f"{A}/danny_b1130_cocoa.jpg", "who": "danny", "scene": "store", "look": {"mouth": "flat", "brow_tilt": -4, "tired": 0.5},
     "extra": chip(540, 1300, "+12 COCOAS = +$12", bg="#2f9e8f", fg="#fff", size=42, angle=-3)
              + chip(540, 1400, "BANK: $113", bg="#1f1b2d", fg="#ffd166", size=40, angle=3)},
    {"out": f"{A}/danny_b1130_mom.jpg", "who": "danny", "scene": "danny_bedroom", "look": {"mouth": "shock", "brow_tilt": 12, "gaze": -1},
     "extra": phone(540, 1340, ["a loan?", "for the CEO?", "", "lol. no."], title="MOM", w=320, h=330, size=36, angle=4, title_bg="#34c759")},
    {"out": f"{A}/danny_b1130_brock.jpg", "who": "danny", "scene": "store", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True, "gaze": 1},
     "extra": phone(540, 1340, ["booked the table", "next to urs", "", "ceo pays right?"], title="BROCK", w=340, h=340, size=32, angle=-4, title_bg="#e5484d")},
]

# ---------------- Wes (street = the park): the Wrapper Wraith (new boss, 2,200 HP) is wearing his hi-vis vest
def wraith(x, y, s=1.0, vest=True):
    g = (f'<g transform="translate({x} {y}) scale({s})">'
         f'<path d="M-110 160 Q-130 -40 -60 -150 Q0 -220 60 -150 Q130 -40 110 160 L80 120 L50 165 L15 120 L-20 165 L-55 120 L-85 165 Z" fill="#cfd8e3" stroke="{INK}" stroke-width="7"/>'
         + "".join(f'<rect x="{a}" y="{b}" width="70" height="36" rx="6" fill="{c}" stroke="{INK}" stroke-width="4" transform="rotate({r} {a + 35} {b + 18})"/>'
                   for a, b, c, r in ((-90, -60, "#e5484d", -12), (10, -90, "#ffd166", 10), (-40, 20, "#4a6cf7", 6), (30, 50, "#7bd389", -8)))
         + f'<circle cx="-30" cy="-120" r="14" fill="#8fe36b" stroke="{INK}" stroke-width="4"/><circle cx="30" cy="-120" r="14" fill="#8fe36b" stroke="{INK}" stroke-width="4"/>')
    if vest:
        g += (f'<path d="M-85 -40 L-30 -40 L-20 110 L-90 110 Z M85 -40 L30 -40 L20 110 L90 110 Z" fill="#ff8c1a" stroke="{INK}" stroke-width="6"/>'
              f'<line x1="-85" y1="40" x2="-22" y2="40" stroke="#e8f0f2" stroke-width="10"/><line x1="22" y1="40" x2="85" y2="40" stroke="#e8f0f2" stroke-width="10"/>')
    return g + '</g>'
specs += [
    {"out": f"{A}/wes_b1130_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "top": "tee", "top_color": "#9aa3ad", "top_dark": "#7d8796"},
     "extra": wraith(690, 1250, 0.85) + chip(380, 1330, "THAT'S MY VEST", bg="#e5484d", fg="#fff", size=38, angle=-4)},
    {"out": f"{A}/wes_b1130_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 8, "gaze": 1, "top": "tee", "top_color": "#9aa3ad", "top_dark": "#7d8796"},
     "extra": phone(540, 1330, ["WES.", "WHY IS A WRAPPER", "WEARING YOUR VEST.", "AND WHY IS IT", "DOING IT BETTER."], title="RANGER COLE", w=380, h=380, size=28, angle=-5, title_bg="#2f6b3a")},
    {"out": f"{A}/wes_b1130_one.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 16, "sweat": True, "top": "tee", "top_color": "#9aa3ad", "top_dark": "#7d8796"},
     "extra": sign(540, 1330, ["PICKED UP: 1", "BLEW BACK: 3"], bg="#fff8e7", fg="#c0504d", size=48, angle=-3)},
    {"out": f"{A}/wes_b1130_chase.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True, "top": "tee", "top_color": "#9aa3ad", "top_dark": "#7d8796"},
     "extra": wraith(700, 1200, 0.7) + chip(370, 1360, "RAN: 2 LAPS", bg="#1f1b2d", fg="#ffd166", size=40, angle=4)},
    {"out": f"{A}/wes_b1130_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "grin", "brow_tilt": -8, "gaze": -1, "top": "tee", "top_color": "#9aa3ad", "top_dark": "#7d8796"},
     "extra": phone(540, 1330, ["patrol tonight?", "i'll bring the", "flashlight", "(and ur vest)"], title="BROOKE", w=340, h=350, size=32, angle=4, title_bg="#e05a8c")},
    {"out": f"{A}/wes_b1130_truce.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": 1, "top": "tee", "top_color": "#9aa3ad", "top_dark": "#7d8796"},
     "extra": phone(400, 1330, ["WES.", "TRUCE TALK.", "MY OFFICE. 6PM."], title="RANGER COLE", w=290, h=300, size=30, angle=-6, title_bg="#2f6b3a")
              + chip(680, 1420, "WRAITH 2,200 HP", bg="#e5484d", fg="#fff", size=32, angle=5)},
]

if ONLY:
    specs = [s for s in specs if ONLY in s["out"]]; theo = [t for t in theo if ONLY in t["out"]]
props.render_many(specs)
if theo: props.overlay_many(theo)
outs = [s["out"] for s in specs] + [t["out"] for t in theo]
props.strip(outs, "/tmp/claude-0/looks_1130am.jpg", w=140)
