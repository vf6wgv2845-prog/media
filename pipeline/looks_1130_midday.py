"""Nov 30 midday extras: toon looks for Malik (chem test moved, the printer ate it; trying 'both' at lunch),
Rosie (Milo's nori-mustache disguise), Wes (trash-bag decoy) and Gus History #10 (the Great Moon Hoax, 1835).
Run: python3 -I pipeline/looks_1130_midday.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import props
from props import phone, sign, chip, INK
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.join(HERE, "assets")


def printer(x, y, s=1.0, jam=True):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<rect x="-170" y="-90" width="340" height="180" rx="18" fill="#d9dde3" stroke="{INK}" stroke-width="8"/>'
    g += f'<rect x="-120" y="-130" width="240" height="50" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
    g += f'<rect x="-130" y="20" width="260" height="22" rx="6" fill="#22222c"/>'
    if jam:
        for k, a in enumerate((-18, 6, 22)):
            g += (f'<g transform="translate({-60 + k * 60} 40) rotate({a})"><path d="M-55 0 L55 0 L50 120 Q20 105 0 125 Q-20 105 -50 120 Z" '
                  f'fill="#ffffff" stroke="{INK}" stroke-width="5"/><line x1="-35" y1="40" x2="35" y2="40" stroke="#bcd" stroke-width="4"/>'
                  f'<line x1="-35" y1="70" x2="35" y2="70" stroke="#bcd" stroke-width="4"/></g>')
        g += f'<circle cx="130" cy="-45" r="14" fill="#e5484d" stroke="{INK}" stroke-width="4"/>'
    return g + '</g>'


def tablet(x, y, w=420, h=300, angle=-4, label="DEZ: FILM", cards=True):
    s = f'<g transform="rotate({angle} {x} {y})">'
    s += f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="22" fill="#22222c" stroke="{INK}" stroke-width="7"/>'
    s += f'<rect x="{x - w / 2 + 18}" y="{y - h / 2 + 18}" width="{w - 36}" height="{h - 36}" rx="10" fill="#c46b2c"/>'
    s += f'<line x1="{x}" y1="{y - h / 2 + 18}" x2="{x}" y2="{y + h / 2 - 18}" stroke="#fff" stroke-width="4"/>'
    s += f'<circle cx="{x}" cy="{y}" r="40" fill="none" stroke="#fff" stroke-width="4"/>'
    s += f'<polygon points="{x - 22},{y - 30} {x - 22},{y + 30} {x + 30},{y}" fill="#ffffff" opacity=".9"/>'
    s += f'<rect x="{x - w / 2 + 30}" y="{y - h / 2 + 28}" width="170" height="42" rx="8" fill="#e5484d"/>'
    s += f'<text x="{x - w / 2 + 115}" y="{y - h / 2 + 58}" font-family="Inter" font-weight="900" font-size="26" text-anchor="middle" fill="#fff">{props.esc(label)}</text>'
    if cards:
        for k, (dx, dy, t) in enumerate(((150, 90, "MOLES"), (-150, 95, "6.022"))):
            s += (f'<g transform="translate({x + dx} {y + dy}) rotate({-10 + k * 18})"><rect x="-75" y="-48" width="150" height="96" rx="8" fill="#fff8c4" stroke="{INK}" stroke-width="5"/>'
                  f'<text x="0" y="12" font-family="Inter" font-weight="900" font-size="30" text-anchor="middle" fill="{INK}">{t}</text></g>')
    return s + '</g>'


def notebook(x, y, lines, angle=-5, w=380, size=30):
    h = 90 + len(lines) * (size + 18)
    s = f'<g transform="rotate({angle} {x} {y})"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
    s += f'<line x1="{x - w / 2 + 40}" y1="{y - h / 2}" x2="{x - w / 2 + 40}" y2="{y + h / 2}" stroke="#e5484d" stroke-width="4"/>'
    for i, ln in enumerate(lines):
        s += f'<text x="{x - w / 2 + 60}" y="{y - h / 2 + 60 + i * (size + 18)}" font-family="Inter" font-weight="800" font-size="{size}" fill="#2b4c9b">{props.esc(ln)}</text>'
    return s + '</g>'


def mustache(x, y, s=1.0, color="#1d3b2a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-40 -30 -90 -5 Q-130 15 -150 -20 Q-140 40 -80 35 Q-30 30 0 10 '
            f'Q30 30 80 35 Q140 40 150 -20 Q130 15 90 -5 Q40 -30 0 0 Z" fill="{color}" stroke="{INK}" stroke-width="5"/></g>')


def disguise_poster(x, y, title, hat=False, angle=-4):
    """A 'WANTED'-style card of the dish-pit 'stranger' (Milo) with a nori mustache."""
    s = f'<g transform="rotate({angle} {x} {y})"><rect x="{x - 170}" y="{y - 210}" width="340" height="420" rx="14" fill="#fff8e7" stroke="{INK}" stroke-width="7"/>'
    s += f'<circle cx="{x}" cy="{y - 30}" r="95" fill="#f2c9a0" stroke="{INK}" stroke-width="6"/>'
    s += f'<circle cx="{x - 32}" cy="{y - 50}" r="10" fill="{INK}"/><circle cx="{x + 32}" cy="{y - 50}" r="10" fill="{INK}"/>'
    s += mustache(x, y - 5, 0.55)
    if hat:
        s += (f'<rect x="{x - 90}" y="{y - 150}" width="180" height="60" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
              f'<circle cx="{x - 60}" cy="{y - 170}" r="45" fill="#fff" stroke="{INK}" stroke-width="6"/><circle cx="{x}" cy="{y - 190}" r="50" fill="#fff" stroke="{INK}" stroke-width="6"/>'
              f'<circle cx="{x + 60}" cy="{y - 170}" r="45" fill="#fff" stroke="{INK}" stroke-width="6"/>')
    s += f'<text x="{x}" y="{y + 160}" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle" fill="#c0504d">{props.esc(title)}</text>'
    return s + '</g>'


def egg_bowl(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -20 L170 -20 Q160 120 0 130 Q-160 120 -170 -20 Z" fill="#e5484d" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="0" cy="-20" rx="170" ry="40" fill="#b5652b" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="-40" cy="-30" rx="55" ry="32" fill="#c98a4b" stroke="{INK}" stroke-width="5"/><ellipse cx="-40" cy="-30" rx="26" ry="16" fill="#f0a020"/>'
            f'<ellipse cx="50" cy="-30" rx="55" ry="32" fill="#c98a4b" stroke="{INK}" stroke-width="5"/><ellipse cx="50" cy="-30" rx="26" ry="16" fill="#f0a020"/></g>')


def chair(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-130" y="-260" width="260" height="250" rx="30" fill="#3d5a80" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-150" y="-20" width="300" height="60" rx="16" fill="#3d5a80" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-12" y="40" width="24" height="120" fill="#555" stroke="{INK}" stroke-width="5"/></g>')


def decoy(x, y, s=1.0, vest=True):
    """A 'Wes' made of black trash bags, sitting up straight."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M-120 60 Q-140 -120 0 -140 Q140 -120 120 60 Z" fill="#1f1f24" stroke="{INK}" stroke-width="7"/>'
    g += f'<circle cx="0" cy="-200" r="70" fill="#1f1f24" stroke="{INK}" stroke-width="7"/>'
    g += f'<path d="M-10 -270 L0 -300 L12 -268" stroke="#1f1f24" stroke-width="10" fill="none"/>'
    g += f'<circle cx="-25" cy="-210" r="12" fill="#fff"/><circle cx="25" cy="-210" r="12" fill="#fff"/><path d="M-25 -175 Q0 -160 25 -175" stroke="#fff" stroke-width="6" fill="none"/>'
    if vest:
        g += (f'<path d="M-95 -110 L-35 -130 L-20 50 L-105 50 Z" fill="#ff8c1a" stroke="{INK}" stroke-width="6"/>'
              f'<path d="M95 -110 L35 -130 L20 50 L105 50 Z" fill="#ff8c1a" stroke="{INK}" stroke-width="6"/>'
              f'<rect x="-100" y="-40" width="75" height="14" fill="#e8f1f8"/><rect x="25" y="-40" width="75" height="14" fill="#e8f1f8"/>')
    return g + '</g>'


def wraith(x, y, s=1.0, vests=2):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M-110 120 Q-130 -80 0 -150 Q130 -80 110 120 L80 90 L50 125 L20 90 L-10 125 L-40 90 L-70 125 Z" fill="#f4f0e6" stroke="{INK}" stroke-width="7" opacity=".95"/>'
    cols = ("#e5484d", "#4a6cf7", "#ffd166", "#2a9d8f")
    for k, (dx, dy) in enumerate(((-50, -60), (40, -30), (-20, 30), (55, 50))):
        g += f'<rect x="{dx - 30}" y="{dy - 14}" width="60" height="28" rx="6" fill="{cols[k]}" stroke="{INK}" stroke-width="4" transform="rotate({-15 + k * 12} {dx} {dy})"/>'
    g += f'<circle cx="-30" cy="-95" r="13" fill="{INK}"/><circle cx="30" cy="-95" r="13" fill="{INK}"/>'
    for v in range(vests):
        off = v * 26
        g += (f'<path d="M{-100 + off} {-40 + off} L{-40 + off} {-60 + off} L{-30 + off} {80 + off} L{-105 + off} {80 + off} Z" fill="#ff8c1a" stroke="{INK}" stroke-width="5" opacity=".95"/>'
              f'<path d="M{100 - off} {-40 + off} L{40 - off} {-60 + off} L{30 - off} {80 + off} L{105 - off} {80 + off} Z" fill="#ff8c1a" stroke="{INK}" stroke-width="5" opacity=".95"/>')
    return g + '</g>'


specs = []
# ---------------- Malik: test day. The chem test got moved (printer ate 32 copies); lunch: trying 'both' (a real comment)
specs += [
    {"out": f"{A}/malik_b1130m_hook.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": printer(540, 1180, 0.95) + chip(540, 1440, "32 TESTS. EATEN.", bg="#e5484d", fg="#fff", size=46, angle=-3)},
    {"out": f"{A}/malik_b1130m_phone.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "grin", "brow_tilt": -6, "gaze": 1},
     "extra": phone(700, 1170, ["TEST MOVED", "TO TMRW??", "", "cram at mine", "tonight?", "i have 4 snacks"], title="TYLER", w=340, h=480, size=30, angle=-5, title_bg="#4a6cf7")},
    {"out": f"{A}/malik_b1130m_both.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "flat", "brow_tilt": 6, "gaze": -1},
     "extra": tablet(540, 1180, angle=-3)},
    {"out": f"{A}/malik_b1130m_notes.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "shock", "brow_tilt": 12, "sweat": True},
     "extra": notebook(540, 1170, ["CHEM NOTES:", "crossover =", "6.022 x 10^23", "dunk = ???"], angle=-4, w=420, size=34)},
    {"out": f"{A}/malik_b1130m_jada.jpg", "who": "malik", "scene": "gym", "look": {"mouth": "smirk", "brow_tilt": -8, "gaze": 1},
     "extra": phone(360, 1180, ["ace it tmrw.", "still front", "row friday"], title="JADA", w=280, h=330, size=32, angle=-8)
              + phone(720, 1180, ["film's still up.", "6pm. scared?"], title="DEZ", w=280, h=300, size=30, angle=7, title_bg="#e5484d")},
]
# ---------------- Rosie: Milo is grounded; came to his dish shift anyway, in a nori-mustache disguise
specs += [
    {"out": f"{A}/rosie_b1130m_hook.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 12},
     "extra": disguise_poster(720, 1170, "NEW DISHWASHER?", angle=4) + chip(400, 1450, "MILO: GROUNDED", bg="#1f1b2d", fg="#ffd166", size=40, angle=-4)},
    {"out": f"{A}/rosie_b1130m_phone.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "flat", "brow_tilt": 4, "gaze": 1},
     "extra": phone(700, 1170, ["is milo there", "", "he said he's at", "the library", "", "milo doesn't go", "to the library"], title="JULIAN", w=340, h=520, size=28, angle=-5)},
    {"out": f"{A}/rosie_b1130m_hat.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "smirk", "brow_tilt": -12, "gaze": -1},
     "extra": disguise_poster(720, 1170, "DISGUISE #2", hat=True, angle=-4) + chip(400, 1450, "BOARD WASHED: 2X", bg="#2a9d8f", fg="#fff", size=38, angle=4)},
    {"out": f"{A}/rosie_b1130m_egg.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "grin", "brow_tilt": -6},
     "extra": egg_bowl(540, 1200, 1.1) + chip(540, 1440, "SOY + MIRIN, OVERNIGHT", bg="#1f1b2d", fg="#ffd166", size=38, angle=-3)},
    {"out": f"{A}/rosie_b1130m_dee.jpg", "who": "rosie", "scene": "kitchen", "look": {"mouth": "shock", "brow_tilt": 14, "gaze": 1},
     "extra": phone(700, 1170, ["heard u made", "ramen.", "", "who's tasting", "it?"], title="DEE", w=340, h=460, size=32, angle=-5, title_bg="#6c3d91")
              + chip(400, 1450, "\"I CAN STILL SPY\"", bg="#fff8e7", fg="#c0504d", size=36, angle=4)},
]
# ---------------- Wes: 6 PM double-booked -> a decoy Wes made of trash bags
specs += [
    {"out": f"{A}/wes_b1130m_hook.jpg", "who": "wes", "scene": "street", "look": {"mouth": "grin", "brow_tilt": -10},
     "extra": decoy(790, 1250, 0.85) + chip(400, 1450, "6 PM: BOOKED TWICE", bg="#1f1b2d", fg="#ffd166", size=38, angle=-4)},
    {"out": f"{A}/wes_b1130m_cole.jpg", "who": "wes", "scene": "street", "look": {"mouth": "shock", "brow_tilt": 14, "sweat": True},
     "extra": phone(700, 1170, ["WHY IS A", "TRASH BAG", "IN MY CHAIR.", "", "IT HAS BETTER", "POSTURE THAN YOU."], title="RANGER COLE", w=360, h=500, size=28, angle=-5, title_bg="#2a9d8f")},
    {"out": f"{A}/wes_b1130m_wraith.jpg", "who": "wes", "scene": "street", "look": {"mouth": "sad", "brow_tilt": 14, "gaze": 1},
     "extra": wraith(770, 1150, 0.9, vests=2) + decoy(330, 1270, 0.6, vest=False) + chip(560, 1450, "VESTS: 2", bg="#ff8c1a", fg=INK, size=44, angle=3)},
]
props.render_many(specs)

# ---------------- Gus (History #10): the Great Moon Hoax, 1835
H = os.path.join(A, "history")
EX = {"news": ("daumier_newspaper_family_1835.jpg", "Honoré Daumier, Reading the Newspaper in the Family Circle, c. 1835 (AIC)"),
      "moon": ("daubigny_moonlight_1877.jpg", "Charles-François Daubigny, Moonlight at Valmondois, 1877 (AIC)"),
      "beavers": ("tischbein_beavers_1800.jpg", "Wilhelm Tischbein, Three Beavers Building a Dam, c. 1800 (AIC)"),
      "bat": ("issho_bat_pine.jpg", "Issho, A Bat Flying near a Pine Tree, 19th century (AIC)"),
      "moonrise": ("moonrise_64754.jpg", "George Inness, Moonrise, 1891 (AIC)")}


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
    f = font(22); label = EX[key][1]; tw = d.textlength(label, font=f)
    if tw > 1000:
        f = font(18); tw = d.textlength(label, font=f)
    ly = y + art.height + 70
    d.rounded_rectangle(((1080 - tw) / 2 - 18, ly - 10, (1080 + tw) / 2 + 18, ly + 40), 8, fill=(244, 241, 222), outline=(31, 27, 45), width=3)
    d.text(((1080 - tw) / 2, ly), label, font=f, fill=(31, 27, 45))
    bg.save(out, quality=92); print(out)


in_frame("gus_toon_point.jpg", "news", f"{A}/gus_e10_point_news.jpg")
in_frame("gus_toon_shock.jpg", "bat", f"{A}/gus_e10_shock_bat.jpg")
in_frame("gus_toon_phone.jpg", "moonrise", f"{A}/gus_e10_phone.jpg")
in_frame("gus_toon_base.jpg", "moonrise", f"{A}/gus_e10_base_moonrise.jpg")
for k in ("news", "moon", "beavers", "bat"): exhibit(k, f"{A}/gus_e10_ex_{k}.jpg")
props.overlay_many([
    {"base": f"{A}/gus_e10_shock_bat.jpg", "out": f"{A}/gus_e10_poe.jpg",
     "svg": sign(540, 600, ["\"NOT ONE PERSON", "IN TEN", "DISCREDITED IT.\""], bg="#fff8e7", fg="#c0504d", size=46, angle=-4)
            + chip(540, 790, "EDGAR ALLAN POE", bg="#1f1b2d", fg="#ffd166", size=40, angle=3)},
    {"base": f"{A}/gus_e10_base_moonrise.jpg", "out": f"{A}/gus_e10_yale.jpg",
     "svg": sign(540, 600, ["YALE SCIENTISTS:", "\"SHOW US", "THE JOURNAL\""], bg="#1f1b2d", fg="#ffd166", size=48, angle=-3)
            + chip(540, 790, "IT HAD STOPPED PRINTING", bg="#d62828", fg="#fff", size=36, angle=3)},
    {"base": f"{A}/gus_e10_point_news.jpg", "out": f"{A}/gus_e10_admit.jpg",
     "svg": sign(540, 700, ["SEPT 16, 1835:", "\"IT WAS A HOAX\""], bg="#fff8e7", fg="#c0504d", size=50, angle=-3)
            + chip(540, 860, "SALES DIDN'T SUFFER", bg="#2a9d8f", fg="#fff", size=40, angle=3)}])
props.strip([s["out"] for s in specs] + [f"{A}/gus_e10_{n}.jpg" for n in ("point_news", "ex_news", "ex_moon", "ex_beavers", "ex_bat", "phone", "poe", "yale", "admit")],
            "/tmp/claude-0/looks_1130m.jpg", w=150)
