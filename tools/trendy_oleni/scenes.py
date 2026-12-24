# ================= «Почему у оленей синие глаза зимой» — scenes =================
def _st(x): return x.lower().replace('ё', 'е').strip('.,?!:«»—')
def T(sub, n=0):
    s = _st(sub)
    hits = [w for w in WORDS if _st(w['text']) == s] or [w for w in WORDS if s in _st(w['text'])]
    return hits[n]['start']
def WI(sub, n=0):
    s = _st(sub)
    idx = [i for i, w in enumerate(WORDS) if _st(w['text']) == s] or [i for i, w in enumerate(WORDS) if s in _st(w['text'])]
    return idx[n]
def PREV(sub, n=0, k=1):
    return WORDS[WI(sub, n) - k]['start']

KEYS = {'ОЛЕНЕЙ', 'ГЛАЗА', 'ЦВЕТ.', 'ЗОЛОТЫЕ,', 'СИНИМИ.', 'ЗЕРКАЛЕ', 'СЕТЧАТКОЙ.', 'ЕЩЁ', 'РАЗ', 'ВТОРОЙ', 'ШАНС',
        'АРКТИКЕ', 'ЗОЛОТОЕ', 'ОБРАТНО.', 'ПОЛУТЬМА.', 'ЗРАЧОК', 'ОТКРЫТ,', 'ДАВЛЕНИЕ', 'СЖИМАЮТСЯ', 'СИНИЙ.',
        'СИНЕЕ', 'БОЛЬШЕ', 'СВЕТА', 'ЦЕНА', 'РАЗМЫТЕЕ.', 'НОРВЕГИИ', 'ЛОНДОНА.', 'УЛЬТРАФИОЛЕТ.', 'ВОЛК', 'ЯГЕЛЬ',
        'ТЁМНЫЕ', 'ПЯТНА.', 'ФАРЫ.', 'ГЛАЗА?', 'КОММЕНТАРИЯХ!'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B')
FUR = hexc('#8A5A3A'); FUR2 = hexc('#6E4529'); FURL = hexc('#E8D2B0'); ANT = hexc('#D9C29A'); HOOF = hexc('#2A1E16')
GOLD = hexc('#E8B23C'); ICE = hexc('#3FA0E8'); SNOW = hexc('#EEF3F7'); SNOW2 = hexc('#D3DEE8')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI1 = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
SCI2 = dict(top=hexc('#F2EFE8'), pants=hexc('#4A3F3A'), shoes=hexc('#151515'), shirt=hexc('#4FA36B'), tie=hexc('#2F3A4F'), hair=hexc('#5A3A22'))

def mixc(a, b, k):
    return tuple(lerp(a[i], b[i], clamp(k)) for i in range(3)) + (1.0,)

def antler(ctx, side, s=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, ANT); ctx.set_line_width(22*s)
    ctx.move_to(side*60, -110); ctx.curve_to(side*110, -200, side*170, -260, side*190, -360); ctx.stroke()
    for (u, dx, dy) in ((0.35, 70, -40), (0.6, 80, -20), (0.85, 40, -70)):
        bx = lerp(side*60, side*190, u); by = lerp(-110, -360, u)
        ctx.move_to(bx, by); ctx.line_to(bx + side*dx*0.2, by + dy*1.2 - 30); ctx.stroke()
    ctx.set_line_width(18*s)
    ctx.move_to(side*95, -170); ctx.line_to(side*40, -240); ctx.stroke()

def reindeer(ctx, x, y, s, eye=GOLD, look=(0, 0), glow=0.0, blink=False, smile=0.0, squint=0.0, nose=None, body=True):
    """front-facing reindeer, feet at (x, y). head centre at local (0, -560)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if body:
        setc(ctx, (0, 0, 0, 0.22)); ellipse(ctx, 0, 0, 230, 34); ctx.fill()
        for dx in (-150, -70, 70, 150):
            c = FUR2 if abs(dx) == 70 else FUR
            setc(ctx, c); rrect(ctx, dx - 26, -260, 52, 255, 22); ctx.fill()
            setc(ctx, HOOF); rrect(ctx, dx - 30, -30, 60, 32, 12); ctx.fill()
        setc(ctx, FUR); ellipse(ctx, 0, -300, 210, 150); ctx.fill()
        setc(ctx, FURL); ellipse(ctx, 0, -330, 95, 110); ctx.fill()
        setc(ctx, FUR); rrect(ctx, -70, -480, 140, 160, 50); ctx.fill()
        setc(ctx, FURL); ctx.move_to(-55, -420); ctx.line_to(55, -420); ctx.line_to(0, -330); ctx.close_path(); ctx.fill()
    ctx.translate(0, -560)
    antler(ctx, -1); antler(ctx, 1)
    # ears
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd*125, -40); ctx.rotate(sd*0.5)
        setc(ctx, FUR); ellipse(ctx, sd*40, 0, 60, 26); ctx.fill()
        setc(ctx, hexc('#E8A08A')); ellipse(ctx, sd*44, 0, 38, 12); ctx.fill()
        ctx.restore()
    setc(ctx, FUR); circle(ctx, 0, 0, 140); ctx.fill()
    # muzzle
    setc(ctx, FURL); ellipse(ctx, 0, 85, 88, 66); ctx.fill()
    setc(ctx, nose if nose else HOOF); ellipse(ctx, 0, 52, 34, 24); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); ellipse(ctx, -10, 44, 10, 6); ctx.fill()
    my = 108
    setc(ctx, hexc('#5a1a1a'))
    if smile > 0:
        ctx.move_to(-30, my - 4); ctx.curve_to(-14, my + 22*smile, 14, my + 22*smile, 30, my - 4); ctx.close_path(); ctx.fill()
    else:
        ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(-20, my); ctx.line_to(20, my); ctx.stroke()
    # eyes
    lx, ly = look
    for ex in (-58, 58):
        ey = -18
        if glow > 0:
            g = cairo.RadialGradient(ex, ey, 0, ex, ey, 120)
            g.add_color_stop_rgba(0, eye[0], eye[1], eye[2], 0.75*glow); g.add_color_stop_rgba(1, eye[0], eye[1], eye[2], 0)
            ctx.set_source(g); circle(ctx, ex, ey, 120); ctx.fill()
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, ey, 44, 48 if not blink else 5); ctx.fill()
        if not blink:
            setc(ctx, eye); circle(ctx, ex + lx*12, ey + ly*12, 26); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*14, ey + ly*14, 10); ctx.fill()
            setc(ctx, (1, 1, 1, 0.9)); circle(ctx, ex + lx*12 - 9, ey + ly*12 - 10, 6); ctx.fill()
        if squint > 0:
            setc(ctx, FUR); ctx.rectangle(ex - 50, ey - 54, 100, 54*squint); ctx.fill()
    ctx.restore()

def snowfall(ctx, t, n=40, a=0.8, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(-100, 1180); sp = rnd.uniform(60, 140); r = rnd.uniform(5, 12)
        y = (rnd.uniform(0, 2200) + t*sp) % 2200 - 140
        x = x0 + math.sin(t*1.3 + i)*20
        setc(ctx, (1, 1, 1, a)); circle(ctx, x, y, r); ctx.fill()

def winter_bg(ctx, t, moon=True):
    sky(ctx, '#1B2340', '#34406A', -400, 1300)
    rnd = random.Random(7)
    for i in range(50):
        x = rnd.uniform(0, 1080); y = rnd.uniform(-100, 1000); tw = 0.5 + 0.5*math.sin(t*3 + i)
        setc(ctx, (1, 1, 1, 0.35 + 0.4*tw)); circle(ctx, x, y, rnd.uniform(2, 5)); ctx.fill()
    if moon:
        setc(ctx, hexc('#F4EBC8')); circle(ctx, 850, 260, 80); ctx.fill()
        setc(ctx, hexc('#1E2747')); circle(ctx, 885, 240, 72); ctx.fill()
    setc(ctx, SNOW2); ctx.move_to(-200, 1180); ctx.curve_to(200, 1080, 600, 1200, 1300, 1100); ctx.line_to(1300, 2400); ctx.line_to(-200, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, SNOW); ctx.rectangle(-200, 1330, 1500, 1100); ctx.fill()

def summer_bg(ctx, t, sunx=830, suny=300):
    sky(ctx, '#8FD0F0', '#E6F4E0', -400, 1300)
    g = cairo.RadialGradient(sunx, suny, 0, sunx, suny, 300); g.add_color_stop_rgba(0, 1, 0.9, 0.4, 0.5); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
    ctx.set_source(g); circle(ctx, sunx, suny, 300); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, sunx, suny, 90); ctx.fill()
    cloud(ctx, 80 + 10*t, 330, 0.8)
    setc(ctx, hexc('#7CB86A')); ctx.move_to(-200, 1180); ctx.curve_to(200, 1090, 600, 1200, 1300, 1110); ctx.line_to(1300, 2400); ctx.line_to(-200, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5E9E52')); ctx.rectangle(-200, 1330, 1500, 1100); ctx.fill()

def eye_diagram(ctx, cx, cy, R, mcol, pupil=0.4, t=0.0, ray=-1.0, fibers=None, ray_col=YELLOW, ray_back=True, a=1.0):
    """cross-section of an eye: lens on the left, retina + mirror on the right"""
    ctx.save(); ctx.translate(cx, cy)
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, 10, 16, R + 30); ctx.fill()
    setc(ctx, hexc('#3A2A3A')); circle(ctx, 0, 0, R + 30); ctx.fill()           # outer wall
    # mirror band (right side, behind retina)
    setc(ctx, mcol); ctx.new_path(); ctx.arc(0, 0, R + 20, -1.15, 1.15); ctx.arc_negative(0, 0, R - 10, 1.15, -1.15); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 0, 0, R - 10); ctx.fill()             # eyeball
    setc(ctx, hexc('#F08AA0')); ctx.new_path(); ctx.arc(0, 0, R - 10, -1.1, 1.1); ctx.arc_negative(0, 0, R - 40, 1.1, -1.1); ctx.close_path(); ctx.fill()  # retina
    # cornea bulge + iris with pupil gap
    setc(ctx, hexc('#BFE3F2', 0.9)); ellipse(ctx, -R + 5, 0, 40, R*0.45); ctx.fill()
    gap = R*(0.12 + 0.3*pupil)
    setc(ctx, FUR2)
    rrect(ctx, -R + 20, -R*0.6, 34, R*0.6 - gap, 14); ctx.fill()
    rrect(ctx, -R + 20, gap, 34, R*0.6 - gap, 14); ctx.fill()
    setc(ctx, hexc('#E9DCC0', 0.95)); ellipse(ctx, -R + 95, 0, 36, R*0.32); ctx.fill()  # lens
    # light ray
    if ray >= 0:
        x0, x1, x2 = -R - 260, R - 25, -R - 200
        u1 = clamp(ray*2); ax = lerp(x0, x1, u1)
        arrow(ctx, x0, -20, ax, -20, ray_col, 20)
        if ray > 0.5 and ray_back:
            u2 = clamp((ray - 0.5)*2); bx = lerp(x1, x2, u2)
            arrow(ctx, x1, 30, bx, 30 + 40*u2, ray_col[:3] + (0.85,), 16)
        if 0.45 < ray < 0.7:
            k = 1 - abs(ray - 0.575)/0.125
            setc(ctx, (1, 1, 1, 0.8*k)); circle(ctx, x1 + 10, 0, 40*k + 10); ctx.fill()
    ctx.restore()

def fibers_box(ctx, x, y, w, h, gap, col):
    """magnified mirror: vertical collagen fibres; gap shrinks in winter"""
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, x - w/2 + 8, y - h/2 + 12, w, h, 30); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, x - w/2, y - h/2, w, h, 30); ctx.fill()
    ctx.save(); rrect(ctx, x - w/2 + 20, y - h/2 + 20, w - 40, h - 40, 18); ctx.clip()
    setc(ctx, hexc('#CFE6F5') if gap < 30 else hexc('#FFF0C8')); ctx.rectangle(x - w/2, y - h/2, w, h); ctx.fill()
    n = int((w - 40)/(16 + gap)) + 2
    total = n*(16 + gap); x0 = x - total/2
    setc(ctx, col)
    for i in range(n):
        rrect(ctx, x0 + i*(16 + gap), y - h/2 + 30, 16, h - 60, 8); ctx.fill()
    ctx.restore()

def gauge(ctx, x, y, r, k):
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, x + 6, y + 10, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(18)
    for a0, a1, c in ((math.pi*0.8, math.pi*1.4, GREEN), (math.pi*1.4, math.pi*1.8, YELLOW), (math.pi*1.8, math.pi*2.2, RED)):
        setc(ctx, c); ctx.new_path(); ctx.arc(x, y, r - 26, a0, a1); ctx.stroke()
    ang = math.pi*0.85 + k*math.pi*1.3
    setc(ctx, hexc('#222222')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(ang)*(r - 40), y + math.sin(ang)*(r - 40)); ctx.stroke()
    circle(ctx, x, y, 14); ctx.fill()

def wolf(ctx, x, y, s, col, eyes=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col)
    ellipse(ctx, 0, -150, 170, 80); ctx.fill()                                   # body
    for dx in (-120, -70, 70, 120): rrect(ctx, dx - 18, -150, 36, 150, 14); ctx.fill()
    ctx.move_to(-160, -170); ctx.curve_to(-260, -200, -300, -130, -280, -90); ctx.curve_to(-240, -140, -200, -140, -160, -130); ctx.close_path(); ctx.fill()  # tail
    circle(ctx, 170, -230, 75); ctx.fill()                                       # head
    ctx.move_to(200, -250); ctx.line_to(320, -215); ctx.line_to(200, -180); ctx.close_path(); ctx.fill()  # snout
    for ex in (130, 195):
        ctx.move_to(ex - 30, -280); ctx.line_to(ex, -350); ctx.line_to(ex + 25, -280); ctx.close_path(); ctx.fill()  # ears
    if eyes:
        setc(ctx, YELLOW); circle(ctx, 205, -245, 12); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, 208, -245, 5); ctx.fill()
    ctx.restore()

def lichen(ctx, x, y, s, col):
    setc(ctx, col)
    rnd = random.Random(int(x*7 + y))
    for i in range(9):
        circle(ctx, x + rnd.uniform(-70, 70)*s, y + rnd.uniform(-22, 10)*s, rnd.uniform(20, 34)*s); ctx.fill()

def xcross(ctx, x, y, s, k, col=RED):
    if k <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, col); ctx.set_line_width(30*s)
    ctx.move_to(x - 80*s, y - 80*s); ctx.line_to(lerp(x - 80*s, x + 80*s, clamp(k*2)), lerp(y - 80*s, y + 80*s, clamp(k*2))); ctx.stroke()
    if k > 0.5:
        ctx.move_to(x + 80*s, y - 80*s); ctx.line_to(lerp(x + 80*s, x - 80*s, clamp(k*2 - 1)), lerp(y - 80*s, y + 80*s, clamp(k*2 - 1))); ctx.stroke()

def eyecol(t):
    """seasonal eye colour used in the intro"""
    return mixc(GOLD, ICE, smooth((t - T('синими') + 0.3)/0.6))

# ---------- scenes ----------
def s1(ctx, t):  # hook: reindeer eyes change colour
    t0 = SC[0]; tg = T('глаза'); tc = T('меняют')
    z = 1.0 + 0.25*smooth((t - tg + 0.2)/0.8)
    cam(ctx, z, 540, lerp(960, 700, smooth((t - tg + 0.2)/0.8)), t)
    winter_bg(ctx, t)
    snowfall(ctx, t)
    # cycle colour while "меняют цвет"
    k = 0.5 + 0.5*math.sin((t - tc)*6) if t > tc else 0.0
    reindeer(ctx, 540, 1560, 1.25, eye=mixc(GOLD, ICE, k), look=(0, -0.1), glow=0.3*k,
             blink=(1.5 < t < 1.62))
    if t < tg:
        label(ctx, 540, 230, 'СЕКРЕТ ОЛЕНЕЙ', NAVY, t0 + 0.1, t, 64)
    else:
        label(ctx, 540, 360, 'ГЛАЗА МЕНЯЮТ ЦВЕТ?!', RED, tg, t, 60)

def s2(ctx, t):  # summer gold vs winter blue split
    t0 = SC[1]; tz = T('зиме') - 0.1
    cam(ctx, 1.0, 540, 960, t)
    ctx.save(); ctx.rectangle(-400, -400, 940, 2800); ctx.clip()
    summer_bg(ctx, t, 140, 600)
    reindeer(ctx, 300, 1500, 0.72, eye=GOLD, smile=0.6)
    ctx.restore()
    ctx.save(); ctx.rectangle(540, -400, 1000, 2800); ctx.clip()
    winter_bg(ctx, t, moon=False)
    snowfall(ctx, t, 20, 0.7, 5)
    if t > tz: reindeer(ctx, 790, 1500, 0.72, eye=ICE, glow=0.3, smile=0.3)
    ctx.restore()
    setc(ctx, WHITE); ctx.rectangle(534, -400, 12, 2800); ctx.fill()
    label(ctx, 290, 260, 'ЛЕТО', ORANGE, t0 + 0.05, t, 64)
    label(ctx, 790, 260, 'ЗИМА', NAVY, tz, t, 64)
    label(ctx, 290, 420, 'ЗОЛОТЫЕ', ORANGE, T('золотые'), t, 50)
    label(ctx, 790, 420, 'СИНИЕ', BLUE, T('синими'), t, 50)

def s3(ctx, t):  # the mirror behind the retina; light passes twice
    t0 = SC[2]; tl = T('свет'); to = T('отражается'); tv = T('второй')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    ray = clamp((t - tl)/(to - tl + 0.6)) if t > tl else -1
    if t > tv: ray = 1.0
    eye_diagram(ctx, 620, 860, 330, GOLD, 0.4, t, ray=ray)
    label(ctx, 760, 330, 'СЕТЧАТКА', hexc('#C96A80'), T('сетчаткой') - 0.2, t, 46, 870, 700)
    label(ctx, 820, 1330, 'ЗЕРКАЛО', ORANGE, T('зеркале'), t, 50, 960, 1050)
    if t > tv: pop_card(ctx, 540, 1690, 760, 130, tv, t, 'ВТОРОЙ ШАНС!', RED)

def s4(ctx, t):  # arctic summer: sun doesn't set, gold mirror throws light back
    t0 = SC[3]; tz = T('золотое')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    ang = (t - t0)*0.9
    summer_bg(ctx, t, 540 + 330*math.cos(ang), 330 + 70*math.sin(ang))
    reindeer(ctx, 540, 1640, 0.85, eye=GOLD, squint=0.35, look=(0.3, -0.4))
    if t < tz: label(ctx, 540, 640, 'СОЛНЦЕ НЕ САДИТСЯ', ORANGE, t0 + 0.1, t, 52)
    if t > tz:
        k = popin(t, tz)
        ctx.save(); ctx.translate(540, 520); ctx.scale(k*0.5, k*0.5)
        setc(ctx, WHITE); rrect(ctx, -600, -420, 1200, 840, 60); ctx.fill()
        ray = clamp((t - tz)/1.4)
        eye_diagram(ctx, 140, 0, 300, GOLD, 0.15, t, ray=ray)
        ctx.restore()
    if t > T('обратно') - 0.2: burst(ctx, 860, 860, 0.6, T('обратно') - 0.2, t, 'ЛИШНЕЕ — ВОН', ORANGE, 1.5, 80)

def s5(ctx, t):  # polar night: pupil open, pressure up, fibres squeeze, mirror turns blue
    t0 = SC[4]; tp = T('зрачок'); td = T('давление'); tv = T('волокна'); ts = T('синий')
    cam(ctx, 1.0, 540, 960, t)
    if t < tp - 0.1:
        winter_bg(ctx, t); snowfall(ctx, t, 30)
        reindeer(ctx, 540, 1560, 1.0, eye=GOLD, look=(-0.2, 0))
        label(ctx, 540, 640, 'МЕСЯЦЫ ПОЛУТЬМЫ', NAVY, t0 + 0.1, t, 56)
        return
    bg_lab(ctx, '#1E2747', '#141A30')
    kc = smooth((t - tv - 0.3)/(ts - tv + 0.2))
    mcol = mixc(GOLD, ICE, kc)
    pupil = 0.4 + 0.6*smooth((t - tp)/0.6)
    eye_diagram(ctx, 560, 640, 270, mcol, pupil, t)
    label(ctx, 300, 250, 'ЗРАЧОК ОТКРЫТ', NAVY, tp, t, 44)
    if t > td:
        gauge(ctx, 250, 1180, 140, smooth((t - td)/1.0))
        label(ctx, 250, 1390, 'ДАВЛЕНИЕ', RED, td, t, 42)
    if t > tv:
        gap = lerp(40, 6, kc)
        k = popin(t, tv)
        ctx.save(); ctx.translate(760, 1220); ctx.scale(k, k)
        fibers_box(ctx, 0, 0, 440, 300, gap, mcol)
        ctx.restore()
        label(ctx, 760, 1430, 'ВОЛОКНА', NAVY, tv, t, 42)
    if t > ts: burst(ctx, 820, 420, 0.6, ts, t, 'СИНИЙ!', BLUE, 1.6, 90)

def s6(ctx, t):  # blue mirror catches more light, but picture is blurrier
    t0 = SC[5]; tc = T('цена')
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    def panel(px, bright, blur, title, col, t_in):
        if t < t_in: return
        k = popin(t, t_in)
        ctx.save(); ctx.translate(px, 820); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -230, -330, 460, 660, 40); ctx.fill()
        ctx.save(); rrect(ctx, -205, -305, 410, 520, 26); ctx.clip()
        top = '#0E1222' if bright < 0.5 else '#3A5A8C'; bot = '#1A2238' if bright < 0.5 else '#B9CCE0'
        g = cairo.LinearGradient(0, -305, 0, 215); g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
        ctx.set_source(g); ctx.rectangle(-205, -305, 410, 520); ctx.fill()
        sc = hexc('#20283C') if bright < 0.5 else SNOW
        setc(ctx, sc); ctx.rectangle(-205, 90, 410, 130); ctx.fill()
        offs = [(0, 0)] if blur == 0 else [(-9, 0), (9, 0), (0, -7), (0, 7), (0, 0)]
        for ox, oy in offs:
            a = 1.0 if blur == 0 else 0.32
            wc = hexc('#2A2E3A', a) if bright < 0.5 else hexc('#6A6E78', a)
            ctx.save(); ctx.translate(ox, oy); wolf(ctx, -10, 120, 0.6, wc, eyes=False); ctx.restore()
        ctx.restore()
        mtext(ctx, title, 0, 290, 46, col)
        ctx.restore()
    panel(290, 0.2, 0, 'ОБЫЧНО', GREY if 'GREY' in globals() else NAVY, t0 + 0.1)
    panel(790, 1.0, 1, 'СИНЕЕ ЗЕРКАЛО', BLUE, T('больше') - 0.1)
    label(ctx, 540, 260, 'БОЛЬШЕ СВЕТА', ORANGE, T('больше') - 0.1, t, 56)
    if t > tc: pop_card(ctx, 540, 1330, 760, 210, tc, t, 'ЦЕНА:', NAVY, 'ЧУТЬ РАЗМЫТЕЕ', RED)

def s7(ctx, t):  # scientists from Norway and London
    t0 = SC[6]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    eye_diagram(ctx, 540, 600, 200, ICE, 0.9, t)
    person(ctx, 260, 1560, 0.68, SCI1, dict(smile=0.6, look=(0.6, -0.4), la=(15, 10), ra=(150, 30)))
    person(ctx, 820, 1560, 0.68, SCI2, dict(smile=0.6, look=(-0.6, -0.4), la=(150, 30), ra=(15, 10)))
    label(ctx, 260, 1660, 'НОРВЕГИЯ', NAVY, T('норвегии'), t, 46)
    label(ctx, 820, 1660, 'ЛОНДОН', RED, T('лондона'), t, 46)
    label(ctx, 540, 230, 'ДОКАЗАНО', GREEN, T('доказали'), t, 60)

def s8(ctx, t):  # UV vision: wolf and lichen are dark spots on snow
    t0 = SC[7]; tw = T('волк'); tt = T('тёмные')
    cam(ctx, 1.0, 540, 960, t)
    uv = smooth((t - T('ультрафиолет') - 0.2)/0.6)
    top = mixc(hexc('#9FC6E8'), hexc('#6A4FB0'), uv); bot = mixc(SNOW, hexc('#D8D0F0'), uv)
    g = cairo.LinearGradient(0, -400, 0, 1100); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-400, -400, 1900, 1500); ctx.fill()
    snowc = mixc(SNOW, hexc('#F2EEFF'), uv)
    setc(ctx, snowc); ctx.rectangle(-400, 1000, 1900, 1500); ctx.fill()
    reindeer(ctx, 210, 1400, 0.55, eye=ICE, look=(0.8, 0.2), glow=0.3*uv, blink=(0.9 < ((t - t0) % 2.6) < 1.02))
    dk = smooth((t - tt + 0.1)/0.4)
    wcol = mixc(mixc(hexc('#E9E6E0'), hexc('#2A2236'), uv*dk), hexc('#2A2236'), dk*uv)
    lcol = mixc(mixc(hexc('#E8E4C8'), hexc('#2A2236'), dk*uv), hexc('#2A2236'), dk*uv)
    if t > tw - 0.15:
        k = smooth((t - tw + 0.15)/0.4)
        wolf(ctx, lerp(1400, 660, k), 1260, 0.7, wcol)
    if t > T('ягель') - 0.1:
        for (lx, ly) in ((470, 1420), (880, 1400)):
            lichen(ctx, lx, ly, 1.0*popin(t, T('ягель') - 0.1), lcol)
    if uv > 0:
        label(ctx, 540, 250, 'УЛЬТРАФИОЛЕТ', hexc('#6A4FB0'), T('ультрафиолет'), t, 58)
    else:
        label(ctx, 540, 250, 'А ЕЩЁ…', NAVY, t0 + 0.05, t, 58)
    if t > tt: pop_card(ctx, 540, 450, 700, 130, tt, t, 'ТЁМНЫЕ ПЯТНА!', hexc('#2A2236'))
    label(ctx, 700, 860, 'ВОЛК', NAVY, tw, t, 46)
    label(ctx, 700, 1700, 'ЯГЕЛЬ', GREEN, T('ягель'), t, 46)

def s9(ctx, t):  # no need for a glowing nose: own headlights
    t0 = SC[8]; tn = T('нужен'); tf = T('фары')
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    winter_bg(ctx, t)
    snowfall(ctx, t, 30)
    gl = smooth((t - tf + 0.2)/0.4)
    if gl > 0:
        for ex in (-58, 58):
            x = 540 + ex*1.15; y = 1560 - 560*1.15 - 18*1.15
            g = cairo.LinearGradient(x, y, x, y + 900)
            g.add_color_stop_rgba(0, ICE[0], ICE[1], ICE[2], 0.45*gl); g.add_color_stop_rgba(1, ICE[0], ICE[1], ICE[2], 0)
            ctx.set_source(g); ctx.move_to(x - 20, y); ctx.line_to(x + 20, y); ctx.line_to(x + ex*3 + 260, y + 900); ctx.line_to(x + ex*3 - 260, y + 900); ctx.close_path(); ctx.fill()
    nose = RED if t < tn + 0.6 else None
    reindeer(ctx, 540, 1560, 1.15, eye=ICE, glow=0.25 + 0.7*gl, smile=0.7 if t > tf else 0.0, nose=nose)
    if t > tn - 0.1:
        k = clamp((t - tn + 0.1)/0.4)
        xcross(ctx, 540, 1560 - 560*1.15 + 52*1.15, 0.6, k)
        if t < tf: label(ctx, 540, 300, 'НОС НЕ НУЖЕН', RED, tn - 0.1, t, 56)
    if t > tf: label(ctx, 540, 300, 'СВОИ ФАРЫ!', BLUE, tf, t, 64)

def s10(ctx, t):  # CTA
    t0 = SC[9]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    winter_bg(ctx, t)
    snowfall(ctx, t, 30)
    reindeer(ctx, 760, 1560, 0.85, eye=ICE, glow=0.35, smile=0.7, look=(-0.6, 0), blink=(0.8 < ((t - t0) % 2.4) < 0.92))
    person(ctx, 300, 1560, 0.78, HERO, dict(smile=0.8, look=(0.6, -0.2), la=(150, 40), ra=(15, 10)))
    label(ctx, 540, 230, 'ХОЧЕШЬ ТАКИЕ ГЛАЗА?', NAVY, t0 + 0.05, t, 54)
    if t > tp: label(ctx, 540, 370, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('летом'), T('всё'), T('летом', 1), T('а', 1), T('синее'), T('это'), T('а', 2), T('так'), T('хотел'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
