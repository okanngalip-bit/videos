# ================= «Почему на морозе течёт из носа» — scenes =================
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

KEYS = {'МОРОЗ', 'ТЕЧЁТ.', 'ЗАБОЛЕЛ.', 'ПЕЧКА', 'УВЛАЖНИТЕЛЕМ.', 'ТЁПЛЫЙ', 'ВЛАЖНЫЙ', 'ЛЕДЯНОЙ', 'СУХОЙ.', 'МГНОВЕНИЕ',
        'ГРЕЕТ', 'СМАЧИВАЕТ', 'ВЛАГИ,', 'КАПАЕТ', 'НАРУЖУ.', 'ВТОРОЙ', 'ФИЗИКА.', 'ПАР,', 'ХОЛОД', 'КАПЛЯМИ,',
        'СТЕКЛЕ.', 'ДЫХАНИЕ.', 'НОС', 'ЛЫЖНИКА.', 'ШАРФ', 'ТЁПЛЫМ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B'); GREY = hexc('#B8B4AC')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'),
            gloves=hexc('#F4BE3C'))
WATER = hexc('#8FD0F5'); ICE = hexc('#CFEFFF'); SNOW = hexc('#EEF3F7'); LUNG = hexc('#F08AA0'); LUNG2 = hexc('#C96A80')
CAV = hexc('#B8505E'); CAV2 = hexc('#8E3442'); SCARF = hexc('#4FA36B'); SCARF2 = hexc('#3D8A57')

def flat_bg(ctx, top, bot):
    g = cairo.LinearGradient(0, -400, 0, 2400); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()

def snowfall(ctx, t, n=40, a=0.85, seed=0, x0=-100, x1=1180, y0=-100, y1=2000):
    rnd = random.Random(seed)
    for i in range(n):
        bx = rnd.uniform(x0, x1); sp = rnd.uniform(50, 110); r = rnd.uniform(5, 11)
        y = y0 + ((rnd.uniform(0, y1 - y0) + t*sp) % (y1 - y0))
        x = bx + 18*math.sin(t*1.2 + i)
        setc(ctx, (1, 1, 1, a)); circle(ctx, x, y, r); ctx.fill()

def street(ctx, t, ground=1500):
    """winter evening street: dusky sky, houses with lit windows, snow"""
    flat_bg(ctx, hexc('#2B2E55'), hexc('#5B4E7A'))
    setc(ctx, hexc('#F4E6B8')); circle(ctx, 860, 300, 70); ctx.fill()
    setc(ctx, hexc('#2B2E55')); circle(ctx, 890, 285, 62); ctx.fill()
    for hx, hw, hh, col in ((-60, 300, 520, '#3A3358'), (260, 260, 640, '#463C66'), (540, 320, 470, '#3A3358'), (880, 300, 600, '#463C66')):
        setc(ctx, hexc(col)); ctx.rectangle(hx, ground - hh, hw, hh); ctx.fill()
        setc(ctx, SNOW); rrect(ctx, hx - 10, ground - hh - 18, hw + 20, 34, 16); ctx.fill()
        for r in range(2):
            for c in range(2):
                setc(ctx, YELLOW if (r + c + hx) % 3 else hexc('#E8A23C')); rrect(ctx, hx + 50 + c*(hw - 150), ground - hh + 90 + r*170, 60, 90, 8); ctx.fill()
    setc(ctx, SNOW); ctx.rectangle(-900, ground, 2900, 1000); ctx.fill()
    setc(ctx, hexc('#D5DEE8')); ctx.rectangle(-900, ground, 2900, 18); ctx.fill()
    snowfall(ctx, t, 36, 0.9, 1)

def drip(ctx, x, y, s, t, t0, a=1.0, period=1.6):
    """a drop growing under the nostril and falling, repeating"""
    if t < t0: return
    ph = ((t - t0) % period)/period
    if ph < 0.6:
        r = lerp(4, 16, smooth(ph/0.6))*s
        droplet(ctx, x, y + r*1.2, r, a)
    else:
        k = (ph - 0.6)/0.4
        droplet(ctx, x, y + 16*s*1.2 + 260*s*k*k, 16*s, a*(1 - smooth((k - 0.8)/0.2)))
        droplet(ctx, x, y + 6*s, 5*s, a)

def droplet(ctx, x, y, r, a=1.0, col=WATER):
    if a <= 0 or r <= 0.5: return
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    ctx.move_to(x, y - r*1.6); ctx.curve_to(x + r*0.9, y - r*0.4, x + r, y + r*0.9, x, y + r); ctx.curve_to(x - r, y + r*0.9, x - r*0.9, y - r*0.4, x, y - r*1.6); ctx.fill()
    setc(ctx, (1, 1, 1, 0.65*a)); ellipse(ctx, x - r*0.35, y, r*0.18, r*0.3); ctx.fill()

def nose_pt(x, y, s):
    hx, hy = head_c(x, y, s); return hx, hy + 50*s

def red_nose(ctx, x, y, s):
    nx, ny = nose_pt(x, y, s)
    setc(ctx, hexc('#E7837A')); ellipse(ctx, nx, ny - 10*s, 24*s, 20*s); ctx.fill()
    setc(ctx, hexc('#F3A49A', 0.8)); ellipse(ctx, nx - 7*s, ny - 16*s, 7*s, 5*s); ctx.fill()

def scarf(ctx, x, y, s, up=1.0):
    """scarf around the neck; up=1 pulls it over the mouth and nose"""
    hx, hy = head_c(x, y, s)
    top = lerp(hy + 110*s, hy + 30*s, up)
    setc(ctx, SCARF); rrect(ctx, hx - 135*s, top, 270*s, hy + 175*s - top, 40*s); ctx.fill()
    setc(ctx, SCARF2)
    for i in range(4): ctx.rectangle(hx - 135*s + (40 + i*60)*s, top + 6*s, 16*s, hy + 165*s - top); ctx.fill()
    setc(ctx, SCARF); rrect(ctx, hx + 50*s, hy + 140*s, 70*s, 230*s, 24*s); ctx.fill()
    setc(ctx, SCARF2); ctx.rectangle(hx + 50*s, hy + 330*s, 70*s, 14*s); ctx.fill()

def breath(ctx, x, y, s, t, a=0.8, dirx=1):
    """little steam puffs drifting from (x,y)"""
    for i in range(4):
        ph = (t*0.9 + i*0.25) % 1
        setc(ctx, (1, 1, 1, a*(1 - ph)*0.8))
        circle(ctx, x + dirx*(30 + ph*200)*s, y - ph*60*s + 10*math.sin(t*3 + i)*s, (18 + ph*40)*s); ctx.fill()

def thermo(ctx, x, y, s, val, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -34 + 8, -300 + 10, 68, 330, 34); ctx.fill(); circle(ctx, 8, 40, 62); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -34, -300, 68, 330, 34); ctx.fill(); circle(ctx, 0, 30, 62); ctx.fill()
    setc(ctx, col); circle(ctx, 0, 30, 44); ctx.fill(); rrect(ctx, -14, -280 + 260*(1 - val), 28, 290 - 260*(1 - val), 14); ctx.fill()
    ctx.restore()

def lungs(ctx, x, y, s, t, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    br = 1 + 0.04*math.sin(t*3)
    setc(ctx, hexc('#E9E1D6')); rrect(ctx, -18, -260, 36, 170, 14); ctx.fill()
    ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -100); ctx.line_to(-70, -40); ctx.stroke(); ctx.move_to(0, -100); ctx.line_to(70, -40); ctx.stroke()
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd*120, 40); ctx.scale(br, br)
        setc(ctx, LUNG2); ellipse(ctx, sd*6, 8, 112, 190); ctx.fill()
        setc(ctx, LUNG); ellipse(ctx, 0, 0, 105, 182); ctx.fill()
        setc(ctx, (1, 1, 1, 0.3)); ellipse(ctx, -sd*35, -80, 22, 50); ctx.fill()
        ctx.restore()
    if glow > 0:
        g = cairo.RadialGradient(0, 40, 0, 0, 40, 380); g.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.35*glow); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
        ctx.set_source(g); circle(ctx, 0, 40, 380); ctx.fill()
    ctx.restore()

def snowflake(ctx, x, y, r, col=ICE, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(r*0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        ang = i*math.pi/3; ca, sa = math.cos(ang), math.sin(ang)
        ctx.move_to(0, 0); ctx.line_to(ca*r, sa*r); ctx.stroke()
        for f in (0.55,):
            bx, by = ca*r*f, sa*r*f
            for d in (-1, 1):
                a2 = ang + d*0.7
                ctx.move_to(bx, by); ctx.line_to(bx + math.cos(a2)*r*0.3, by + math.sin(a2)*r*0.3); ctx.stroke()
    ctx.restore()

def stove(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#4A3A3A')); rrect(ctx, -110, -140, 220, 220, 30); ctx.fill()
    setc(ctx, hexc('#2A2020')); rrect(ctx, -70, -80, 140, 110, 20); ctx.fill()
    for i in range(3):
        fl = 0.8 + 0.2*math.sin(t*9 + i*2)
        setc(ctx, ORANGE if i != 1 else YELLOW); ctx.new_path()
        bx = -40 + i*40; ctx.move_to(bx - 22, 25); ctx.curve_to(bx - 26, -20*fl, bx, -60*fl, bx, -60*fl); ctx.curve_to(bx + 4, -30*fl, bx + 26, -20*fl, bx + 22, 25); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A3A3A')); ctx.rectangle(50, -260, 40, 130); ctx.fill()
    ctx.restore()

def profile_head(ctx, x, y, s, t, cut=1.0, mouth_open=0.0, hat=True):
    """big side-view head looking right, with a cut-away nasal passage.
    returns key points: nostril, cavity path points"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, SKIN); rrect(ctx, -90, 170, 180, 260, 50); ctx.fill()  # neck
    setc(ctx, HERO['top']); rrect(ctx, -260, 330, 520, 400, 120); ctx.fill()
    setc(ctx, SKIN); circle(ctx, 0, 0, 260); ctx.fill()
    # nose
    ctx.new_path(); ctx.move_to(230, -70); ctx.curve_to(330, -10, 360, 60, 340, 85); ctx.curve_to(320, 110, 270, 110, 240, 100); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#D99A74')); ellipse(ctx, 300, 96, 22, 10); ctx.fill()
    # ear
    setc(ctx, hexc('#D99A74')); ellipse(ctx, -70, 10, 44, 60); ctx.fill()
    # eye
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 150, -70, 34, 40); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 168, -68, 11); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(120, -130); ctx.line_to(185, -122); ctx.stroke()
    # mouth
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 215, 175, 26 + 10*mouth_open, 8 + 22*mouth_open); ctx.fill()
    # hat
    if hat:
        setc(ctx, hexc('#6B4F3A')); ctx.new_path(); ctx.arc(-10, -90, 275, math.pi*1.05, math.pi*1.95); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#8A6C55')); rrect(ctx, -290, -150, 560, 80, 36); ctx.fill()
        setc(ctx, hexc('#6B4F3A')); rrect(ctx, -150, -110, 110, 230, 44); ctx.fill()
    # nasal passage cut-away
    if cut > 0:
        ctx.save(); ctx.new_path(); circle(ctx, 0, 0, 260)
        ctx.move_to(230, -70); ctx.curve_to(330, -10, 360, 60, 340, 85); ctx.curve_to(320, 110, 270, 110, 240, 100); ctx.close_path()
        rrect(ctx, -90, 170, 180, 260, 50); ctx.clip()
        setc(ctx, CAV2[:3] + (cut,)); ctx.set_line_width(62); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(300, 80); ctx.curve_to(220, 60, 120, 50, 50, 70); ctx.curve_to(0, 90, -10, 150, -5, 250); ctx.stroke()
        setc(ctx, CAV[:3] + (cut,)); ctx.set_line_width(44)
        ctx.move_to(300, 80); ctx.curve_to(220, 60, 120, 50, 50, 70); ctx.curve_to(0, 90, -10, 150, -5, 250); ctx.stroke()
        # turbinates (ridges)
        setc(ctx, hexc('#D97080')[:3] + (cut,))
        for i, (px, py) in enumerate(((210, 62), (140, 52), (80, 58))):
            ellipse(ctx, px, py - 14, 22, 8); ctx.fill()
        ctx.restore()
    ctx.restore()

PATH = [(300, 80), (220, 62), (130, 55), (50, 70), (5, 105), (-5, 170), (-5, 245)]
def path_pt(u):
    n = len(PATH) - 1; i = min(n - 1, int(u*n)); f = u*n - i
    return lerp(PATH[i][0], PATH[i+1][0], f), lerp(PATH[i][1], PATH[i+1][1], f)

def mixc(a, b, k): return tuple(lerp(a[i], b[i], k) for i in range(3)) + (1,)

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: steps out into the frost, nose starts dripping
    cam(ctx, 1.06 - 0.01*t, 540, 980, t)
    street(ctx, t)
    walk = smooth(t/1.2); x = lerp(180, 540, walk); bob = 10*abs(math.sin(t*6))*(1 - walk)
    pose = dict(la=(20 + 15*math.sin(t*6)*(1 - walk), 10), ra=(20 - 15*math.sin(t*6)*(1 - walk), 10), hat='ushanka',
                look=(0.2, 0.3) if t > 1.6 else (0.6, -0.2), brow=0.6 if t > T('течёт') else 0.0, mouth=0.5 if t > T('течёт') else 0.0)
    person(ctx, x, 1580 - bob, 0.82, HERO, pose)
    red_nose(ctx, x, 1580 - bob, 0.82)
    hx, hy = head_c(x, 1580 - bob, 0.82)
    breath(ctx, hx + 90, hy + 70, 0.8, t, 0.7)
    nx, ny = nose_pt(x, 1580 - bob, 0.82)
    if t > T('носа') - 0.3: drip(ctx, nx, ny + 4, 1.3, t, T('носа') - 0.3, 1.0, 1.4)
    label(ctx, 540, 230, 'МОРОЗ −20°', NAVY, 0.45, t, 56)
    if t > T('течёт'): label(ctx, 540, 380, 'ПОЧЕМУ ТЕЧЁТ ИЗ НОСА?', RED, T('течёт'), t, 50)

def s2(ctx, t):  # not sick: thermometer 36.6
    t0 = SC[1]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    person(ctx, 380, 1580, 0.85, HERO, dict(hat='ushanka', la=(25, 10), ra=(120, 60), smile=0.5, look=(0.6, 0)))
    red_nose(ctx, 380, 1580, 0.85)
    nx, ny = nose_pt(380, 1580, 0.85); drip(ctx, nx, ny + 4, 1.3, t, t0 - 0.3, 1.0, 1.4)
    k = popin(t, t0 + 0.05)
    if k > 0.01: thermo(ctx, 780, 1050, 1.1*k, 0.45, GREEN)
    if t > t0 + 0.05: pop_card(ctx, 780, 600, 380, 140, t0 + 0.05, t, '36,6°', GREEN, size1=80)
    if t > T('заболел'): check(ctx, 780, 1320, 0.9, smooth((t - T('заболел'))/0.3))
    label(ctx, 540, 230, 'ЭТО НЕ ПРОСТУДА', NAVY, t0 + 0.05, t, 54)

def s3(ctx, t):  # nose = stove + humidifier
    t0 = SC[2]; tp = T('печка'); tu = T('увлажнителем')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    # giant cartoon nose
    k = popin(t, t0)
    ctx.save(); ctx.translate(540, 880); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.25)); ctx.new_path(); ctx.move_to(-40 + 14, -380 + 18); ctx.curve_to(80 + 14, -200 + 18, 260 + 14, 120 + 18, 200 + 14, 220 + 18); ctx.line_to(-200 + 14, 220 + 18); ctx.curve_to(-260 + 14, 120 + 18, -120 + 14, -200 + 18, -40 + 14, -380 + 18); ctx.close_path(); ctx.fill()
    setc(ctx, SKIN); ctx.new_path(); ctx.move_to(-40, -380); ctx.curve_to(80, -200, 260, 120, 200, 220); ctx.line_to(-200, 220); ctx.curve_to(-260, 120, -120, -200, -40, -380); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7A3A3A')); ellipse(ctx, -90, 180, 50, 30); ctx.fill(); ellipse(ctx, 90, 180, 50, 30); ctx.fill()
    setc(ctx, (1, 1, 1, 0.35)); ellipse(ctx, 40, -60, 30, 90); ctx.fill()
    ctx.restore()
    if t > tp - 0.1:
        stove(ctx, 220, 1290, 0.9*popin(t, tp - 0.1), t)
        mtext(ctx, 'ПЕЧКА', 220, 1420, 52, ORANGE)
    if t > tu - 0.1:
        kk = popin(t, tu - 0.1)
        droplet(ctx, 860, 1220, 90*kk, 1.0)
        for i in range(3):
            ph = (t*0.8 + i/3) % 1
            setc(ctx, (1, 1, 1, 0.6*(1 - ph))); circle(ctx, 860 + 20*math.sin(t*3 + i), 1060 - ph*160, 20 + ph*24); ctx.fill()
        mtext(ctx, 'УВЛАЖНИТЕЛЬ', 860, 1420, 48, BLUE)
    label(ctx, 540, 230, 'НОС — ЭТО…', NAVY, t0 + 0.05, t, 60)

def s4(ctx, t):  # lungs want warm & wet; winter air is icy & dry
    t0 = SC[3]; tz = T('зимний')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E2850'), hexc('#1E1A30'))
    lungs(ctx, 540, 700, 1.0*popin(t, t0), t, glow=smooth((t - T('тёплый'))/0.5))
    if t > T('тёплый') - 0.05: label(ctx, 300, 330, 'ТЁПЛЫЙ', ORANGE, T('тёплый') - 0.05, t, 54)
    if t > T('влажный') - 0.05: label(ctx, 790, 330, 'ВЛАЖНЫЙ', BLUE, T('влажный') - 0.05, t, 54)
    if t > tz - 0.1:
        k = popin(t, tz - 0.1)
        ctx.save(); ctx.translate(540, 1200); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -440 + 8, -130 + 12, 880, 260, 40); ctx.fill()
        setc(ctx, hexc('#DDEFFA')); rrect(ctx, -440, -130, 880, 260, 40); ctx.fill()
        snowflake(ctx, -320, 0, 80, BLUE, t*0.8)
        mtext(ctx, 'ЗИМНИЙ ВОЗДУХ', 60, -30, 50, NAVY)
        if t > T('ледяной') - 0.05: mtext(ctx, 'ЛЕДЯНОЙ', -60 + 40, 60, 46, BLUE)
        if t > T('сухой') - 0.05: mtext(ctx, 'СУХОЙ', 250, 60, 46, RED)
        ctx.restore()
    label(ctx, 540, 190, 'ЛЁГКИМ НУЖЕН ВОЗДУХ:', NAVY, t0 + 0.05, t, 46)

def s5(ctx, t):  # inside the nose: inhaled air is warmed and moistened
    t0 = SC[4]; tg = T('греет'); tm = T('смачивает')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FB8D8'), hexc('#5B6E9A'))
    snowfall(ctx, t, 20, 0.7, 4, x1=600)
    hx, hy, hs = 420, 840, 1.25
    profile_head(ctx, hx, hy, hs, t, cut=1.0)
    # air parcels flowing in along the passage: blue -> orange, gaining droplets
    for i in range(6):
        u = ((t - t0)*0.45 + i/6) % 1
        px, py = path_pt(u); px = hx + px*hs; py = hy + py*hs
        warm = smooth((u - 0.15)/0.45) if t > tg - 0.2 else 0.0
        wet = smooth((u - 0.3)/0.4) if t > tm - 0.2 else 0.0
        setc(ctx, mixc(BLUE, ORANGE, warm)); circle(ctx, px, py, 22); ctx.fill()
        if wet > 0: droplet(ctx, px + 20, py - 26, 10*wet, 1.0)
    # incoming cold air outside
    for i in range(3):
        ph = ((t - t0)*0.9 + i/3) % 1
        x0 = 1000 - ph*300; y0 = hy + 96*hs + (i - 1)*40
        setc(ctx, BLUE[:3] + (1 - ph,)); circle(ctx, x0, y0, 16); ctx.fill()
    snowflake(ctx, 930, 1150, 50, WHITE, t)
    mtext(ctx, 'ВДОХ', 930, 1260, 48, WHITE)
    if t > tg - 0.1: label(ctx, 300, 300, 'ГРЕЕТ', ORANGE, tg - 0.1, t, 58)
    if t > tm - 0.1: label(ctx, 740, 300, 'УВЛАЖНЯЕТ', BLUE, tm - 0.1, t, 58)
    if t < tg - 0.1: label(ctx, 540, 300, 'ЗА МГНОВЕНИЕ', NAVY, t0 + 0.05, t, 56)

def s6(ctx, t):  # more fluid -> excess drips out
    t0 = SC[5]; tk = T('капает')
    cam(ctx, 1.25 + 0.02*(t - t0), 540, 760, t)
    street(ctx, t)
    person(ctx, 540, 1580, 0.95, HERO, dict(hat='ushanka', la=(25, 10), ra=(25, 10), look=(0, 0.6), brow=0.5, mouth=0.3))
    red_nose(ctx, 540, 1580, 0.95)
    nx, ny = nose_pt(540, 1580, 0.95)
    drip(ctx, nx, ny + 4, 1.6, t, t0 - 0.2, 1.0, 1.1)
    # moisture level meter on the left
    lvl = smooth((t - T('больше'))/0.8)
    setc(ctx, WHITE); rrect(ctx, 150, 420, 100, 600, 50); ctx.fill()
    setc(ctx, WATER); rrect(ctx, 165, 1005 - 570*lerp(0.35, 1.0, lvl), 70, 570*lerp(0.35, 1.0, lvl), 35); ctx.fill()
    droplet(ctx, 200, 360, 40, 1.0)
    if lvl > 0.95: mtext(ctx, '!!', 200, 300, 60, RED)
    label(ctx, 540, 200, 'БОЛЬШЕ ВЛАГИ', BLUE, t0 + 0.05, t, 52)
    if t > tk - 0.1: pop_card(ctx, 640, 1300, 620, 130, tk - 0.1, t, 'ЛИШНЕЕ — НАРУЖУ', RED)

def s7(ctx, t):  # second culprit: physics
    t0 = SC[6]; tf = T('физика')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    person(ctx, 540, 1600, 0.8, HERO, dict(hat='ushanka', la=(25, 10), ra=(150, 40), look=(0, -0.7), brow=1.0 if t < tf else 0.2,
                                          mouth=0.7 if t < tf else 0.0, smile=0.0 if t < tf else 0.6))
    red_nose(ctx, 540, 1600, 0.8)
    if t > t0 + 0.05: pop_card(ctx, 540, 400, 700, 160, t0 + 0.05, t, 'ВИНОВНИК №2', NAVY, size1=76)
    burst(ctx, 540, 720, 1.0, tf - 0.05, t, 'ФИЗИКА', YELLOW, 2.0, 84)

def s8(ctx, t):  # exhaled warm vapour meets cold at the nostril and condenses
    t0 = SC[7]; tv = T('встречает'); tc = T('каплями')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FB8D8'), hexc('#5B6E9A'))
    snowfall(ctx, t, 26, 0.8, 7)
    hx, hy, hs = 380, 860, 1.2
    profile_head(ctx, hx, hy, hs, t, cut=1.0)
    # warm vapour coming out along the passage (reverse direction)
    for i in range(6):
        u = 1 - ((t - t0)*0.5 + i/6) % 1
        px, py = path_pt(u); px = hx + px*hs; py = hy + py*hs
        setc(ctx, ORANGE[:3] + (0.9,)); circle(ctx, px, py, 20); ctx.fill()
    nx, ny = hx + 300*hs, hy + 100*hs
    # vapour puffs leaving the nostril
    for i in range(4):
        ph = ((t - t0)*0.8 + i/4) % 1
        setc(ctx, (1, 0.93, 0.85, 0.75*(1 - ph))); circle(ctx, nx + 30 + ph*230, ny + 10 - ph*40, 20 + ph*40); ctx.fill()
    # cold zone + condensed droplets on the nostril rim
    if t > tv - 0.1:
        a = smooth((t - tv + 0.1)/0.4)
        snowflake(ctx, 900, 700, 70, WHITE, t*0.6, a)
        label(ctx, 900, 560, 'ХОЛОД', BLUE, tv - 0.1, t, 52)
    if t > tc - 0.3:
        k = smooth((t - tc + 0.3)/0.6)
        for i, (dx, dy) in enumerate(((-10, 12), (14, 18), (2, 30))):
            droplet(ctx, nx + dx, ny + dy + 12*k*i, 12*k, 1.0)
    label(ctx, 540, 230, 'ВЫДОХ: ТЁПЛЫЙ ПАР', ORANGE, t0 + 0.05, t, 52)
    if t > tc: pop_card(ctx, 600, 1300, 640, 130, tc, t, 'ПАР → КАПЛИ', NAVY)

def s9(ctx, t):  # like steam on cold glass
    t0 = SC[8]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    # window
    setc(ctx, hexc('#5A4A3A')); rrect(ctx, 130, 330, 820, 1060, 30); ctx.fill()
    setc(ctx, hexc('#24345A')); rrect(ctx, 170, 370, 740, 980, 18); ctx.fill()
    ctx.save(); rrect(ctx, 170, 370, 740, 980, 18); ctx.clip()
    snowfall(ctx, t, 26, 0.9, 11, 170, 910, 370, 1350)
    fog = smooth((t - t0 - 0.1)/0.7)
    g = cairo.RadialGradient(540, 840, 0, 540, 840, 320); g.add_color_stop_rgba(0, 0.93, 0.95, 0.98, 0.85*fog); g.add_color_stop_rgba(1, 0.93, 0.95, 0.98, 0)
    ctx.set_source(g); circle(ctx, 540, 840, 320); ctx.fill()
    for i, dx in enumerate((-120, -30, 70, 150)):
        k = smooth((t - t0 - 0.4 - i*0.15)/0.8)
        if k > 0:
            setc(ctx, (0.75, 0.88, 1, 0.8)); ctx.set_line_width(10); ctx.move_to(540 + dx, 840 + 40); ctx.line_to(540 + dx, 840 + 40 + 280*k); ctx.stroke()
            droplet(ctx, 540 + dx, 840 + 40 + 280*k, 14, 1.0)
    ctx.restore()
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(530, 370, 20, 980); ctx.fill()
    label(ctx, 540, 230, 'КАК ПАР НА СТЕКЛЕ', NAVY, t0 + 0.05, t, 54)

def s10(ctx, t):  # part of the drip is your own breath
    t0 = SC[9]; td = T('дыхание')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    person(ctx, 320, 1580, 0.85, HERO, dict(hat='ushanka', la=(25, 10), ra=(25, 10), look=(0.5, 0.2), mouth=0.5 if t > td else 0.2, brow=0.8 if t > td else 0.2))
    red_nose(ctx, 320, 1580, 0.85)
    hx, hy = head_c(320, 1580, 0.85); nx, ny = nose_pt(320, 1580, 0.85)
    breath(ctx, hx + 90, hy + 70, 0.9, t, 0.8)
    drip(ctx, nx, ny + 4, 1.5, t, t0 - 0.3, 1.0, 1.2)
    if t > T('часть') - 0.1:
        k = popin(t, T('часть') - 0.1)
        ctx.save(); ctx.translate(780, 900); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.25)); circle(ctx, 10, 14, 190); ctx.fill()
        setc(ctx, WHITE); circle(ctx, 0, 0, 190); ctx.fill()
        # pie: part of the drop
        setc(ctx, WATER); ctx.move_to(0, 0); ctx.arc(0, 0, 160, -math.pi/2, -math.pi/2 + 2*math.pi*0.35*smooth((t - T('часть'))/0.8)); ctx.close_path(); ctx.fill()
        droplet(ctx, -50, 40, 50, 1.0, hexc('#5FA8D3'))
        setc(ctx, hexc('#2A2236')); ctx.set_line_width(6); circle(ctx, 0, 0, 160); ctx.stroke()
        ctx.restore()
        if t > td - 0.1: arrow(ctx, hx + 260, hy + 40, 700, 760, WHITE, 18, 0.9)
    label(ctx, 540, 230, 'ЧАСТЬ КАПЕЛЬ', NAVY, t0 + 0.05, t, 54) if t < td else None
    if t > td: pop_card(ctx, 540, 400, 760, 140, td, t, 'ЭТО ТВОЁ ДЫХАНИЕ', ORANGE)

def skier(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12)
    person(ctx, 0, 0, s, HERO, dict(hat='ushanka', la=(40, 40), ra=(40, 40), smile=0.6, look=(0.6, 0.2)))
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, -180*s, -10*s, 420*s, 26*s, 13*s); ctx.fill()
    setc(ctx, hexc('#9A968E')); ctx.set_line_width(12*s); ctx.move_to(-170*s, -420*s); ctx.line_to(-260*s, -30*s); ctx.stroke()
    ctx.move_to(170*s, -420*s); ctx.line_to(260*s, -30*s); ctx.stroke()
    ctx.restore()

def s11(ctx, t):  # doctors call it "skier's nose"
    t0 = SC[10]; tl = T('лыжника')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FB8D8'), hexc('#DCE8F2'))
    for mx, mh, col in ((-100, 700, '#A9B9D0'), (420, 900, '#93A6C2'), (900, 650, '#A9B9D0')):
        setc(ctx, hexc(col)); ctx.move_to(mx - 500, 1500); ctx.line_to(mx, 1500 - mh); ctx.line_to(mx + 500, 1500); ctx.close_path(); ctx.fill()
        setc(ctx, WHITE); ctx.move_to(mx - 120, 1500 - mh + 170); ctx.line_to(mx, 1500 - mh); ctx.line_to(mx + 120, 1500 - mh + 170); ctx.close_path(); ctx.fill()
    setc(ctx, SNOW); ctx.move_to(-900, 1300); ctx.line_to(2000, 1700); ctx.line_to(2000, 2500); ctx.line_to(-900, 2500); ctx.close_path(); ctx.fill()
    sx = lerp(320, 640, smooth((t - t0)/2.2)); sy = 1300 + (sx + 900)*400/2900 + 20
    skier(ctx, sx, sy, 0.75, t)
    # drip flying back
    hx, hy = head_c(0, 0, 0.75)
    nx = sx + math.sin(0.12)*0 + 0; ny = sy - 630*0.75
    droplet(ctx, sx - 40 + 30*math.sin(-0.12), ny + 30, 12, 1.0)
    snowfall(ctx, t, 20, 0.8, 9)
    label(ctx, 540, 230, 'ВРАЧИ НАЗЫВАЮТ ЭТО', NAVY, t0 + 0.05, t, 50)
    if t > T('нос', 2) - 0.1: pop_card(ctx, 540, 420, 680, 150, T('нос', 2) - 0.1, t, '«НОС ЛЫЖНИКА»', RED, size1=72)

def s12(ctx, t):  # scarf over the face helps
    t0 = SC[11]; tw = T('тёплым')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    up = smooth((t - T('шарф'))/0.5)
    person(ctx, 400, 1580, 0.85, HERO, dict(hat='ushanka', la=(25, 10), ra=(25, 10), look=(0.4, -0.2), smile=0.5))
    red_nose(ctx, 400, 1580, 0.85)
    scarf(ctx, 400, 1580, 0.85, up)
    # cold air -> passes through scarf -> warm
    for i in range(3):
        ph = ((t - t0)*0.8 + i/3) % 1
        x0 = 980 - ph*420; y0 = 1580 - 680*0.85 + 40 + (i - 1)*36
        col = mixc(BLUE, ORANGE, smooth((ph - 0.5)/0.4)) if t > T('воздух', 1) - 0.2 else BLUE
        setc(ctx, col[:3] + (1 - smooth((ph - 0.85)/0.15),)); circle(ctx, x0, y0, 16); ctx.fill()
    label(ctx, 540, 230, 'ПОМОГАЕТ ШАРФ', GREEN, t0 + 0.05, t, 56)
    if t > tw - 0.1:
        check(ctx, 820, 1080, 0.9, smooth((t - tw + 0.1)/0.3))
        pop_card(ctx, 540, 400, 700, 140, tw - 0.1, t, 'ВДОХ УЖЕ ТЁПЛЫЙ', ORANGE)

def s13(ctx, t):  # CTA
    t0 = SC[12]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    person(ctx, 540, 1580, 0.85, HERO, dict(hat='ushanka', la=(150, 40), ra=(25, 10), smile=0.8, look=(0, 0.2)))
    red_nose(ctx, 540, 1580, 0.85)
    nx, ny = nose_pt(540, 1580, 0.85); drip(ctx, nx, ny + 4, 1.4, t, t0, 1.0, 1.4)
    label(ctx, 540, 230, 'А У ТЕБЯ ТЕЧЁТ?', NAVY, t0 + 0.05, t, 58)
    if t > tp: label(ctx, 540, 380, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('ты'), T('просто'), T('лёгким'), T('нос', 1), T('для'), T('но'), T('ты', 1), T('как', 1),
                                  T('выходит'), T('врачи'), T('помогает'), T('а', 1))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))]
