# ================= «Почему после мяты вода ледяная» — scenes =================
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

KEYS = {'ЛЕДЯНАЯ!', 'ЛЕДЯНАЯ?', 'ЛЕДЯНОЙ.', 'ПОЧЕМУ?', 'ДАТЧИКИ', 'ХОЛОДА', 'МОРОЗ!', 'МЕНТОЛ', 'МЯТЫ', 'САМ,', 'ЗИМА.',
        'НА', 'ВЗВОДЕ', 'ПОВОРОТ.', 'ПЕРЕЦ', 'ЖАРА', 'ЖЖЁТ.', 'НОБЕЛЕВСКУЮ', 'ПРЕМИЮ.', 'КОММЕНТАХ!', 'ГРАДУСНИКЕ', 'НИЧЕГО'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI1 = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
SCI2 = dict(top=hexc('#F2EFE8'), pants=hexc('#2E3445'), shoes=hexc('#151515'), shirt=hexc('#B5654A'), tie=hexc('#2F6B4F'), hair=hexc('#2A1A12'))
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B')
ICE = hexc('#BFE3F2'); MINT = hexc('#5CC28E'); MINT2 = hexc('#3E9A6C'); TONGUE = hexc('#E07A88'); TONGUE2 = hexc('#C95E70')
MOUTH = hexc('#7A2E3E'); WATER = hexc('#7FC4F0'); NERVE_C = YELLOW; GOLD = hexc('#E8B23A'); GOLD2 = hexc('#C48F1E')

def bathroom(ctx, cold=0.0):
    sky(ctx, '#3E6E8C', '#2C4F66')
    setc(ctx, (1, 1, 1, 0.06))
    for r in range(14):
        for c in range(8):
            if (r + c) % 2 == 0: ctx.rectangle(c*140, r*140 - 40, 136, 136); ctx.fill()
    # mirror
    setc(ctx, hexc('#DDE9EE')); rrect(ctx, 290, 120, 500, 330, 40); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); ctx.move_to(340, 400); ctx.line_to(440, 160); ctx.line_to(480, 160); ctx.line_to(380, 400); ctx.close_path(); ctx.fill()
    # sink counter
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -60, 1180, 1200, 90, 30); ctx.fill()
    setc(ctx, hexc('#D8D3C8')); ctx.rectangle(-60, 1250, 1200, 700); ctx.fill()
    if cold > 0:
        setc(ctx, ICE[:3] + (0.28*cold,)); ctx.rectangle(-100, -100, 1300, 2200); ctx.fill()

def icicles(ctx, k):
    if k <= 0: return
    setc(ctx, (0.92, 0.97, 1.0, 0.95))
    for i in range(12):
        x = i*95 + 10; L = (60 + 50*((i*37) % 3))*k
        ctx.move_to(x, -10); ctx.line_to(x + 60, -10); ctx.line_to(x + 30, -10 + L); ctx.close_path(); ctx.fill()

def glass(ctx, x, y, s, lvl=0.7, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (1, 1, 1, 0.35*a)); ctx.move_to(-70, -180); ctx.line_to(70, -180); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path(); ctx.fill()
    if lvl > 0:
        yy = -180*lvl
        setc(ctx, WATER[:3] + (0.85*a,)); ctx.move_to(-70*(-yy/180) - 55*(1 + yy/180), yy); ctx.line_to(70*(-yy/180) + 55*(1 + yy/180), yy); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8*a)); rrect(ctx, -50, -165, 14, 140, 7); ctx.fill()
    ctx.restore()

def toothbrush(ctx, x, y, s, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, BLUE); rrect(ctx, -12, -20, 24, 260, 12); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -16, -90, 32, 70, 8); ctx.fill()
    setc(ctx, MINT); circle(ctx, 0, -100, 20); ctx.fill()
    ctx.restore()

def snowflake(ctx, x, y, r, rot=0.0, a=1.0, col=None):
    if r <= 0.5: return
    col = col or (1, 1, 1)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(max(3, r*0.16)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        ang = rot + i*math.pi/3; ca, sa = math.cos(ang), math.sin(ang)
        ctx.move_to(x, y); ctx.line_to(x + ca*r, y + sa*r); ctx.stroke()
        for f in (0.55,):
            bx, by = x + ca*r*f, y + sa*r*f
            for d in (-0.7, 0.7):
                ctx.move_to(bx, by); ctx.line_to(bx + math.cos(ang + d)*r*0.35, by + math.sin(ang + d)*r*0.35); ctx.stroke()

def snow(ctx, t, a=1.0, n=26, seed=1):
    for i in range(n):
        x = (i*173 + seed*61) % 1080; y = ((i*251 + t*(90 + (i % 5)*25)) % 1500) - 60
        snowflake(ctx, x + 20*math.sin(t*1.3 + i), y, 14 + (i % 3)*7, t*0.6 + i, 0.85*a)

def shiver(t, k): return k*6*math.sin(t*55)

def sensor(ctx, x, y, r, t, opn=0.0, col=None, mood='calm', glow=0.0, alert=0.0):
    """round receptor-cell with a gate on top; opn 0..1 opens the gate"""
    col = col or BLUE
    jx = alert*3*math.sin(t*40 + x)
    x += jx
    if glow > 0:
        setc(ctx, col[:3] + (0.35*glow,)); circle(ctx, x, y, r*1.45); ctx.fill()
    setc(ctx, (0, 0, 0, 0.22)); circle(ctx, x + 6, y + 10, r); ctx.fill()
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (1, 1, 1, 0.25)); circle(ctx, x - r*0.35, y - r*0.4, r*0.18); ctx.fill()
    # gate: two doors on top
    g = opn*r*0.45
    setc(ctx, hexc('#2E4A6B'))
    rrect(ctx, x - r*0.5 - g, y - r*1.12, r*0.48, r*0.3, 8); ctx.fill()
    rrect(ctx, x + r*0.02 + g, y - r*1.12, r*0.48, r*0.3, 8); ctx.fill()
    # face
    big = 1.0 + 0.35*alert
    for sd in (-1, 1):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + sd*r*0.32, y - r*0.02, r*0.2*big, r*0.23*big); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, x + sd*r*0.32, y + r*0.02, r*0.075); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'shock':
        ellipse(ctx, x, y + r*0.45, r*0.13, r*0.17); ctx.fill()
    elif mood == 'smile':
        ctx.new_path(); ctx.arc(x, y + r*0.28, r*0.2, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(r*0.07); ctx.stroke()
    else:
        ellipse(ctx, x, y + r*0.42, r*0.1, r*0.04); ctx.fill()

def nerve(ctx, pts, t, pulse=0.0, col=None, w=18, a=1.0):
    col = col or NERVE_C
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col[:3] + (0.55*a,)); ctx.set_line_width(w); ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()
    if pulse > 0:
        n = len(pts) - 1
        for k in range(3):
            u = (t*1.6 + k/3) % 1.0; i = min(n - 1, int(u*n)); f = u*n - i
            px = lerp(pts[i][0], pts[i+1][0], f); py = lerp(pts[i][1], pts[i+1][1], f)
            setc(ctx, (1, 1, 1, 0.9*pulse)); circle(ctx, px, py, w*0.9); ctx.fill()
            setc(ctx, col[:3] + (pulse,)); circle(ctx, px, py, w*0.6); ctx.fill()

def mint_leaf(ctx, x, y, s, rot=0.0, face=True, t=0.0):
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ctx.move_to(8, -150 + 12); ctx.curve_to(120, -90 + 12, 110, 90 + 12, 8, 150 + 12); ctx.curve_to(-100, 90 + 12, -110, -90 + 12, 8, -150 + 12); ctx.fill()
    setc(ctx, MINT); ctx.move_to(0, -150); ctx.curve_to(115, -90, 105, 90, 0, 150); ctx.curve_to(-105, 90, -115, -90, 0, -150); ctx.fill()
    setc(ctx, MINT2); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -130); ctx.line_to(0, 190); ctx.stroke()
    for k in range(-2, 3):
        yy = k*48; ctx.move_to(0, yy); ctx.line_to(-55, yy - 35); ctx.move_to(0, yy); ctx.line_to(55, yy - 35); ctx.stroke()
    if face:
        for sd in (-1, 1):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, sd*34, -10, 20, 23); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, sd*34 + 4, -6, 8); ctx.fill()
        setc(ctx, hexc('#1F4D36')); ctx.new_path(); ctx.arc(0, 30, 22, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def menthol(ctx, x, y, r, t, a=1.0, ph=0.0):
    """menthol molecule as a small minty buddy"""
    if r <= 0.5: return
    wob = 1 + 0.05*math.sin(t*7 + ph)
    setc(ctx, MINT[:3] + (a,)); circle(ctx, x, y, r*wob); ctx.fill()
    setc(ctx, MINT2[:3] + (a,)); circle(ctx, x + r*0.9, y - r*0.5, r*0.42); ctx.fill(); circle(ctx, x - r*0.85, y + r*0.45, r*0.36); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, (0.98, 0.96, 0.93, a)); circle(ctx, x + sd*r*0.3, y - r*0.1, r*0.2); ctx.fill()
        setc(ctx, (0.08, 0.08, 0.08, a)); circle(ctx, x + sd*r*0.3, y - r*0.07, r*0.08); ctx.fill()
    setc(ctx, (0.12, 0.3, 0.2, a)); ctx.new_path(); ctx.arc(x, y + r*0.22, r*0.22, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(r*0.08); ctx.stroke()

def chili(ctx, x, y, s, rot=0.0, t=0.0, face=True):
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ctx.move_to(-60 + 10, -120 + 12); ctx.curve_to(80 + 10, -130 + 12, 90 + 10, 60 + 12, 20 + 10, 190 + 12); ctx.curve_to(10 + 10, 60 + 12, -80 + 10, 20 + 12, -60 + 10, -120 + 12); ctx.fill()
    setc(ctx, RED); ctx.move_to(-60, -120); ctx.curve_to(80, -130, 90, 60, 20, 190); ctx.curve_to(10, 60, -80, 20, -60, -120); ctx.fill()
    setc(ctx, (1, 1, 1, 0.3)); ctx.move_to(-35, -95); ctx.curve_to(-10, -100, 0, -60, -20, -40); ctx.curve_to(-30, -60, -40, -80, -35, -95); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, -40, -150, 70, 40, 16); ctx.fill(); rrect(ctx, -12, -200, 18, 60, 8); ctx.fill()
    if face:
        for sd in (-1, 1):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, sd*28 + 5, -40, 17, 20); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, sd*28 + 8, -36, 7); ctx.fill()
        setc(ctx, hexc('#141414')); ctx.set_line_width(7)
        for sd in (-1, 1): ctx.move_to(sd*28 + 5 - 16, -72 + (6 if sd < 0 else -6)*-1); ctx.line_to(sd*28 + 5 + 16, -72 + (6 if sd < 0 else -6)); ctx.stroke()
        setc(ctx, hexc('#5a1a1a')); ctx.new_path(); ctx.arc(5, -5, 20, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def thermo(ctx, x, y, s, lvl, label_txt=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -52 + 8, -420 + 12, 104, 480, 52); ctx.fill(); circle(ctx, 8, 70 + 12, 90); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -52, -420, 104, 480, 52); ctx.fill(); circle(ctx, 0, 70, 90); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 70, 62); ctx.fill()
    top = 40 - 400*lvl; rrect(ctx, -22, top, 44, 80 - top, 22); ctx.fill()
    setc(ctx, hexc('#8A8A8A')); ctx.set_line_width(6)
    for k in range(9): yy = -360 + k*42; ctx.move_to(30, yy); ctx.line_to(46 if k % 2 else 40, yy); ctx.stroke()
    ctx.restore()

def medal(ctx, x, y, s, t, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(0.06*math.sin(t*2))
    setc(ctx, RED); ctx.move_to(-90, -330); ctx.line_to(-20, -330); ctx.line_to(40, -90); ctx.line_to(-30, -90); ctx.close_path(); ctx.fill()
    setc(ctx, BLUE); ctx.move_to(90, -330); ctx.line_to(20, -330); ctx.line_to(-40, -90); ctx.line_to(30, -90); ctx.close_path(); ctx.fill()
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, 10, 14, 150); ctx.fill()
    setc(ctx, GOLD2); circle(ctx, 0, 0, 150); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 0, 122); ctx.fill()
    setc(ctx, (1, 1, 1, 0.35)); ctx.new_path(); ctx.arc(0, 0, 100, 3.6, 4.6); ctx.set_line_width(14); ctx.stroke()
    mtext(ctx, '2021', 0, 26, 74, hexc('#7A5410'))
    ctx.restore()

def mouth_bg(ctx, t):
    """inside-the-mouth view: dark mouth, top teeth, big tongue"""
    setc(ctx, MOUTH); ctx.rectangle(-200, -200, 1500, 2400); ctx.fill()
    setc(ctx, hexc('#5E2030')); ellipse(ctx, 540, 640, 380, 160); ctx.fill()
    setc(ctx, hexc('#C95E70')); rrect(ctx, -100, -200, 1300, 330, 80); ctx.fill()
    setc(ctx, WHITE)
    for i in range(8): rrect(ctx, 40 + i*128, 70, 112, 150, 34); ctx.fill()
    # tongue
    setc(ctx, TONGUE2); ellipse(ctx, 540, 1330, 720, 470); ctx.fill()
    setc(ctx, TONGUE); ellipse(ctx, 540, 1350, 690, 440); ctx.fill()
    setc(ctx, TONGUE2); ctx.set_line_width(12); ctx.move_to(540, 980); ctx.curve_to(530, 1120, 550, 1250, 540, 1400); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.12))
    for i in range(18):
        circle(ctx, 160 + (i*131) % 780, 1000 + (i*97) % 320, 10); ctx.fill()

SENS_X = (230, 540, 850); SENS_Y = 1060

def s1(ctx, t):
    tl = T('ледяная') - 0.1; tk = T('крана') - 0.1
    cold = smooth((t - tl)/0.25)
    cam(ctx, 1.02 + 0.02*t, 540, 960, t, 6*cold*(1 - smooth((t - tl - 0.8)/0.6)))
    bathroom(ctx, cold)
    icicles(ctx, smooth((t - tl)/0.4))
    sx = shiver(t, cold)
    drink = smooth((t - T('глотнул') + 0.1)/0.35)
    person(ctx, 540 + sx, 1460, 0.95, HERO, dict(la=(15, 10), ra=((150, 153) if t < T('глотнул') - 0.1 else (150 - 20*drink, 60 + 40*drink)), brow=0.9*cold, mouth=0.5*cold if cold else 0.1,
                                               smile=0.5 if t < tl and t > T('почистил') + 0.6 else 0, look=(0, -0.3*cold)))
    hx, hy = head_c(540 + sx, 1460, 0.95)
    if t < T('глотнул') - 0.1:
        toothbrush(ctx, hx + 66, hy + 105 + 8*math.sin(t*16), 0.9, -1.27)
    else:
        glass(ctx, hx + 175, hy + 200 - 60*drink, 0.85, 0.75 - 0.3*drink)
    if cold > 0:
        for sd in (-1, 1): snowflake(ctx, hx + sd*230, hy - 90 + 10*math.sin(t*3), 38*popin(t, tl), t, 0.95)
    burst(ctx, 540, 360, 0.8, tl, t, 'БРРР!', ICE, 1.3, 110)
    if t > tk: label(ctx, 540, 360, 'ИЗ-ПОД КРАНА?!', NAVY, tk, t, 60)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    mouth_bg(ctx, t)
    td = T('датчики') - 0.1
    for i, x in enumerate(SENS_X):
        k = popin(t, td + i*0.15)
        if k > 0:
            nerve(ctx, [(x, SENS_Y + 60), (x, 1300), (540, 1380)], t, 0, a=k)
        ctx.save(); ctx.translate(x, SENS_Y); ctx.scale(max(k, 0.001), max(k, 0.001)); ctx.translate(-x, -SENS_Y)
        if k > 0: sensor(ctx, x, SENS_Y, 95, t, mood='smile')
        ctx.restore()
    label(ctx, 540, 520, 'ДАТЧИКИ ХОЛОДА', NAVY, td, t, 64)
    if t > T('нервах') - 0.1: label(ctx, 540, 700, 'НА НЕРВАХ', hexc('#B07A10'), T('нервах') - 0.1, t, 54)

BRAIN_XY = (540, 400)
def sense_scene(ctx, t, t0, opn, pulse, mood, glow, snowk=0.0, minty=0.0, alert=0.0, brain_txt=None, brain_t=None, brain_col=None, scarf=0.0):
    mouth_bg(ctx, t)
    x = 540
    nerve(ctx, [(x, SENS_Y - 80), (x, 900), (700, 760), (BRAIN_XY[0], BRAIN_XY[1] + 120)], t, pulse)
    sensor(ctx, x, SENS_Y, 130, t, opn, BLUE, mood, glow, alert)
    brain(ctx, BRAIN_XY[0], BRAIN_XY[1], 1.05, t)
    if scarf > 0:
        bx, by = BRAIN_XY
        setc(ctx, RED); rrect(ctx, bx - 150*scarf, by + 95, 300*scarf, 50, 22); ctx.fill()
        rrect(ctx, bx + 60, by + 110, 50, 120*scarf, 18); ctx.fill()
        snow(ctx, t, scarf, 10, 3)
    if brain_txt and t > brain_t:
        pop_card(ctx, 830, 200, 360, 130, brain_t, t, brain_txt, brain_col or NAVY)

def s3(ctx, t):
    t0 = SC[2]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    to = T('открывается') - 0.1; tm = T('мороз') - 0.1
    opn = smooth((t - to)/0.4)
    sense_scene(ctx, t, t0, opn, smooth((t - to - 0.2)/0.3), 'shock' if opn > 0.5 else 'calm', opn,
                brain_txt='МОРОЗ!', brain_t=tm, brain_col=BLUE)
    # snowflake falls onto the sensor
    u = smooth((t - t0)/max(0.3, to - t0))
    snowflake(ctx, 540 + 160*(1 - u), 700 + 230*u, 60, t*1.5, 1 - 0.6*smooth((t - to)/0.5))
    label(ctx, 270, 760, 'ХОЛОД', BLUE, t0 + 0.1, t, 52)

def s4(ctx, t):
    t0 = SC[3]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    tm = T('ментол') - 0.1; ts = T('сам') - 0.1; tz = T('зима') - 0.1; tv = T('верит') - 0.1
    u = smooth((t - ts)/0.6)
    opn = smooth((t - ts - 0.4)/0.4)
    sense_scene(ctx, t, t0, opn, smooth((t - ts - 0.6)/0.3), 'shock' if opn > 0.5 else 'calm', opn,
                scarf=smooth((t - tz)/0.4), brain_txt='ЗИМА!', brain_t=tz, brain_col=BLUE)
    if t < ts + 0.6:
        mint_leaf(ctx, 230, 760, 0.75*popin(t, tm), -0.3 + 0.08*math.sin(t*3), True, t)
    menthol(ctx, lerp(260, 540, u), lerp(880, SENS_Y - 175, u), 50*popin(t, ts - 0.4), t)
    label(ctx, 260, 560, 'МЕНТОЛ', MINT2, tm, t, 56)
    if t > T('холода', 1) - 0.1:
        thermo(ctx, 900, 1030, 0.42, 0.55)
        xcross(ctx, 900, 760, 0.7, popin(t, T('холода', 1) - 0.1))

def s5(ctx, t):
    t0 = SC[4]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    mouth_bg(ctx, t)
    tv = T('взводе') - 0.1; tw = T('вода') - 0.1; tl = T('ледяной') - 0.1
    alert = smooth((t - tv)/0.3)
    wet = smooth((t - tw)/0.5)
    for i, x in enumerate(SENS_X):
        nerve(ctx, [(x, SENS_Y + 60), (x, 1300), (540, 1380)], t, 0)
        sensor(ctx, x, SENS_Y, 95, t, opn=wet, mood='shock' if t > tl else ('calm' if alert < 0.5 else 'smile'), glow=wet, alert=alert)
    # menthol crowd floating around
    for i in range(7):
        mx = 120 + i*140 + 30*math.sin(t*1.5 + i); my = 560 + (i % 3)*110 + 25*math.sin(t*2 + i*1.7)
        menthol(ctx, mx, my, 30*popin(t, t0 + 0.05*i), t, 1.0, i)
    # water wave
    if wet > 0:
        setc(ctx, WATER[:3] + (0.55*wet,)); ctx.new_path(); ctx.move_to(-100, 2000)
        for xx in range(-100, 1200, 40): ctx.line_to(xx, 960 - 80*wet + 18*math.sin(xx/80 + t*6))
        ctx.line_to(1200, 2000); ctx.close_path(); ctx.fill()
        for i in range(10): snowflake(ctx, 80 + i*105, 880 - 60*wet + 20*math.sin(t*3 + i), 22, t + i, 0.9*wet)
    label(ctx, 540, 300, 'ДАТЧИКИ НА ВЗВОДЕ', NAVY, tv, t, 56) if t < tw else None
    burst(ctx, 540, 330, 0.85, tl, t, 'ЛЕДЯНАЯ!', ICE, 2.0, 100)

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.02 + 0.012*(t - t0), 540, 960, t)
    bathroom(ctx, 0)
    tg = T('градуснике') - 0.1; tn = T('ничего') - 0.1
    glass(ctx, 330, 1150, 1.6, 0.7)
    thermo(ctx, 760, 1000, 1.0, 0.5 + 0.015*math.sin(t*2))
    label(ctx, 540, 300, 'ВОДА ТАКАЯ ЖЕ', NAVY, tn, t, 62)
    check(ctx, 760, 560, 0.8, popin(t, tn + 0.3))

def s7(ctx, t):
    t0 = SC[6]; tp = T('перец') - 0.1; tj = T('жжёт') - 0.1; tz = T('жара') - 0.1
    cam(ctx, 1.02 + 0.015*(t - t0), 540, 960, t, 3*smooth((t - tj)/0.2))
    if t < tz - 0.05:
        bg_lab(ctx, '#3B3350', '#2A2438')
        pop_card(ctx, 540, 520, 560, 150, t0 + 0.05, t, 'ПОВОРОТ!', RED)
        chili(ctx, 540, 1030, 1.5*popin(t, tp), 0.2 + 0.1*math.sin(t*3), t)
    else:
        mouth_bg(ctx, t)
        x = 540
        nerve(ctx, [(x, SENS_Y - 80), (x, 900), (700, 760), (BRAIN_XY[0], BRAIN_XY[1] + 120)], t, smooth((t - tz - 0.5)/0.3), RED)
        opn = smooth((t - tz - 0.3)/0.4)
        sensor(ctx, x, SENS_Y, 130, t, opn, ORANGE, 'shock' if opn > 0.5 else 'calm', opn)
        brain(ctx, BRAIN_XY[0], BRAIN_XY[1], 1.05, t)
        chili(ctx, 230, 820, 0.7, -0.4, t)
        label(ctx, 270, 1240, 'ДАТЧИК ЖАРА', RED, tz, t, 50)
        if t > tj:
            for i in range(6):
                fx = 380 + i*60; fy = 260 - ((t*300 + i*70) % 200)
                setc(ctx, (ORANGE if i % 2 else YELLOW)[:3] + (0.9,)); circle(ctx, fx, fy, 26 - (i % 3)*5); ctx.fill()
        burst(ctx, 830, 230, 0.75, tj, t, 'ЖЖЁТ!', ORANGE, 1.4, 110)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    tn = T('нобелевскую') - 0.1
    person(ctx, 365, 1420, 0.8, SCI1, dict(la=(100, 30), smile=0.6))
    person(ctx, 715, 1420, 0.8, SCI2, dict(ra=(100, 30), smile=0.6))
    chili(ctx, 365 - 277, 1420 - 502 - 95, 0.45, -0.2, t, False)
    mint_leaf(ctx, 715 + 277, 1420 - 502 - 85, 0.42, 0.3, False, t)
    medal(ctx, 540, 640, 1.0, t, popin(t, tn))
    if t > tn: label(ctx, 540, 250, 'НОБЕЛЕВСКАЯ ПРЕМИЯ', hexc('#B07A10'), tn, t, 54)
    else: label(ctx, 540, 250, 'НАШЛИ ДАТЧИКИ', NAVY, t0 + 0.1, t, 56)

def s9(ctx, t):
    t0 = SC[8]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bathroom(ctx, 0.4)
    person(ctx, 540, 1460, 0.95, HERO, dict(smile=0.8, brow=0.2, ra=(150, 60)))
    hx, hy = head_c(540, 1460, 0.95)
    glass(ctx, hx + 175, hy + 200, 0.85, 0.6)
    mint_leaf(ctx, 220, 1000, 0.55, -0.4, True, t)
    snowflake(ctx, 880, 900, 46, t, 0.9)
    label(ctx, 540, 190, 'А У ТЕБЯ ЛЕДЯНАЯ?', NAVY, t0 + 0.05, t, 56); label(ctx, 540, 310, 'ПИШИ В КОММЕНТАХ', RED, T('пиши') - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('почему'), T('стало'), PREV('ментол'), T('после'), PREV('градуснике', 0, 2), PREV('теперь'), PREV('учёные'), PREV('тебя', 0, 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
