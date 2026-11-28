"""Nov 28 midday extras: toon looks for Malik (left hand only), Rosie (the onion test), Wes (4 hours behind the trash can)
and Gus History #8 (the Pig War, 1859). Run: python3 -I pipeline/looks_1128_midday.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.join(HERE, "assets")

def bowl(x, y, s=1.0, spill=False):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M-130 -20 Q0 130 130 -20 Z" fill="#4a90d9" stroke="{INK}" stroke-width="7"/>'
    g += f'<ellipse cx="0" cy="-20" rx="130" ry="26" fill="#fff8e7" stroke="{INK}" stroke-width="6"/>'
    for k in range(-3, 4):
        g += f'<circle cx="{k * 30}" cy="{-24 + (k % 2) * 6}" r="11" fill="#f4a261" stroke="{INK}" stroke-width="3"/>'
    if spill:
        g += f'<path d="M-200 110 Q-60 80 80 115 Q200 140 260 105 L260 135 L-200 135 Z" fill="#fff8e7" stroke="{INK}" stroke-width="5"/>'
        for k in range(8):
            g += f'<circle cx="{-170 + k * 55}" cy="{112 + (k % 3) * 6}" r="11" fill="#f4a261" stroke="{INK}" stroke-width="3"/>'
    return g + '</g>'

def toothbrush(x, y, angle=-20):
    return (f'<g transform="translate({x} {y}) rotate({angle})"><rect x="-150" y="-14" width="260" height="28" rx="14" fill="#2a9d8f" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="90" y="-46" width="70" height="34" rx="6" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M95 -46 Q125 -80 160 -50" fill="#e9f5ff" stroke="{INK}" stroke-width="4"/></g>')

def ball(x, y, r=70):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#e07a2f" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M{x - r} {y} L{x + r} {y} M{x} {y - r} L{x} {y + r}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - r * 0.7} {y - r * 0.7} Q{x} {y} {x - r * 0.7} {y + r * 0.7} M{x + r * 0.7} {y - r * 0.7} Q{x} {y} {x + r * 0.7} {y + r * 0.7}" fill="none" stroke="{INK}" stroke-width="5"/></g>')

def onion(x, y, s=1.0, cut=False):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M0 -120 Q110 -60 100 30 Q90 110 0 120 Q-90 110 -100 30 Q-110 -60 0 -120 Z" fill="#c98bd1" stroke="{INK}" stroke-width="7"/>'
    g += f'<path d="M0 -120 Q40 -20 0 120 M0 -120 Q-40 -20 0 120" fill="none" stroke="{INK}" stroke-width="4" opacity=".6"/>'
    g += f'<path d="M-6 -120 L-14 -165 M6 -120 L14 -165" stroke="#7a9e4a" stroke-width="8" stroke-linecap="round"/>'
    g += f'<path d="M-30 120 L-36 140 M0 122 L0 145 M30 120 L36 140" stroke="#c8b08a" stroke-width="5"/>'
    if cut:
        g += f'<line x1="-120" y1="-10" x2="120" y2="-10" stroke="#fff" stroke-width="8"/>'
    return g + '</g>'

def knife(x, y, angle=-30, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({s})"><path d="M-40 -18 L170 -18 Q200 0 170 18 L-40 18 Z" fill="#dfe6ee" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-160" y="-20" width="125" height="40" rx="12" fill="#3d2b1f" stroke="{INK}" stroke-width="6"/></g>')

def tears(x, y):
    return ''.join(f'<path d="M{x + dx} {y + dy} q26 52 0 72 q-26 -20 0 -72 Z" fill="#7fc8f8" stroke="{INK}" stroke-width="3"/>'
                   for dx, dy in ((-160, 60), (-190, 160), (160, 70), (190, 170)))

def goggles(x, y):
    return (f'<g><rect x="{x - 200}" y="{y - 60}" width="400" height="120" rx="55" fill="#ff8fab" stroke="{INK}" stroke-width="8" opacity=".95"/>'
            f'<ellipse cx="{x - 90}" cy="{y}" rx="70" ry="42" fill="#bfe3f5" stroke="{INK}" stroke-width="6" opacity=".85"/>'
            f'<ellipse cx="{x + 90}" cy="{y}" rx="70" ry="42" fill="#bfe3f5" stroke="{INK}" stroke-width="6" opacity=".85"/></g>')

def trashcan(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M-110 -120 L110 -120 L90 160 L-90 160 Z" fill="#5f6b75" stroke="{INK}" stroke-width="7"/>'
    g += f'<rect x="-125" y="-150" width="250" height="40" rx="10" fill="#4b5560" stroke="{INK}" stroke-width="7"/>'
    g += '<g fill="#8fe36b" stroke="#1f1b2d" stroke-width="4"><circle cx="-40" cy="-30" r="24"/><circle cx="40" cy="-30" r="24"/></g>'
    g += '<g fill="#1f1b2d"><circle cx="-36" cy="-28" r="9"/><circle cx="44" cy="-28" r="9"/></g>'
    g += f'<path d="M-40 50 Q0 70 40 50" fill="none" stroke="{INK}" stroke-width="6"/>'
    return g + '</g>'

def car(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 0 L-160 -80 L120 -80 L180 0 L220 10 L220 70 L-220 70 L-220 10 Z" fill="#e76fa0" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-140 -70 L-110 -10 L20 -10 L20 -70 Z M40 -70 L40 -10 L150 -10 L110 -70 Z" fill="#bfe3f5" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="-120" cy="72" r="40" fill="#22222c" stroke="{INK}" stroke-width="6"/><circle cx="130" cy="72" r="40" fill="#22222c" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-60" y="-40" width="70" height="26" rx="6" fill="#ffd166" stroke="{INK}" stroke-width="4"/></g>')

def clock(x, y, text):
    return chip(x, y, text, bg="#1f1b2d", fg="#ffd166", size=46, angle=-3)

specs = []
# ---------------- Malik: left hand only, all day (dining = breakfast table, gym = park court)
specs += [
    {"out": f"{A}/malik_b1128_hook.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": props.table(1400) + bowl(560, 1300, 1.0, spill=True) + sign(290, 1180, ["LEFT HAND", "ONLY"], bg="#e5484d", fg="#fff", size=40, angle=-5)},
    {"out": f"{A}/malik_b1128_phone.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "flat", "gaze": 1, "brow_tilt": -4},
     "extra": props.table(1400) + bowl(320, 1320, 0.7) + phone(720, 1180, ["left hand only.", "all day.", "", "that includes", "ur phone."], title="COACH REYES", w=340, h=470, size=30, angle=-5, title_bg="#1f4fa3")},
    {"out": f"{A}/malik_b1128_teeth.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "sad", "brow_tilt": 14, "sweat": True},
     "extra": toothbrush(560, 1230, -25) + burst(830, 1040, "OW", r=100, size=60)},
    {"out": f"{A}/malik_b1128_layup.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": ball(760, 1180, 75) + chip(380, 1320, "LEFT HAND: 1", bg="#2a9d8f", fg="#fff", size=46, angle=-4)},
    {"out": f"{A}/malik_b1128_jada.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": phone(560, 1190, ["(to Tyler):", "ur going down", "", "SENT TO: JADA"], title="LEFT-HAND TEXT", w=380, h=450, size=32, angle=-4, title_bg="#e5484d")},
    {"out": f"{A}/malik_b1128_two.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "flat", "brow_tilt": 4, "gaze": -1},
     "extra": phone(360, 1200, ["excuse me??", "sunday still?"], title="JADA", w=280, h=320, size=32, angle=-8)
              + phone(720, 1200, ["film's still up"], title="DEZ", w=270, h=300, size=32, angle=7, title_bg="#e5484d")},
]
# ---------------- Rosie: Dee's onion test tomorrow at 6 AM (kitchen)
specs += [
    {"out": f"{A}/rosie_b1128_hook.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "sad", "brow_tilt": 14},
     "extra": onion(720, 1250, 0.9, cut=True) + tears(540, 700) + chip(330, 1320, "ONION #1", bg="#1f1b2d", fg="#ffd166", size=44, angle=-4)},
    {"out": f"{A}/rosie_b1128_phone.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 12},
     "extra": phone(700, 1180, ["tomorrow. 6am.", "dice an onion", "in front of me.", "", "no crying."], title="DEE", w=340, h=480, size=30, angle=-5, title_bg="#6c3d91")
              + onion(320, 1300, 0.6)},
    {"out": f"{A}/rosie_b1128_goggles.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "flat", "brow_tilt": -6},
     "extra": goggles(540, 760) + onion(720, 1260, 0.8) + chip(330, 1320, "ONION #2", bg="#1f1b2d", fg="#ffd166", size=44, angle=4)},
    {"out": f"{A}/rosie_b1128_knife.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smirk", "brow_tilt": -12, "gaze": 1},
     "extra": knife(640, 1220, -20, 1.1) + onion(380, 1300, 0.7, cut=True) + chip(560, 1060, "SHARP KNIFE. SLOW.", bg="#2a9d8f", fg="#fff", size=42, angle=-3)},
    {"out": f"{A}/rosie_b1128_julian.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": phone(720, 1180, ["dee's onion test?", "sharpen ur knife.", "", "good luck chef"], title="JULIAN", w=340, h=440, size=30, angle=-5)
              + sign(320, 1290, ["SHE TOLD", "NO ONE"], bg="#e5484d", fg="#fff", size=40, angle=4)},
    {"out": f"{A}/rosie_b1128_pit.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "flat", "brow_tilt": -16, "gaze": 1},
     "extra": sign(380, 1300, ["DISH PIT", "→"], bg="#2a9d8f", fg="#fff", size=44, angle=-4)
              + phone(740, 1300, ["JULIAN (big bro):", "she's practicing"], title="DISH PIT PHONE", w=330, h=280, size=26, angle=5, title_bg="#1f1b2d")},
]
# ---------------- Wes: 4 hours hiding (street)
specs += [
    {"out": f"{A}/wes_b1128m_hide.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 12, "sweat": True, "gaze": 1},
     "extra": trashcan(560, 1330, 1.25) + clock(540, 470, "1:00 PM")},
    {"out": f"{A}/wes_b1128m_car.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": car(560, 1280, 1.1) + clock(540, 470, "4 HOURS LATER")},
    {"out": f"{A}/wes_b1128m_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 10},
     "extra": trashcan(290, 1330, 0.6) + phone(700, 1180, ["WES.", "SHE'S BEEN IN", "THE CAR 4 HOURS.", "", "DECIDE."], title="RANGER COLE", w=340, h=470, size=30, angle=-5, title_bg="#2a9d8f")},
    {"out": f"{A}/wes_b1128m_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True},
     "extra": trashcan(290, 1330, 0.6) + phone(700, 1200, ["i can see u", "behind the", "trash can"], title="BROOKE", w=330, h=380, size=32, angle=5, title_bg="#e76fa0")},
]
props.render_many(specs)

# ---------------- Gus (History #8): the Pig War, 1859
H = os.path.join(A, "history")
EX = {"pig": ("daubigny_pig_orchard_1860.jpg", "Charles-François Daubigny, Pig in an Orchard, c. 1860 (AIC)"),
      "ships": ("vandevelde_two_frigates.jpg", "Attr. Willem van de Velde II, Two Frigates Under Full Sail (AIC)"),
      "herd": ("jacque_herd_of_pigs_1850.jpg", "Charles Émile Jacque, Herd of Pigs, 1850 (AIC)")}

def font(sz):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()

def cover_fit(img, w, h):
    r = max(w / img.width, h / img.height); im = img.resize((int(img.width * r) + 1, int(img.height * r) + 1))
    l = (im.width - w) // 2; t = (im.height - h) // 2; return im.crop((l, t, l + w, t + h))

def in_frame(base, key, out):
    b = Image.open(os.path.join(A, base)).convert("RGB").resize((1080, 1920))
    art = Image.open(os.path.join(H, EX[key][0])).convert("RGB")
    b.paste(cover_fit(art, 290, 350), (735, 255)); b.save(out, quality=92); print(out)

def exhibit(key, out):
    art = Image.open(os.path.join(H, EX[key][0])).convert("RGB")
    bg = Image.new("RGB", (1080, 1920), (110, 110, 112))
    maxw, maxh = 880, 1000
    r = min(maxw / art.width, maxh / art.height); art = art.resize((int(art.width * r), int(art.height * r)))
    x = (1080 - art.width) // 2; y = 760 - art.height // 2 + 60
    sh = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.rectangle((x - 40, y - 10, x + art.width + 40, y + art.height + 70), fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(30)); bg = bg.convert("RGBA"); bg.alpha_composite(sh); bg = bg.convert("RGB")
    d = ImageDraw.Draw(bg)
    d.rectangle((x - 34, y - 34, x + art.width + 34, y + art.height + 34), fill=(31, 27, 45))
    d.rectangle((x - 28, y - 28, x + art.width + 28, y + art.height + 28), fill=(184, 137, 63))
    d.rectangle((x - 8, y - 8, x + art.width + 8, y + art.height + 8), fill=(244, 241, 222))
    bg.paste(art, (x, y))
    f = font(24); label = EX[key][1]; tw = d.textlength(label, font=f)
    ly = y + art.height + 70
    d.rounded_rectangle(((1080 - tw) / 2 - 18, ly - 10, (1080 + tw) / 2 + 18, ly + 40), 8, fill=(244, 241, 222), outline=(31, 27, 45), width=3)
    d.text(((1080 - tw) / 2, ly), label, font=f, fill=(31, 27, 45))
    bg.save(out, quality=92); print(out)

in_frame("gus_toon_point.jpg", "pig", f"{A}/gus_e08_point_pig.jpg")
in_frame("gus_toon_shock.jpg", "ships", f"{A}/gus_e08_shock_ships.jpg")
in_frame("gus_toon_phone.jpg", "pig", f"{A}/gus_e08_phone.jpg")
in_frame("gus_toon_base.jpg", "herd", f"{A}/gus_e08_base_herd.jpg")
for k in EX: exhibit(k, f"{A}/gus_e08_ex_{k}.jpg")
props.overlay_many([
    {"base": f"{A}/gus_e08_base_herd.jpg", "out": f"{A}/gus_e08_bill.jpg",
     "svg": sign(540, 1250, ["BILL FOR 1 PIG", "OFFERED: $10"], bg="#fff8e7", fg="#c0504d", size=56, angle=-4)
            + chip(540, 1420, "THEY WANTED MORE.", bg="#d62828", fg="#fff", size=44, angle=3)},
    {"base": f"{A}/gus_e08_shock_ships.jpg", "out": f"{A}/gus_e08_score.jpg",
     "svg": sign(540, 1250, ["US: 461 MEN, 14 CANNONS", "UK: 5 WARSHIPS"], bg="#1f1b2d", fg="#ffd166", size=46, angle=-3)
            + chip(540, 1420, "BATTLES FOUGHT: 0", bg="#2a9d8f", fg="#fff", size=48, angle=3)}])
props.strip([s["out"] for s in specs] + [f"{A}/gus_e08_{n}.jpg" for n in ("point_pig", "ex_pig", "ex_ships", "ex_herd", "phone", "bill", "score", "shock_ships")],
            "/tmp/claude-0/looks_1128m.jpg", w=150)
