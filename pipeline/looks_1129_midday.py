"""Nov 29 midday extras: toon looks for Malik (Mom froze his basketball), Rosie (Dee's onion test, 6 AM),
Wes (Cole's office at noon) and Gus History #9 (the Great Stink, 1858). Run: python3 -I pipeline/looks_1129_midday.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, burst, chip, INK
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.join(HERE, "assets")

def freezer(x, y, s=1.0, ball=True, frost=False, open_=True):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<rect x="-170" y="-230" width="340" height="460" rx="24" fill="#e8f1f8" stroke="{INK}" stroke-width="8"/>'
    if open_:
        g += f'<rect x="-145" y="-205" width="290" height="410" rx="12" fill="#bfe3f5" stroke="{INK}" stroke-width="5"/>'
        g += f'<line x1="-145" y1="20" x2="145" y2="20" stroke="{INK}" stroke-width="5"/>'
        if ball:
            r = 78
            g += (f'<circle cx="0" cy="-80" r="{r}" fill="#e07a2f" stroke="{INK}" stroke-width="7"/>'
                  f'<path d="M{-r} -80 L{r} -80 M0 {-80 - r} L0 {-80 + r}" stroke="{INK}" stroke-width="5"/>')
            if frost:
                g += '<g fill="#ffffff" opacity=".85">' + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{rr}"/>' for cx, cy, rr in
                      ((-40, -140, 14), (30, -130, 10), (55, -70, 12), (-55, -40, 9), (10, -20, 11), (-20, -100, 7))) + '</g>'
        g += f'<rect x="-120" y="60" width="110" height="70" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="4"/><text x="-65" y="104" font-family="Inter" font-weight="900" font-size="24" text-anchor="middle" fill="{INK}">PEAS</text>'
    else:
        g += f'<rect x="120" y="-120" width="18" height="140" rx="8" fill="#9aa5ae" stroke="{INK}" stroke-width="4"/>'
    return g + '</g>'

def paper(x, y, score, angle=-5, color="#e5484d"):
    return (f'<g transform="translate({x} {y}) rotate({angle})"><rect x="-150" y="-190" width="300" height="380" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            + ''.join(f'<line x1="-120" y1="{-120 + k * 45}" x2="120" y2="{-120 + k * 45}" stroke="#bcd" stroke-width="4"/>' for k in range(7))
            + f'<text x="0" y="-130" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="{INK}">MOLES QUIZ</text>'
            + f'<circle cx="60" cy="90" r="80" fill="none" stroke="{color}" stroke-width="9"/><text x="60" y="115" font-family="Inter" font-weight="900" font-size="64" text-anchor="middle" fill="{color}">{score}</text></g>')

def onion(x, y, s=1.0, cut=False):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M0 -120 Q110 -60 100 30 Q90 110 0 120 Q-90 110 -100 30 Q-110 -60 0 -120 Z" fill="#c98bd1" stroke="{INK}" stroke-width="7"/>'
    g += f'<path d="M0 -120 Q40 -20 0 120 M0 -120 Q-40 -20 0 120" fill="none" stroke="{INK}" stroke-width="4" opacity=".6"/>'
    g += f'<path d="M-6 -120 L-14 -165 M6 -120 L14 -165" stroke="#7a9e4a" stroke-width="8" stroke-linecap="round"/>'
    if cut:
        g += f'<line x1="-120" y1="-10" x2="120" y2="-10" stroke="#fff" stroke-width="8"/>'
    return g + '</g>'

def onion_pile(x, y, n=7):
    out = ""
    pos = [(-160, 40), (-60, 50), (40, 45), (140, 40), (-110, -40), (-10, -45), (90, -40), (-60, -120), (40, -120)]
    for k in range(min(n, len(pos))):
        dx, dy = pos[k]; out += onion(x + dx, y + dy, 0.42, cut=(k % 3 == 0))
    return out

def knife(x, y, angle=-30, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({s})"><path d="M-40 -18 L170 -18 Q200 0 170 18 L-40 18 Z" fill="#dfe6ee" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-160" y="-20" width="125" height="40" rx="12" fill="#3d2b1f" stroke="{INK}" stroke-width="6"/></g>')

def tears(x, y, side=(-1, 1)):
    return ''.join(f'<path d="M{x + dx} {y + dy} q26 52 0 72 q-26 -20 0 -72 Z" fill="#7fc8f8" stroke="{INK}" stroke-width="3"/>'
                   for dx, dy in ((-160, 60), (-190, 160), (160, 70), (190, 170)) if (dx < 0 and -1 in side) or (dx > 0 and 1 in side))

def desk(y=1250):
    return (f'<rect x="120" y="{y}" width="840" height="60" rx="8" fill="#8a5a3b" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="160" y="{y + 60}" width="60" height="200" fill="#6e462d" stroke="{INK}" stroke-width="6"/><rect x="860" y="{y + 60}" width="60" height="200" fill="#6e462d" stroke="{INK}" stroke-width="6"/>')

def cup(x, y, s=1.0, name="WES"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -90 L60 -90 L45 90 L-45 90 Z" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-66" y="-108" width="132" height="22" rx="6" fill="#e5484d" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="10" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="{INK}">{name}</text>'
            f'<g fill="#8fe36b" stroke="{INK}" stroke-width="3"><circle cx="-20" cy="45" r="11"/><circle cx="20" cy="45" r="11"/></g>'
            f'<g fill="{INK}"><circle cx="-18" cy="46" r="4"/><circle cx="22" cy="46" r="4"/></g></g>')

def chair(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-130" y="-260" width="260" height="250" rx="30" fill="#3d5a80" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-150" y="-20" width="300" height="60" rx="16" fill="#3d5a80" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-12" y="40" width="24" height="120" fill="#555" stroke="{INK}" stroke-width="5"/></g>')

specs = []
# ---------------- Malik: chem test tomorrow, Mom froze his basketball (dining = home)
specs += [
    {"out": f"{A}/malik_b1129m_hook.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": freezer(760, 1150, 0.95, ball=True) + sign(300, 1120, ["10/10 ON", "MOLES. OR", "IT STAYS."], bg="#e5484d", fg="#fff", size=38, angle=-5)},
    {"out": f"{A}/malik_b1129m_phone.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "flat", "gaze": 1, "brow_tilt": -4},
     "extra": phone(700, 1170, ["ball's in", "the freezer.", "", "10/10 on moles", "or it stays", "there. love u"], title="MOM", w=340, h=480, size=30, angle=-5, title_bg="#2a9d8f")},
    {"out": f"{A}/malik_b1129m_four.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "sad", "brow_tilt": 12, "sweat": True},
     "extra": paper(350, 1140, "4/10", angle=-6) + freezer(780, 1160, 0.7, ball=True, frost=True)},
    {"out": f"{A}/malik_b1129m_tyler.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "shock", "brow_tilt": 10, "gaze": -1},
     "extra": phone(560, 1150, ["TYLER: 8/10", "MALIK: 5/10", "", "tyler: i don't", "even take chem"], title="FACETIME QUIZ", w=400, h=440, size=32, angle=-4, title_bg="#4a6cf7")},
    {"out": f"{A}/malik_b1129m_nine.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": paper(360, 1140, "9/10", angle=-4, color="#2a9d8f") + chip(730, 1210, "1 MOLE =", bg="#1f1b2d", fg="#ffd166", size=40, angle=3) + chip(730, 1280, "6.022 x 10²³", bg="#1f1b2d", fg="#ffd166", size=40, angle=3)},
    {"out": f"{A}/malik_b1129m_two.jpg", "who": "malik", "scene": "dining", "look": {"mouth": "flat", "brow_tilt": 4, "gaze": 1},
     "extra": phone(360, 1180, ["good luck", "tmrw. u got", "this"], title="JADA", w=280, h=330, size=32, angle=-8)
              + phone(720, 1180, ["film's still up.", "scared?"], title="DEZ", w=280, h=300, size=30, angle=7, title_bg="#e5484d")},
]
# ---------------- Rosie: Dee's onion test, Sunday 6 AM (kitchen)
specs += [
    {"out": f"{A}/rosie_b1129m_hook.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "flat", "brow_tilt": -8},
     "extra": onion(720, 1180, 0.85, cut=True) + knife(380, 1200, -20, 0.9) + chip(540, 470, "6:00 AM", bg="#1f1b2d", fg="#ffd166", size=50, angle=-3)},
    {"out": f"{A}/rosie_b1129m_phone.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 12},
     "extra": phone(700, 1170, ["good.", "", "now 40 more.", "same rule."], title="DEE", w=340, h=440, size=34, angle=-5, title_bg="#6c3d91") + onion(330, 1220, 0.6, cut=True)},
    {"out": f"{A}/rosie_b1129m_marco.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smirk", "brow_tilt": -12, "gaze": 1},
     "extra": onion_pile(560, 1300, 7) + chip(540, 1090, "ONION #12", bg="#1f1b2d", fg="#ffd166", size=48, angle=-3)},
    {"out": f"{A}/rosie_b1129m_milo.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": -1},
     "extra": onion_pile(560, 1300, 9) + chip(540, 1090, "ONION #40", bg="#1f1b2d", fg="#ffd166", size=48, angle=3)},
    {"out": f"{A}/rosie_b1129m_julian.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "grin", "brow_tilt": -14, "gaze": 1},
     "extra": phone(700, 1170, ["heard u SOBBED", "at dee's test lol", "", "milo told me"], title="JULIAN", w=340, h=430, size=30, angle=-5)
              + sign(320, 1170, ["FAKE TIP", "#2"], bg="#2a9d8f", fg="#fff", size=44, angle=4)},
]
# ---------------- Wes: Cole's office, noon (street + desk)
specs += [
    {"out": f"{A}/wes_b1129m_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": sign(540, 300, ["RANGER OFFICE"], bg="#2a9d8f", fg="#fff", size=46, angle=0) + chair(800, 1260) + cup(800, 1100, 0.9)},
    {"out": f"{A}/wes_b1129m_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 10, "gaze": 1},
     "extra": phone(700, 1170, ["WES.", "DON'T SIT IN", "MY CHAIR.", "", "I'M AT LUNCH."], title="RANGER COLE", w=340, h=460, size=30, angle=-5, title_bg="#2a9d8f")},
    {"out": f"{A}/wes_b1129m_brooke.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 16, "sweat": True},
     "extra": phone(700, 1170, ["cole's having", "lunch at my place", "", "why did u", "throw the cup"], title="BROOKE", w=340, h=460, size=30, angle=5, title_bg="#e76fa0") + cup(320, 1200, 0.8)},
    {"out": f"{A}/wes_b1129m_chair.jpg", "who": "wes", "scene": "street", "look": {"mouth": "flat", "brow_tilt": 12, "gaze": -1},
     "extra": chair(330, 1260) + cup(330, 1100, 0.9) + chip(560, 1350, "THE CUP IS IN HIS CHAIR", bg="#1f1b2d", fg="#ffd166", size=40, angle=-3)},
]
props.render_many(specs)

# ---------------- Gus (History #9): the Great Stink, 1858
H = os.path.join(A, "history")
EX = {"wharf": ("whistler_black_lion_wharf_1859.jpg", "James McNeill Whistler, Black Lion Wharf (Thames), 1859 (AIC)"),
      "parl": ("baxter_parliament_1851.jpg", "George Baxter, The Houses of Parliament, 1851 (AIC)"),
      "monet": ("monet_parliament_1900.jpg", "Claude Monet, Houses of Parliament, London, 1900-01 (AIC)")}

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

in_frame("gus_toon_point.jpg", "wharf", f"{A}/gus_e09_point_wharf.jpg")
in_frame("gus_toon_shock.jpg", "parl", f"{A}/gus_e09_shock_parl.jpg")
in_frame("gus_toon_phone.jpg", "wharf", f"{A}/gus_e09_phone.jpg")
in_frame("gus_toon_base.jpg", "monet", f"{A}/gus_e09_base_monet.jpg")
for k in EX: exhibit(k, f"{A}/gus_e09_ex_{k}.jpg")
props.overlay_many([
    {"base": f"{A}/gus_e09_shock_parl.jpg", "out": f"{A}/gus_e09_curtains.jpg",
     "svg": sign(540, 1180, ["CURTAINS SOAKED IN", "CHLORIDE OF LIME"], bg="#fff8e7", fg="#c0504d", size=50, angle=-4)
            + chip(540, 1340, "DID NOT WORK.", bg="#d62828", fg="#fff", size=48, angle=3)},
    {"base": f"{A}/gus_e09_base_monet.jpg", "out": f"{A}/gus_e09_law.jpg",
     "svg": sign(540, 1180, ["BILL -> LAW", "IN 18 DAYS"], bg="#1f1b2d", fg="#ffd166", size=58, angle=-3)
            + chip(540, 1350, "A RECORD", bg="#2a9d8f", fg="#fff", size=40, angle=3)}])
props.strip([s["out"] for s in specs] + [f"{A}/gus_e09_{n}.jpg" for n in ("point_wharf", "ex_wharf", "ex_parl", "ex_monet", "phone", "curtains", "law", "shock_parl")],
            "/tmp/claude-0/looks_1129m.jpg", w=150)
