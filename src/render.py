# -*- coding: utf-8 -*-
"""Render Rijal al-Isnad network mind-map book pages: 1500x2121 PNG + PDF."""
import json, os, math, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1500, 2121
FD = "/usr/share/fonts/truetype/noto"
def F(name, size): return ImageFont.truetype(os.path.join(FD, name), size)
KUFI_B = lambda s: F("NotoKufiArabic-Bold.ttf", s)
KUFI = lambda s: F("NotoKufiArabic-Regular.ttf", s)
NASKH_B = lambda s: F("NotoNaskhArabic-Bold.ttf", s)
NASKH = lambda s: F("NotoNaskhArabic-Regular.ttf", s)

CREAM = (253, 248, 235); DARK = (35, 35, 40); GOLD = (198, 156, 44)
TEAL = (13, 74, 74); TEAL2 = (20, 102, 96); WHITE = (255, 255, 255)
GREEN = (28, 128, 74); ORANGE = (214, 116, 10); RED = (178, 34, 34)
GREY = (110, 110, 115); LIGHT = (246, 238, 218)
STATUS = {"thabit": (GREEN, "سماع ثابت"), "mukhtalaf": (ORANGE, "مختلف في سماعه"),
          "mursal": (RED, "لم يثبت ـ مرسل")}

def txt(d, x, y, s, font, fill, anchor="ra"):
    s = str(s).replace("•", "ـ").replace(":", "").replace("(", "ـ ").replace("✕", "").replace(")", "").replace("+", "ـ")
    d.text((x, y), s, font=font, fill=fill, anchor=anchor, direction="rtl", language="ar")

def clean_k(s):
    return str(s).replace(" ﷺ", "").replace("ﷺ", "")

def wrap(d, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font, direction="rtl", language="ar") <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def fit(d, s, base, maxw, minsize=17):
    sz = base
    while d.textlength(s, font=KUFI_B(sz), direction="rtl", language="ar") > maxw and sz > minsize:
        sz -= 2
    return KUFI_B(sz)

def star(d, cx, cy, r, fill, rot=math.pi/8):
    pts = []
    for i in range(16):
        ang = rot + i * math.pi / 8
        rr = r if i % 2 == 0 else r * 0.52
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)

def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)

def dashed_line(d, p1, p2, color, width=4, dash=16, gap=11):
    x1, y1 = p1; x2, y2 = p2
    L = math.hypot(x2-x1, y2-y1)
    if L == 0: return
    ux, uy = (x2-x1)/L, (y2-y1)/L
    t = 0.0
    while t < L:
        e = min(t+dash, L)
        d.line((x1+ux*t, y1+uy*t, x1+ux*e, y1+uy*e), fill=color, width=width)
        t = e + gap

def arrow(d, p1, p2, color, width=4, dashed=False, xmark=False):
    if dashed:
        dashed_line(d, p1, p2, color, width)
    else:
        d.line((*p1, *p2), fill=color, width=width)
    ang = math.atan2(p2[1]-p1[1], p2[0]-p1[0])
    s = 17
    d.polygon([(p2[0], p2[1]),
               (p2[0]-s*math.cos(ang-0.42), p2[1]-s*math.sin(ang-0.42)),
               (p2[0]-s*math.cos(ang+0.42), p2[1]-s*math.sin(ang+0.42))], fill=color)
    if xmark:
        mx, my = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
        d.ellipse((mx-17, my-17, mx+17, my+17), fill=WHITE, outline=RED, width=3)
        d.line((mx-9, my-9, mx+9, my+9), fill=RED, width=4)
        d.line((mx-9, my+9, mx+9, my-9), fill=RED, width=4)

def section_title(d, x_right, y, s, color):
    rrect(d, (x_right-44, y, x_right, y+42), 9, fill=color)
    txt(d, x_right-56, y+21, s, KUFI_B(27), color, anchor="rm")

def node_box(d, x0, y0, x1, y1, item):
    color, label = STATUS[item["status"]]
    rrect(d, (x0, y0, x1, y1), 15, fill=WHITE, outline=color, width=4)
    d.rectangle((x0, y0, x1, y0+10), fill=color)
    lines = wrap(d, clean_k(item["name"]), KUFI_B(25), x1-x0-24)[:2]
    if len(lines) == 2:
        fsize, lh, ly = 21, 26, y0 + 20
    else:
        fsize, lh, ly = 25, 29, y0 + 24
    for ln in lines:
        txt(d, (x0+x1)//2, ly, ln, fit(d, ln, fsize, x1-x0-24), DARK, anchor="ma"); ly += lh
    txt(d, (x0+x1)//2, y1-28, item["death"] + "  ـ  " + STATUS[item["status"]][1], KUFI(20), color, anchor="mm")

def grid_positions(count, y0):
    pos = []
    for i in range(min(count, 6)):
        col, row = i % 3, i // 3
        x1 = 1460 - col * 480; x0 = x1 - 450
        yy0 = y0 + row * 138; pos.append((x0, yy0, x1, yy0+118))
    return pos

def chain_label(d, cx, cy, name, maxw):
    """Draw a chain link name, shrinking to 12pt, else wrapping to two lines."""
    name = clean_k(name)
    f = fit(d, name, 21, maxw, 12)
    if d.textlength(name, font=f, direction="rtl", language="ar") <= maxw:
        txt(d, cx, cy, name, f, WHITE, anchor="mm")
        return
    parts = wrap(d, name, KUFI_B(15), maxw)
    if len(parts) == 1:
        txt(d, cx, cy, parts[0], fit(d, parts[0], 15, maxw, 10), WHITE, anchor="mm")
        return
    txt(d, cx, cy - 12, parts[0], KUFI_B(15), WHITE, anchor="mm")
    txt(d, cx, cy + 12, " ".join(parts[1:]), KUFI_B(15), WHITE, anchor="mm")

def header_full(d, r):
    """Draw the full-name line; wrap to two lines when it cannot fit even at 13pt.
    Returns the y for the kunya line."""
    full = r["full"]
    ff = fit(d, full, 29, 1260, 13)
    if d.textlength(full, font=ff, direction="rtl", language="ar") <= 1260:
        txt(d, 1445, 132, full, ff, (255, 255, 255, 230), anchor="ra")
        return 174
    fl = wrap(d, full, NASKH(22), 1260)[:2]
    txt(d, 1445, 120, fl[0], NASKH(22), (255, 255, 255, 230), anchor="ra")
    if len(fl) > 1:
        txt(d, 1445, 150, fl[1], NASKH(22), (255, 255, 255, 230), anchor="ra")
    return 186

def render_narrator(r, outdir):
    img = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(img, "RGBA")
    # header
    d.rectangle((0, 0, W, 218), fill=TEAL)
    for i in range(11):
        star(d, 50 + i*145, 28 + (i % 2)*155, 24, (255, 255, 255, 20))
    d.ellipse((30, 46, 140, 156), fill=GOLD)
    txt(d, 85, 92, str(r["n"]), KUFI_B(44), WHITE, anchor="mm")
    txt(d, 85, 133, "راوٍ", KUFI(17), WHITE, anchor="mm")
    ns = fit(d, clean_k(r["name"]), 56, 1060, 36)
    txt(d, 1445, 48, clean_k(r["name"]), ns, WHITE, anchor="ra")
    ky = header_full(d, r)
    txt(d, 1445, ky, f"الكنية {r['kunya']}  ـ  {r['tabaqa']}  ـ  الوفاة {r['death']}", KUFI_B(24), (240, 205, 110), anchor="ra")
    # shuyukh
    section_title(d, 1460, 238, "شيوخُه ـ روى عنهم وسمع منهم", TEAL2)
    spos = grid_positions(len(r["shuyukh"]), 294)
    cx, ctop, cbot = 750, 648, 920
    for (x0, y0, x1, y1), it in zip(spos, r["shuyukh"]):
        col = (1460 - x1) // 480
        arrow(d, ((x0+x1)//2, y1), (cx + (1-col)*70, ctop), STATUS[it["status"]][0],
              dashed=(it["status"] == "mukhtalaf"), xmark=(it["status"] == "mursal"))
    for p, it in zip(spos, r["shuyukh"]):
        node_box(d, *p, it)
    # aqran side boxes
    half = (len(r["aqran"]) + 1) // 2
    for x0, items in ((1140, r["aqran"][:half]), (40, r["aqran"][half:])):
        rrect(d, (x0, 622, x0+320, 942), 16, fill=LIGHT, outline=GREY, width=3)
        txt(d, x0+304, 654, "أقرانه من طبقته", KUFI_B(23), TEAL, anchor="ra")
        yy = 700
        for a in items:
            star(d, x0+282, yy+12, 9, GOLD)
            for ln in wrap(d, clean_k(a), NASKH_B(23), 240)[:2]:
                txt(d, x0+262, yy, ln, NASKH_B(23), DARK, anchor="ra"); yy += 30
            yy += 10
        midx = x0+320 if x0 == 40 else x0
        dashed_line(d, (midx, 782), (cx + (-178 if x0 == 40 else 178), 782), GREY, 3, 10, 8)
    # center node
    d.ellipse((cx-168, 614, cx+168, 950), fill=GOLD)
    d.ellipse((cx-152, 630, cx+152, 934), fill=TEAL)
    star(d, cx, 690, 30, GOLD)
    nlines = wrap(d, clean_k(r["name"]), KUFI_B(42), 272)[:2]
    yy = 726
    for ln in nlines:
        txt(d, cx, yy, ln, fit(d, ln, 42, 272, 26), WHITE, anchor="ma"); yy += 50
    for ln in wrap(d, clean_k(r["rank"]), NASKH_B(21), 245)[:3]:
        txt(d, cx, yy+6, ln, NASKH_B(21), (240, 205, 110), anchor="ma"); yy += 29
    # talamid
    tpos = grid_positions(len(r["talamid"]), 1004)
    for (x0, y0, x1, y1), it in zip(tpos, r["talamid"]):
        col = (1460 - x1) // 480
        arrow(d, (cx + (1-col)*70, cbot), ((x0+x1)//2, y0), STATUS[it["status"]][0],
              dashed=(it["status"] == "mukhtalaf"), xmark=(it["status"] == "mursal"))
    d.rectangle((880, 950, 1470, 1000), fill=CREAM)
    section_title(d, 1460, 954, "تلاميذه ـ رووا عنه وحملوا حديثه", TEAL2)
    for p, it in zip(tpos, r["talamid"]):
        node_box(d, *p, it)
    # alerts
    ay = 1296
    section_title(d, 1460, ay, "تنبيهات اللقاء والإرسال ـ عاصَرَهم ولم يثبت سماعُه منهم", RED)
    def _alert_box(a, maxlines):
        lines = wrap(d, a["note"], NASKH(23), 1370)[:maxlines]
        fsize, lh = 23, 28
        if len(lines) > 1:
            lines2 = wrap(d, a["note"], NASKH(20), 1370)[:maxlines]
            lines, fsize, lh = lines2, 20, 25
        return lines, fsize, lh, 54 + lh * len(lines) + 8
    def _yy_after_alerts(alert_count, alert_lines):
        _yy = ay + 56
        for _a in r["alerts"][:alert_count]:
            _yy += _alert_box(_a, alert_lines)[3] + 10
        return _yy
    # bottom: jarh (right) + info (left)
    # Fit guard: the chain strip at the page bottom must never be clipped.
    # Project the flowing layout (same wrap math as the drawing below); if the
    # chain would run past the page, trim only what actually moves the bottom,
    # in order: jarh lines when they bind, else the hadith row (1 line), then
    # alert notes to one line, then the places strip to one line, then show
    # two alerts instead of three. Full jarh/hadith/alerts stay on the
    # details page, so nothing is lost from the book.
    def _chain_bottom(jarh_max, hadith_max, alert_lines, alert_count, places_lines):
        _yy = _yy_after_alerts(alert_count, alert_lines)
        _by = _yy + 6
        _gy = _by + 56
        _lines = wrap(d, r["jarh"], NASKH(23), 690)[:jarh_max]
        _ly = _gy + 84 + 29 * len(_lines)
        _ry = _gy
        for _k, _v in [("المولد", r["birth"]), ("الوفاة", r["death"] + " ـ " + r["city"]),
                       ("العمر", r["age"]), ("حديثه", r["hadith"])]:
            _lim = hadith_max if _k == "حديثه" else 2
            _vl = wrap(d, _v, NASKH(22), 460)[:_lim]
            _ry += max(40, 29 * len(_vl) + 6)
        _py = max(_ly, _ry) + 12
        _pl = "رحلته وأماكنه   " + "،  ".join(r["places"])
        _plines = wrap(d, _pl, NASKH(23), 1360)
        if places_lines == 1 or len(_plines) == 1:
            _cy2 = _py + 72
        else:
            _cy2 = _py + 102
        return _cy2 + 44 + 56
    def _cb(jm, hm, al, ac, pl):
        return _chain_bottom(jm, hm, al, ac, pl)
    jarh_max, hadith_max, alert_lines, alert_count, places_lines = 4, 2, 2, 3, 2
    while _cb(jarh_max, hadith_max, alert_lines, alert_count, places_lines) > H - 8:
        _cur = _cb(jarh_max, hadith_max, alert_lines, alert_count, places_lines)
        if jarh_max > 2 and _cb(jarh_max - 1, hadith_max, alert_lines, alert_count, places_lines) < _cur:
            jarh_max -= 1
        elif hadith_max > 1:
            hadith_max = 1
        elif jarh_max > 2:
            jarh_max -= 1
        elif alert_lines > 1:
            alert_lines = 1
        elif places_lines > 1:
            places_lines = 1
        elif alert_count > 2:
            alert_count = 2
        else:
            break
    yy = ay + 56
    for a in r["alerts"][:alert_count]:
        lines, fsize, lh, bh = _alert_box(a, alert_lines)
        rrect(d, (40, yy, 1460, yy+bh), 14, fill=(253, 238, 238), outline=RED, width=3)
        txt(d, 1436, yy+26, clean_k(a["name"]), KUFI_B(24), RED, anchor="ra")
        ly = yy + 54
        for ln in lines:
            txt(d, 1436, ly, ln, NASKH(fsize), DARK, anchor="ra"); ly += lh
        yy += bh + 10
    by = yy + 6
    section_title(d, 1460, by, "الجرح والتعديل", TEAL2)
    section_title(d, 730, by, "معلومات سريعة", TEAL2)
    gy = by + 56
    rrect(d, (756, gy, 1436, gy+64), 12, fill=(250, 243, 222), outline=GOLD, width=3)
    q = "قال ابن حجر في التقريب ـ " + clean_k(r["rank"])
    txt(d, 1420, gy+32, q, fit(d, q, 22, 640, 13), TEAL, anchor="rm")
    lines = wrap(d, r["jarh"], NASKH(23), 690)[:jarh_max]
    ly = gy + 84
    for ln in lines:
        txt(d, 1436, ly, ln, NASKH(23), DARK, anchor="ra"); ly += 29
    rows = [("المولد", r["birth"]), ("الوفاة", r["death"] + " ـ " + r["city"]),
            ("العمر", r["age"]), ("حديثه", r["hadith"])]
    ry = gy
    for k, v in rows:
        txt(d, 716, ry+15, k, KUFI_B(22), TEAL, anchor="rm")
        vlines = wrap(d, v, NASKH(22), 460)[:hadith_max if k == "حديثه" else 2]
        vy = ry
        for ln in vlines:
            txt(d, 566, vy+15, ln, NASKH(22), DARK, anchor="rm"); vy += 29
        ry += max(40, vy - ry + 6)
    # places strip
    py = max(ly, ry) + 12
    pl = "رحلته وأماكنه   " + "،  ".join(r["places"])
    plines = wrap(d, pl, NASKH(23), 1360)
    if places_lines == 1 or len(plines) == 1:
        rrect(d, (40, py, 1460, py+54), 14, fill=LIGHT, outline=GOLD, width=3)
        txt(d, 1436, py+27, pl, fit(d, pl, 23, 1360, 14), DARK, anchor="rm")
        cy2 = py + 72
    else:
        plines = wrap(d, pl, NASKH(20), 1360)[:2]
        rrect(d, (40, py, 1460, py+84), 14, fill=LIGHT, outline=GOLD, width=3)
        ly2 = py + 16
        for ln in plines:
            txt(d, 1436, ly2, ln, NASKH(20), DARK, anchor="ra"); ly2 += 28
        cy2 = py + 102
    txt(d, 1460, cy2, "أشهر سلسلة يمر بها ـ " + r["chain_title"], KUFI_B(24), TEAL, anchor="ra")
    chain = r["chain"]; n = len(chain)
    bw = (1420 - (n-1)*46) // n; byy = cy2 + 44
    for i, cname in enumerate(chain):
        x1 = 1460 - i*(bw+46); x0 = x1 - bw
        hi = (i == r["hi"])
        rrect(d, (x0, byy, x1, byy+56), 24, fill=GOLD if hi else TEAL2, outline=GOLD, width=3)
        chain_label(d, (x0+x1)//2, byy+28, cname, bw-16)
        if i < n-1:
            ax = x0 - 23
            d.polygon([(ax+13, byy+28), (ax-15, byy+16), (ax-15, byy+40)], fill=GOLD)
    path = os.path.join(outdir, f"{r['n']:03d}.png")
    img.save(path)
    return path

def sec(d, y, title, color=TEAL2):
    section_title(d, 1460, y, title, color)
    return y + 58

def para(d, y, s, width=1380, size=26, lh=40, maxlines=8, color=DARK, bold=False):
    fnt = NASKH_B(size) if bold else NASKH(size)
    for ln in wrap(d, s, fnt, width)[:maxlines]:
        txt(d, 1436, y + size // 2, ln, fnt, color, anchor="rm"); y += lh
    return y + 8

def render_details(r, outdir):
    # Tall canvas: long jarh/alerts can push the chain below 2100; crop to fit at the end.
    img = Image.new("RGB", (W, 2800), CREAM); d = ImageDraw.Draw(img, "RGBA")
    d.rectangle((0, 0, W, 218), fill=TEAL)
    for i in range(11):
        star(d, 50 + i*145, 28 + (i % 2)*155, 24, (255, 255, 255, 20))
    d.ellipse((30, 46, 140, 156), fill=GOLD)
    txt(d, 85, 92, str(r["n"]), KUFI_B(44), WHITE, anchor="mm")
    txt(d, 85, 133, "ترجمة", KUFI(17), WHITE, anchor="mm")
    ns = fit(d, clean_k(r["name"]), 56, 1060, 36)
    txt(d, 1445, 48, clean_k(r["name"]), ns, WHITE, anchor="ra")
    ky = header_full(d, r)
    txt(d, 1445, ky, f"الكنية {r['kunya']}  ـ  {r['tabaqa']}  ـ  الوفاة {r['death']}  ـ  الصفحة الثانية: الترجمة المفصلة", KUFI_B(24), (240, 205, 110), anchor="ra")
    y = 244
    # rank verbatim strip
    y = sec(d, y, "رتبته بلفظ ابن حجر في تقريب التهذيب")
    rrect(d, (40, y, 1460, y+66), 12, fill=(250, 243, 222), outline=GOLD, width=3)
    txt(d, 1436, y+33, clean_k(r["rank"]), fit(d, clean_k(r["rank"]), 27, 1360, 15), TEAL, anchor="rm")
    y += 84
    # jarh full
    y = sec(d, y, "أقوال أئمة الجرح والتعديل فيه")
    y = para(d, y, r["jarh"], maxlines=7)
    # hadith
    y = sec(d, y, "حديثه ومصنفاته ومواضع روايته")
    y = para(d, y, r["hadith"], maxlines=3)
    # info line
    info = f"المولد {r['birth']}  ـ  الوفاة {r['death']}  ـ  العمر {r['age']}  ـ  بلده وموطنه {r['city']}"
    y = para(d, y, info, maxlines=2, bold=True)
    # two-column lists
    y0 = y
    section_title(d, 1460, y0, "شيوخه ـ روى عنهم", TEAL2)
    section_title(d, 730, y0, "تلاميذه ـ رووا عنه", TEAL2)
    y = y0 + 56
    for side, items in ((0, r["shuyukh"]), (1, r["talamid"])):
        yy = y
        xr = 1436 if side == 0 else 706
        for it in items[:6]:
            col, label = STATUS[it["status"]]
            d.ellipse((xr-16, yy+4, xr, yy+20), fill=col)
            line = clean_k(it["name"]) + "  ـ  " + it["death"] + "  ـ  " + label
            txt(d, xr-28, yy+13, line, fit(d, line, 22, 640, 13), DARK, anchor="rm")
            yy += 40
    y = y + 6*40 + 10
    # aqran
    if r["aqran"]:
        y = sec(d, y, "أقرانه من طبقته")
        y = para(d, y, "،  ".join(clean_k(a) for a in r["aqran"]), maxlines=2)
    # alerts full
    if r["alerts"]:
        y = sec(d, y, "تنبيهات اللقاء والإرسال والتدليس ـ كاملة", RED)
        for a in r["alerts"][:5]:
            txt(d, 1436, y+14, clean_k(a["name"]), KUFI_B(23), RED, anchor="rm"); y += 32
            y = para(d, y, a["note"], size=23, lh=34, maxlines=2)
    # places
    y = sec(d, y, "رحلته وأماكنه")
    y = para(d, y, "،  ".join(r["places"]), maxlines=2)
    # chain
    txt(d, 1460, y+20, "أشهر سلسلة يمر بها ـ " + r["chain_title"], KUFI_B(24), TEAL, anchor="ra")
    chain = r["chain"]; n = len(chain)
    bw = (1420 - (n-1)*46) // n; byy = y + 64
    for i, cname in enumerate(chain):
        x1 = 1460 - i*(bw+46); x0 = x1 - bw
        hi = (i == r["hi"])
        rrect(d, (x0, byy, x1, byy+56), 24, fill=GOLD if hi else TEAL2, outline=GOLD, width=3)
        chain_label(d, (x0+x1)//2, byy+28, cname, bw-16)
        if i < n-1:
            ax = x0 - 23
            d.polygon([(ax+13, byy+28), (ax-15, byy+16), (ax-15, byy+40)], fill=GOLD)
    end_y = byy + 56
    txt(d, 750, end_y + 30, "رجال إسناد الحديث بالخرائط الذهنية الشبكية ـ مصادر الترجمة: تهذيب الكمال للمزي وتقريب التهذيب لابن حجر وتهذيب التهذيب والسير", KUFI(19), GREY, anchor="mm")
    final_h = max(H, end_y + 60)
    img = img.crop((0, 0, W, final_h))
    path = os.path.join(outdir, f"{r['n']:03d}b.png")
    img.save(path)
    return path

# ---------------- front pages ----------------
def base_page(title, subtitle=None):
    img = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(img, "RGBA")
    d.rectangle((0, 0, W, 170), fill=TEAL)
    for i in range(11):
        star(d, 50 + i*145, 25 + (i % 2)*110, 22, (255, 255, 255, 20))
    txt(d, 1445, 48, title, fit(d, title, 44, 1300, 30), WHITE, anchor="ra")
    if subtitle:
        txt(d, 1445, 128, subtitle, NASKH(26), (240, 205, 110), anchor="ra")
    return img, d

def render_cover(outdir):
    img = Image.new("RGB", (W, H), TEAL); d = ImageDraw.Draw(img, "RGBA")
    for i in range(40):
        star(d, (i*197) % W, (i*331) % H, 26, (255, 255, 255, 14))
    star(d, 750, 560, 300, GOLD); star(d, 750, 560, 225, TEAL2); star(d, 750, 560, 150, GOLD)
    txt(d, 750, 520, "أطلس", KUFI_B(54), WHITE, anchor="mm")
    txt(d, 750, 592, "الرواة", KUFI_B(54), WHITE, anchor="mm")
    txt(d, 750, 950, "رجال إسناد الحديث", KUFI_B(84), WHITE, anchor="mm")
    txt(d, 750, 1050, "بالخرائط الذهنية الشبكية المعقدة", KUFI_B(48), (240, 205, 110), anchor="mm")
    for ln in wrap(d, "من لقي؟ ومن سمع منه؟ ومن عاصره ولم يلقه؟ ـ كل راوٍ في خريطة واحدة ترى فيها شيوخه وتلاميذه وأقرانه وتنبيهات الإرسال والتدليس، من الصحابة إلى أصحاب الكتب الستة", NASKH_B(32), 1150):
        pass
    yy = 1160
    for ln in wrap(d, "من لقي؟ ومن سمع منه؟ ومن عاصره ولم يلقه؟ كل راوٍ في خريطة واحدة ترى فيها شيوخه وتلاميذه وأقرانه وتنبيهات الإرسال والتدليس", NASKH_B(32), 1150):
        txt(d, 750, yy, ln, NASKH_B(32), WHITE, anchor="ma"); yy += 48
    rrect(d, (210, 1420, 1290, 1520), 20, outline=GOLD, width=4)
    txt(d, 750, 1470, "كل راوٍ في تقريب التهذيب ـ على صفحتين: خريطة شبكية وترجمة مفصلة", fit(d, "كل راوٍ في تقريب التهذيب ـ على صفحتين: خريطة شبكية وترجمة مفصلة", 30, 1020, 20), (240, 205, 110), anchor="mm")
    txt(d, 750, 1980, "المصادر: تهذيب الكمال للمزي • تقريب التهذيب لابن حجر • سير أعلام النبلاء للذهبي • الجرح والتعديل لابن أبي حاتم", KUFI(22), (255, 255, 255, 200), anchor="mm")
    txt(d, 750, 2030, "كتاب يُبنى على دفعات متتابعة حتى يكتمل أطلس كل رواة تقريب التهذيب ـ نحو 8800 راوٍ في أكثر من 17000 صفحة", KUFI(22), (255, 255, 255, 200), anchor="mm")
    p = os.path.join(outdir, "000_cover.png"); img.save(p); return p

def render_guide(outdir):
    img, d = base_page("كيف تقرأ هذه الخرائط؟", "دليل الأسهم والألوان والرموز ـ احفظه وستقرأ أي صفحة في ثوانٍ")
    yy = 230
    # legend arrows
    items = [
        (GREEN, False, False, "سهم أخضر متصل", "سماع ولقاء ثابت عند أهل الحديث: الراوي سمع من شيخه فعلًا، فالإسناد بينهما متصل"),
        (ORANGE, True, False, "سهم برتقالي متقطع", "مختلف في سماعه منه: خلاف مشهور بين النقاد ـ لا تحسمه، وارجع إلى التنبيه أسفل الصفحة"),
        (RED, False, True, "سهم أحمر بعلامة ✕", "لم يدركه أو لم تثبت روايته عنه: الرواية عنه مرسلة أو منقطعة، ولو عاصره في الزمن"),
        (GREY, True, False, "خط رمادي متقطع", "قرين في الطبقة نفسها: شاركه الشيوخ والعصر، وقد يروي أحدهما عن الآخر أحيانًا"),
    ]
    for color, dash, xm, t1, t2 in items:
        rrect(d, (60, yy, 1440, yy+128), 14, fill=WHITE, outline=color, width=3)
        arrow(d, (1330, yy+88), (1090, yy+88), color, dashed=dash, xmark=xm)
        txt(d, 1050, yy+40, t1, KUFI_B(27), color, anchor="ra")
        for ln in wrap(d, t2, NASKH(24), 950)[:2]:
            txt(d, 1050, yy+78, ln, NASKH(24), DARK, anchor="ra"); yy += 0
        yy += 148
    sections = [
        ("المعاصرة لا تكفي وحدها", "أن يعيش الراوي وشيخه في زمن واحد لا يعني أنه سمع منه؛ لا بد من ثبوت اللقاء والسماع. أكثر أخطاء الأسانيد تأتي من الخلط بين المعاصرة والسماع ـ ولهذا خُصص في كل صفحة صندوق أحمر لمن عاصرهم الراوي ولم يثبت سماعه منهم."),
        ("الإرسال", "أن يروي التابعي عن النبي ﷺ مباشرة ساقطًا الصحابي، أو يروي الراوي عمن لم يدركه. انظر صفحة سعيد بن المسيب: كل حديثه عن النبي ﷺ مرسل لأنه وُلد بعد وفاته، ومع ذلك فمراسيله أصح المراسيل عند كثير من الأئمة."),
        ("التدليس", "أن يروي المدلس عمن سمع منه ما لم يسمعه منه بلفظ محتمل كـ«عن». في هذا الكتاب تُعلَّم شيوخ المدلسين وتنبيهاتهم بعناية: كقتادة والأعمش والحسن البصري، فلا يُقبل من المدلس إلا ما صرح فيه بالسماع عند كثير من النقاد."),
        ("الطبقة", "جيل الرواة الذين تقاربوا في السن والأخذ عن الشيوخ. رتبنا الكتاب على طبقات ابن حجر الاثنتي عشرة في تقريب التهذيب: من الصحابة (الأولى) إلى صغار الآخذين عن تبع الأتباع (الثانية عشرة) وهم شيوخ أصحاب الكتب الستة."),
        ("رتبة الراوي وحكم النقاد", "لا أرقام ولا درجات ولا تقدير من عندنا في هذا الكتاب؛ الحكم على الراوي يُنقل بلفظه كما قاله أهل الحديث: رتبته عند ابن حجر بلفظ تقريب التهذيب في الشريط الذهبي، وأقوال أئمة الجرح والتعديل موثقة في صفحة ترجمته المفصلة التي تلي خريطته."),
        ("كيف تستعمل الصفحة في 30 ثانية؟", "انظر المركز لتعرف الراوي وطبقته ورتبته، ثم اصعد إلى الشيوخ ولاحظ ألوان الأسهم، ثم انزل إلى التلاميذ لتعرف من حمل حديثه، ثم اقرأ الصندوق الأحمر قبل أن تحكم على أي إسناد يمر بهذا الراوي، وختمًا تتبع السلسلة الذهبية أسفل الصفحة."),
    ]
    for t1, t2 in sections:
        txt(d, 1440, yy+24, t1, KUFI_B(28), TEAL, anchor="rm")
        yy += 52
        for ln in wrap(d, t2, NASKH(25), 1360):
            txt(d, 1440, yy+16, ln, NASKH(25), DARK, anchor="rm"); yy += 36
        yy += 18
    p = os.path.join(outdir, "000_guide.png"); img.save(p); return p

TABAQAT = [
    ("الأولى", "الصحابة", "أبو هريرة • عائشة • ابن عمر • أنس بن مالك"),
    ("الثانية", "كبار التابعين", "سعيد بن المسيب • الحسن البصري • عروة بن الزبير • القاسم بن محمد"),
    ("الثالثة", "الوسطى من التابعين", "نافع مولى ابن عمر • ابن سيرين • الشعبي • مجاهد بن جبر"),
    ("الرابعة", "طبقة تلي الوسطى ـ جل أخذهم عن كبار التابعين", "الزهري • قتادة • عمرو بن دينار • أبو الزناد"),
    ("الخامسة", "صغار التابعين ـ رأوا الواحد والاثنين من الصحابة", "الأعمش • هشام بن عروة • جعفر الصادق"),
    ("السادسة", "عاصروا الخامسة ولم يثبت لهم سماع من الصحابة", "ابن جريج • محمد بن إسحاق صاحب السيرة"),
    ("السابعة", "كبار أتباع التابعين", "مالك • سفيان الثوري • الأوزاعي • الليث بن سعد"),
    ("الثامنة", "الوسطى من أتباع التابعين", "سفيان بن عيينة • عبد الله بن وهب • وكيع بن الجراح"),
    ("التاسعة", "صغار أتباع التابعين", "الشافعي • يزيد بن هارون • أبو نعيم الفضل بن دكين"),
    ("العاشرة", "كبار الآخذين عن تبع الأتباع", "أحمد بن حنبل • علي بن المديني • يحيى بن معين"),
    ("الحادية عشرة", "الوسطى من الآخذين عن تبع الأتباع", "البخاري • مسلم • أبو حاتم الرازي • أبو زرعة الرازي"),
    ("الثانية عشرة", "صغار الآخذين عن تبع الأتباع ـ شيوخ أصحاب السنن", "أبو داود • الترمذي • النسائي • ابن ماجه"),
]
def render_tabaqat(outdir, narrators):
    img, d = base_page("خريطة الطبقات الكلية", "اثنتا عشرة طبقة عند ابن حجر في تقريب التهذيب ـ من وفاة النبي ﷺ 11 هـ إلى أصحاب الكتب الستة")
    yy = 215
    d.line((1330, yy, 1330, yy + 12*148), fill=GOLD, width=7)
    for i, (num, name, ex) in enumerate(TABAQAT):
        cy = yy + i*148 + 62
        d.ellipse((1330-20, cy-20, 1330+20, cy+20), fill=TEAL, outline=GOLD, width=4)
        txt(d, 1330, cy, str(i+1), KUFI_B(22), WHITE, anchor="mm")
        rrect(d, (60, yy + i*148, 1260, yy + i*148 + 124), 14, fill=WHITE if i % 2 == 0 else LIGHT, outline=TEAL2, width=2)
        txt(d, 1228, yy + i*148 + 36, f"الطبقة {num}: {name}", KUFI_B(26), TEAL, anchor="ra")
        txt(d, 1228, yy + i*148 + 84, "من رواة هذا الكتاب: " + ex, NASKH(24), DARK, anchor="ra")
    p = os.path.join(outdir, "000_tabaqat.png"); img.save(p); return p

CHAINS = [
    ("السلسلة الذهبية ـ أصح الأسانيد عند البخاري", ["النبي ﷺ", "ابن عمر", "نافع", "مالك", "الشافعي", "أحمد"], "قال البخاري: أصح الأسانيد كلها مالك عن نافع عن ابن عمر"),
    ("أصح أسانيد المدينة الزهرية", ["النبي ﷺ", "أبو هريرة", "أبو سلمة", "الزهري", "مالك"], "يدور عليها أكثر حديث أهل المدينة في الموطأ والصحيحين"),
    ("سلسلة ابن مسعود ـ أصح أسانيد الكوفة", ["النبي ﷺ", "ابن مسعود", "علقمة", "إبراهيم النخعي", "الأعمش", "أبو معاوية"], "سلسلة فقه الكوفة وحديثها جيلًا بعد جيل"),
    ("سلسلة أهل البصرة", ["النبي ﷺ", "أنس بن مالك", "قتادة", "شعبة", "غندر"], "قتادة عن أنس أصل رواية البصريين، وشعبة أول من فتش عن الرجال بالعراق"),
    ("سلسلة أهل اليمن ـ صحيفة همام", ["النبي ﷺ", "أبو هريرة", "همام بن منبه", "معمر", "عبد الرزاق"], "صحيفة همام من أقدم ما كُتب من الحديث، وأخرج البخاري ومسلم كثيرًا منها بهذا الطريق"),
    ("سلسلة أهل مكة", ["النبي ﷺ", "جابر بن عبد الله", "عمرو بن دينار", "سفيان بن عيينة"], "قال ابن عيينة: عمرو بن دينار أعلم الناس بحديث جابر"),
]
def render_chains(outdir):
    img, d = base_page("خريطة السلاسل الذهبية وأصح الأسانيد", "سلاسل يدور عليها حديث الأمصار ـ كل حلقة فيها لها صفحة خريطة كاملة في هذا الكتاب")
    yy = 225
    for title, chain, note in CHAINS:
        txt(d, 1440, yy+22, title, KUFI_B(27), TEAL, anchor="rm")
        n = len(chain); bw = (1420 - (n-1)*46) // n; byy = yy + 52
        for i, cname in enumerate(chain):
            x1 = 1460 - i*(bw+46); x0 = x1 - bw
            rrect(d, (x0, byy, x1, byy+66), 28, fill=GOLD if i in (0, n-1) else TEAL2, outline=GOLD, width=3)
            txt(d, (x0+x1)//2, byy+33, clean_k(cname), fit(d, clean_k(cname), 22, bw-16, 13), WHITE, anchor="mm")
            if i < n-1:
                ax = x0 - 23
                d.polygon([(ax+13, byy+33), (ax-15, byy+21), (ax-15, byy+45)], fill=GOLD)
        txt(d, 1440, byy+96, note, NASKH(23), DARK, anchor="ra")
        yy += 300
    p = os.path.join(outdir, "000_chains.png"); img.save(p); return p

def main():
    import glob as _glob
    root = os.path.expanduser("~/workspace/rijal_isnad")
    data = []
    for f in sorted(_glob.glob(os.path.join(root, "data", "batch*.json"))):
        # ملفات الأجزاء *_part*.json ملفات عمل وسيطة فقط؛ لا تُصيَّر أبدًا.
        # الراوي المؤجل (مثل 640 في batch40_partA.json) يبقى خارج الملف
        # المدموج عمدًا بموجب v3.1، فلو قُرئ الجزء لتسرب إلى الكتاب.
        if "_part" in os.path.basename(f):
            continue
        _d = json.load(open(f))
        if isinstance(_d, list):
            data.extend(_d)
    seen = set(); uniq = []
    for r in sorted(data, key=lambda x: x["n"]):
        if r["n"] in seen: continue
        seen.add(r["n"]); uniq.append(r)
    data = uniq
    outdir = os.path.join(root, "pages"); os.makedirs(outdir, exist_ok=True)
    fronts = [render_cover(outdir), render_guide(outdir), render_tabaqat(outdir, data), render_chains(outdir)]
    pages = []
    for r in data:
        pages.append(render_narrator(r, outdir))
        pages.append(render_details(r, outdir))
        print("rendered", r["n"], r["name"])
    allp = fronts + pages
    pdf = os.path.join(root, "pdf", "rijal_isnad_cumulative.pdf")
    phone = os.path.join(root, "pdf", "rijal_isnad_phone.pdf")
    build_pdf_chunked(allp, pdf, thumb=None, resolution=150.0, quality=None)
    build_pdf_chunked(allp, phone, thumb=(900, 1273), resolution=110.0, quality=82)
    print("PDF:", pdf, "pages:", len(allp), "narrators:", len(data))

def build_pdf_chunked(page_paths, out_pdf, thumb, resolution, quality):
    """Assemble a PDF in 40-page chunks to bound memory, then merge with pypdf."""
    from pypdf import PdfWriter, PdfReader
    CH = 40
    parts = []
    for s in range(0, len(page_paths), CH):
        ims = []
        for p in page_paths[s:s+CH]:
            im = Image.open(p).convert("RGB")
            if thumb:
                im.thumbnail(thumb)
            ims.append(im)
        part = out_pdf + f".part{s//CH}.pdf"
        kw = dict(save_all=True, append_images=ims[1:], resolution=resolution)
        if quality:
            kw["quality"] = quality
        ims[0].save(part, **kw)
        for im in ims:
            im.close()
        parts.append(part)
    w = PdfWriter()
    for part in parts:
        r = PdfReader(part)
        for pg in r.pages:
            w.add_page(pg)
    with open(out_pdf, "wb") as fh:
        w.write(fh)
    for part in parts:
        os.remove(part)

if __name__ == "__main__":
    main()
