# ================= «Почему мы видим лица в вещах» — scenes =================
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

KEYS = {'РОЗЕТКА', 'УДИВЛЕНИЕМ,', 'УЛЫБКА.', 'ЗНАКОМО?', 'ПАРЕЙДОЛИЯ.', 'ЛИЦА', 'ДОЛЮ', 'СЕКУНДЫ', 'НЕТ.', 'ТОЧКИ', 'ЧЁРТОЧКА',
        'ГЛАЗА', 'РОТ.', 'КУСТ', 'ХИЩНИКА,', 'НАСТОЯЩЕГО.', 'СИДНЕЯ', 'НЕНАСТОЯЩИЕ', 'НАСТОЯЩИЕ.', 'ПОВОРОТ.', 'ОБЕЗЬЯНЫ,',
        'МУЖСКИМИ,', 'СМОТРЕЛО?', 'КОММЕНТАХ.'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
CAVE = dict(top=hexc('#B07A4A'), pants=hexc('#7A5232'), shoes=hexc('#4A3020'), hair=hexc('#3A2414'))
SCI1 = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B')
PLATE = hexc('#F2EFE8'); PLATE2 = hexc('#D8D2C4'); SLOT = hexc('#2A2420'); MUST = hexc('#3A2414')
BRAIN = hexc('#F08AA0'); BRAIN2 = hexc('#C96A80'); BUSH = hexc('#3E8A58'); BUSH2 = hexc('#2F6E45')
MONK = hexc('#8A5A3A'); MONK2 = hexc('#E8C4A0'); WOOD = hexc('#7A5232'); WOOD2 = hexc('#5A3A22')

def mustache(ctx, x, y, w, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(w/100*k, w/100*k)
    setc(ctx, MUST)
    for sd in (-1, 1):
        ctx.move_to(0, -8); ctx.curve_to(sd*30, -30, sd*80, -20, sd*95, 10); ctx.curve_to(sd*70, -2, sd*40, 10, 0, 12); ctx.close_path(); ctx.fill()
    ctx.restore()

def socket(ctx, x, y, s, t, must=0.0, blink=False):
    """wall socket: two slots = eyes, round ground hole = surprised mouth"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -150 + 10, -150 + 14, 300, 300, 60); ctx.fill()
    setc(ctx, PLATE); rrect(ctx, -150, -150, 300, 300, 60); ctx.fill()
    setc(ctx, PLATE2); circle(ctx, 0, 0, 112); ctx.fill()
    setc(ctx, hexc('#E9E4D8')); circle(ctx, 0, -4, 104); ctx.fill()
    setc(ctx, SLOT)
    for sd in (-1, 1):
        if blink: rrect(ctx, sd*45 - 15, -30, 30, 10, 5)
        else: rrect(ctx, sd*45 - 12, -62, 24, 64, 12)
        ctx.fill()
    circle(ctx, 0, 52, 22); ctx.fill()
    setc(ctx, hexc('#B8B2A4')); circle(ctx, 0, 132, 8); ctx.fill(); circle(ctx, 0, -132, 8); ctx.fill()
    mustache(ctx, 0, 24, 90, must)
    ctx.restore()

def car_front(ctx, x, y, s, t, smile=1.0, must=0.0, col=None):
    """front view of a cute car: headlights = eyes, grille = smile"""
    col = col or ORANGE
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.28)); ellipse(ctx, 0, 175, 400, 40); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, -330, 90, 110, 100, 26); ctx.fill(); rrect(ctx, 220, 90, 110, 100, 26); ctx.fill()
    setc(ctx, col); ctx.move_to(-250, -120); ctx.line_to(250, -120); ctx.line_to(300, -20); ctx.line_to(-300, -20); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#BFE3F2')); ctx.move_to(-215, -100); ctx.line_to(215, -100); ctx.line_to(250, -30); ctx.line_to(-250, -30); ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); ctx.move_to(-150, -100); ctx.line_to(-110, -100); ctx.line_to(-150, -30); ctx.line_to(-190, -30); ctx.close_path(); ctx.fill()
    setc(ctx, col); rrect(ctx, -380, -40, 760, 200, 70); ctx.fill()
    # headlights
    for sd in (-1, 1):
        setc(ctx, hexc('#FFF4C8')); circle(ctx, sd*235, 30, 62); ctx.fill()
        setc(ctx, hexc('#FFFFFF')); circle(ctx, sd*235 - 18, 12, 18); ctx.fill()
    # grille smile
    setc(ctx, hexc('#2A2420'))
    sm = 30*smile
    ctx.move_to(-120, 60); ctx.curve_to(-60, 60 + sm*2.2, 60, 60 + sm*2.2, 120, 60); ctx.curve_to(60, 60 + sm*1.1, -60, 60 + sm*1.1, -120, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#D8D2C4')); rrect(ctx, -390, 125, 780, 36, 18); ctx.fill()
    setc(ctx, YELLOW); rrect(ctx, -60, 126, 120, 34, 6); ctx.fill()
    mustache(ctx, 0, 52, 150, must)
    ctx.restore()

def house(ctx, x, y, s, must=0.0):
    """house front: windows = eyes, door = mouth"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -170 + 10, -150 + 14, 340, 300, 20); ctx.fill()
    setc(ctx, hexc('#E8D9B8')); rrect(ctx, -170, -150, 340, 300, 20); ctx.fill()
    setc(ctx, RED); ctx.move_to(-210, -140); ctx.line_to(0, -300); ctx.line_to(210, -140); ctx.close_path(); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, hexc('#2E4A6B')); rrect(ctx, sd*85 - 45, -100, 90, 90, 14); ctx.fill()
        setc(ctx, YELLOW); rrect(ctx, sd*85 - 35, -90, 70, 70, 10); ctx.fill()
    setc(ctx, WOOD); rrect(ctx, -50, 30, 100, 120, 40); ctx.fill()
    mustache(ctx, 0, 18, 110, must)
    ctx.restore()

def tree_knot(ctx, x, y, s, t):
    """tree trunk whose knots look like a face"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, BUSH)
    for dx, dy, r in ((-150, -560, 170), (0, -640, 200), (150, -560, 170), (0, -470, 160)):
        circle(ctx, dx, dy, r); ctx.fill()
    setc(ctx, WOOD); ctx.move_to(-120, 200); ctx.line_to(-95, -430); ctx.line_to(95, -430); ctx.line_to(120, 200); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD2)
    ellipse(ctx, -45, -230, 24, 34); ctx.fill(); ellipse(ctx, 45, -230, 24, 34); ctx.fill()
    ellipse(ctx, 0, -120, 40, 22); ctx.fill()
    setc(ctx, (0, 0, 0, 0.12)); rrect(ctx, 50, -400, 14, 120, 7); ctx.fill(); rrect(ctx, -70, -60, 14, 150, 7); ctx.fill()
    ctx.restore()

def magnifier(ctx, x, y, s, ang=0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, WOOD2); rrect(ctx, -22, 95, 44, 170, 20); ctx.fill()
    setc(ctx, (0.85, 0.95, 1.0, 0.35)); circle(ctx, 0, 0, 95); ctx.fill()
    setc(ctx, hexc('#3A3F4B')); ctx.set_line_width(22); circle(ctx, 0, 0, 100); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.6)); ctx.new_path(); ctx.arc(0, 0, 70, 3.5, 4.4); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

def bigbrain(ctx, x, y, s, t, glow=0.0, look=(0, 0)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        setc(ctx, YELLOW[:3] + (0.35*glow,)); circle(ctx, 0, 0, 210); ctx.fill()
    setc(ctx, BRAIN)
    for dx, dy, r in ((-70, -10, 80), (0, -40, 90), (70, -10, 80), (-30, 40, 70), (40, 40, 70)):
        circle(ctx, dx, dy, r); ctx.fill()
    setc(ctx, BRAIN2); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -110); ctx.curve_to(-20, -40, 20, 20, 0, 100); ctx.stroke()
    for sd in (-1, 1):
        ctx.move_to(sd*40, -60); ctx.curve_to(sd*80, -40, sd*60, 0, sd*100, 10); ctx.stroke()
    for ex in (-35, 35):
        setc(ctx, WHITE); ellipse(ctx, ex, 0, 22, 26); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + look[0]*8, 4 + look[1]*8, 7); ctx.fill()
    ctx.restore()

def bush(ctx, x, y, s, t):
    """bush with two dark gaps that look like eyes"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sw = 6*math.sin(t*2)
    setc(ctx, (0, 0, 0, 0.22)); ellipse(ctx, 0, 150, 260, 40); ctx.fill()
    setc(ctx, BUSH2)
    for dx, dy, r in ((-170, 40, 120), (170, 40, 120), (0, -80, 170), (-100, -40, 140), (100, -40, 140), (0, 60, 150)):
        circle(ctx, dx + sw*(dy < 0), dy, r); ctx.fill()
    setc(ctx, BUSH)
    for dx, dy, r in ((-150, 30, 100), (150, 30, 100), (0, -90, 145), (-90, -50, 115), (90, -50, 115), (0, 50, 125)):
        circle(ctx, dx + sw*(dy < 0), dy, r); ctx.fill()
    setc(ctx, hexc('#173A24'))
    ellipse(ctx, -60, -40, 30, 22); ctx.fill(); ellipse(ctx, 60, -40, 30, 22); ctx.fill()
    ctx.restore()

def grass_eyes(ctx, x, y, s, t, k):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2F5E30'))
    for i in range(11):
        bx = -220 + i*44; h = 260 + 60*math.sin(i*1.7)
        ctx.move_to(bx - 24, 120); ctx.line_to(bx + 6*math.sin(t*2 + i), 120 - h); ctx.line_to(bx + 24, 120); ctx.close_path(); ctx.fill()
    if k > 0:
        setc(ctx, (0.05, 0.12, 0.05, 0.85*k)); ellipse(ctx, 0, -125, 170, 70); ctx.fill()
        for sd in (-1, 1):
            setc(ctx, YELLOW[:3] + (k,)); ellipse(ctx, sd*70, -125, 48, 30*k + 1); ctx.fill()
            setc(ctx, (0.08, 0.08, 0.08, k)); ellipse(ctx, sd*70, -125, 11, 26*k + 1); ctx.fill()
    setc(ctx, hexc('#3E7A3A'))
    for i in range(9):
        bx = -200 + i*50; h = 160 + 40*math.sin(i*2.3)
        ctx.move_to(bx - 22, 130); ctx.line_to(bx + 8*math.sin(t*2.4 + i), 130 - h); ctx.line_to(bx + 22, 130); ctx.close_path(); ctx.fill()
    ctx.restore()

def monkey(ctx, x, y, s, t, look=(1, 0), wow=0.0):
    """sitting monkey, y = bottom"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, MONK); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-110, -40); ctx.curve_to(-260, -20, -260, -220, -180, -240); ctx.stroke()
    ellipse(ctx, 0, -150, 130, 160); ctx.fill()
    setc(ctx, MONK2); ellipse(ctx, 0, -130, 80, 110); ctx.fill()
    setc(ctx, MONK); rrect(ctx, -120, -60, 90, 70, 34); ctx.fill(); rrect(ctx, 30, -60, 90, 70, 34); ctx.fill()
    hy = -390
    for sd in (-1, 1):
        setc(ctx, MONK); circle(ctx, sd*130, hy, 50); ctx.fill()
        setc(ctx, MONK2); circle(ctx, sd*130, hy, 28); ctx.fill()
    setc(ctx, MONK); circle(ctx, 0, hy, 125); ctx.fill()
    setc(ctx, MONK2); circle(ctx, -45, hy - 10, 58); ctx.fill(); circle(ctx, 45, hy - 10, 58); ctx.fill(); ellipse(ctx, 0, hy + 55, 85, 58); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, sd*42, hy - 12, 26*(1 + 0.2*wow), 30*(1 + 0.2*wow)); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, sd*42 + look[0]*10, hy - 12 + look[1]*10, 10); ctx.fill()
    setc(ctx, hexc('#5a3a2a')); circle(ctx, -12, hy + 38, 6); ctx.fill(); circle(ctx, 12, hy + 38, 6); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if wow > 0.5: ellipse(ctx, 0, hy + 75, 18, 22); ctx.fill()
    else: ctx.new_path(); ctx.arc(0, hy + 60, 26, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def wall(ctx, top='#3B3350', bot='#2A2438', floor='#241F30', fy=1520):
    sky(ctx, top, bot)
    setc(ctx, (1, 1, 1, 0.04))
    for i in range(0, 1100, 120): ctx.rectangle(i, -400, 50, 1920 + 400); ctx.fill()
    setc(ctx, hexc(floor)); ctx.rectangle(-900, fy, 2900, 1200); ctx.fill()
    setc(ctx, (1, 1, 1, 0.08)); ctx.rectangle(-900, fy - 18, 2900, 18); ctx.fill()

def savanna(ctx):
    sky(ctx, '#F2B66A', '#F7D9A0', -400, 1300)
    setc(ctx, hexc('#FFF1C8')); circle(ctx, 820, 330, 90); ctx.fill()
    setc(ctx, hexc('#C9A35A')); ctx.rectangle(-900, 1180, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#B38E4A')); ellipse(ctx, 300, 1200, 700, 60); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):
    tu = T('удивлением') - 0.1
    cam(ctx, 1.03 + 0.02*t, 540, 960, t)
    wall(ctx)
    socket(ctx, 720, 760, 1.1 + 0.04*smooth((t - tu)/0.3), t, blink=(1.0 < (t % 2.6) < 1.12))
    person(ctx, 290, 1540, 0.8, HERO, dict(look=(1, -0.3), brow=0.8*smooth((t - tu)/0.3), mouth=0.6*smooth((t - tu)/0.3), la=(15, 10), ra=(40, 30)))
    burst(ctx, 720, 330, 0.7, tu, t, '!?', YELLOW, 1.4, 130)

def s2(ctx, t):
    t0 = SC[1]; tl = T('улыбка') - 0.15; tz = T('знакомо') - 0.1
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    day_sky(ctx, t)
    setc(ctx, hexc('#5A5A62')); ctx.rectangle(-900, 1250, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#F2EFE8'))
    for i in range(-1, 6): rrect(ctx, i*240 + 40, 1600, 120, 24, 12); ctx.fill()
    setc(ctx, hexc('#7A7A84')); ctx.rectangle(-900, 1230, 2900, 30); ctx.fill()
    car_front(ctx, 540, 1060, 1.2, t, smile=0.15 + 0.85*smooth((t - tl)/0.4))
    if t > tl: label(ctx, 540, 380, 'УЛЫБКА!', ORANGE, tl, t, 70)
    burst(ctx, 820, 620, 0.6, tz, t, 'ЗНАКОМО?', YELLOW, 1.0, 90)

def s3(ctx, t):
    t0 = SC[2]; tp = T('парейдолия') - 0.1
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    socket(ctx, 230, 1100, 0.6*popin(t, t0 + 0.05) + 1e-3, t)
    house(ctx, 850, 1150, 0.7*popin(t, t0 + 0.2) + 1e-3)
    car_front(ctx, 540, 1300, 0.55*popin(t, t0 + 0.35) + 1e-3, t)
    pop_card(ctx, 540, 560, 860, 300, tp, t, 'ПАРЕЙДОЛИЯ', NAVY, 'ЛИЦА В ВЕЩАХ', RED, 92, 64)

def s4(ctx, t):
    t0 = SC[3]; td = T('долю') - 0.1; tn = T('нет') - 0.1
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    u = (t - t0)
    mx = 540 + 300*math.sin(u*2.2); my = 1000 + 140*math.sin(u*3.1)
    bigbrain(ctx, 540, 520, 1.5, t, glow=smooth((t - td)/0.3), look=((mx - 540)/300, 1))
    objs = [(220, 1000, 'socket'), (860, 1000, 'house'), (540, 1240, 'car')]
    for i, (ox, oy, kind) in enumerate(objs):
        k = popin(t, t0 + 0.1 + 0.15*i)
        if kind == 'socket': socket(ctx, ox, oy, 0.55*k + 1e-3, t)
        elif kind == 'house': house(ctx, ox, oy, 0.6*k + 1e-3)
        else: car_front(ctx, ox, oy, 0.45*k + 1e-3, t)
        check(ctx, ox + 110, oy - 130, 0.55, popin(t, T('находит') - 0.1 + 0.25*i))
    magnifier(ctx, mx, my, 0.9)
    if t > td: label(ctx, 540, 200, 'ЗА ДОЛЮ СЕКУНДЫ', NAVY, td, t, 60)

def s5(ctx, t):
    t0 = SC[4]; tt = T('точки') - 0.1; tc = T('чёрточка') - 0.1; tg = T('готово') - 0.1; te = T('глаза') - 0.1; tr = T('рот') - 0.1
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    sky(ctx, '#FAF7F0', '#EDE6D8')
    cx, cy = 540, 820
    f = smooth((t - tg)/0.35)
    if f > 0:
        setc(ctx, YELLOW[:3] + (f,)); circle(ctx, cx, cy, 330*back_out((t - tg)/0.35)); ctx.fill()
    setc(ctx, hexc('#222222'))
    for i, sd in enumerate((-1, 1)):
        k = popin(t, tt + 0.18*i)
        if k > 0: circle(ctx, cx + sd*120, cy - 70, 48*k); ctx.fill()
    kc = smooth((t - tc)/0.35)
    if kc > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(36)
        cv = 70*f
        ctx.move_to(cx - 140*kc, cy + 120); ctx.curve_to(cx - 60*kc, cy + 120 + cv, cx + 60*kc, cy + 120 + cv, cx + 140*kc, cy + 120); ctx.stroke()
    if t > te:
        arrow(ctx, 160, 360, cx - 150, cy - 140, RED, 18, popin(t, te))
        label(ctx, 200, 300, 'ГЛАЗА', RED, te, t, 64)
    if t > tr:
        arrow(ctx, 900, 1290, cx + 140, cy + 200, RED, 18, popin(t, tr))
        label(ctx, 880, 1360, 'РОТ', RED, tr, t, 64)

def s6(ctx, t):
    t0 = SC[5]; tk = T('куст') - 0.1; th = T('хищника') - 0.1; tn = T('настоящего') - 0.1; t100 = T('сто') - 0.1; t1 = T('один') - 0.1
    sh = 5*smooth((t - tn)/0.2)*(1 - smooth((t - tn - 0.6)/0.4))
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t, sh)
    savanna(ctx)
    real = smooth((t - tn)/0.3)
    grass_eyes(ctx, 160, 1170, 1.05, t, real)
    bush(ctx, 830, 1080, 1.0, t)
    scared = smooth((t - tk)/0.3)
    person(ctx, 520, 1560, 0.78, CAVE, dict(look=((-1, 0) if real > 0.5 else (1, -0.2)), brow=0.9*scared, mouth=0.4*scared + 0.5*real, sweat=scared > 0.5,
                                           la=(15, 10), ra=(40, 30)))
    if t < tk: label(ctx, 540, 200, 'ЗАЧЕМ?', NAVY, t0 + 0.05, t, 70)
    if t > t100: pop_card(ctx, 540, 230, 700, 130, t100, t, '100 РАЗ — КУСТ', GREEN)
    if t > t1: pop_card(ctx, 540, 400, 700, 130, t1, t, '1 РАЗ — ХИЩНИК', RED)
    burst(ctx, 830, 760, 0.55, th, t, 'ХИЩНИК?', ORANGE, 0.9, 90)

def s7(ctx, t):
    t0 = SC[6]; ts = T('сиднея') - 0.1; to = T('обрабатывает') - 0.1; tn = T('настоящие') - 0.1
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    # screen
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, 130 + 10, 380 + 14, 820, 560, 40); ctx.fill()
    setc(ctx, hexc('#1E1B2A')); rrect(ctx, 130, 380, 820, 560, 40); ctx.fill()
    setc(ctx, hexc('#2A2840')); rrect(ctx, 160, 410, 370, 500, 28); ctx.fill(); rrect(ctx, 550, 410, 370, 500, 28); ctx.fill()
    # real face (left)
    fx, fy = 345, 580
    setc(ctx, SKIN); circle(ctx, fx, fy, 105); ctx.fill()
    setc(ctx, HAIR); ctx.new_path(); ctx.arc(fx, fy - 10, 110, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, fx + sd*38, fy + 10, 26, 30); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, fx + sd*38, fy + 14, 8); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(fx - 32, fy + 55); ctx.curve_to(fx - 15, fy + 78, fx + 15, fy + 78, fx + 32, fy + 55); ctx.close_path(); ctx.fill()
    socket(ctx, 735, 580, 0.62, t)
    g = smooth((t - to)/0.4)
    for bx in (345, 735):
        bigbrain(ctx, bx, 820, 0.42, t, glow=g)
    if t > T('почти') - 0.1:
        mtext(ctx, '≈', 540, 860, 120, YELLOW[:3] + (smooth((t - T('почти') + 0.1)/0.3),))
    person(ctx, 830, 1560, 0.55, SCI1, dict(la=(100, 40), ra=(15, -10), smile=0.5, look=(-1, -0.3)))
    label(ctx, 540, 190, 'УЧЁНЫЕ ИЗ СИДНЕЯ', NAVY, ts, t, 56) if t > ts else None
    if t > tn: pop_card(ctx, 470, 1030, 640, 120, tn, t, 'ПОЧТИ ОДИНАКОВО', GREEN)

def s8(ctx, t):
    t0 = SC[7]; tl = T('лица', 2) - 0.1; to = T('обезьяны') - 0.1
    if t < tl:
        cam(ctx, 1.02 + 0.015*(t - t0), 540, 960, t)
        bg_lab(ctx, '#3B3350', '#2A2438')
        pop_card(ctx, 540, 820, 640, 190, t0 + 0.05, t, 'ПОВОРОТ!', RED, size1=96)
        return
    cam(ctx, 1.0 + 0.015*(t - tl), 540, 960, t)
    sky(ctx, '#7FC49A', '#3E8A58')
    setc(ctx, hexc('#2F6E45')); ctx.rectangle(-900, 1300, 2900, 1200); ctx.fill()
    for i, lx in enumerate((60, 1020)):
        setc(ctx, hexc('#4FA36B')); ellipse(ctx, lx, 300 + 80*i, 220, 140); ctx.fill()
    tree_knot(ctx, 760, 1340, 1.0, t)
    wow = smooth((t - to)/0.3)
    monkey(ctx, 300, 1420, 0.95, t, look=(1, -0.3), wow=wow)
    if t > to: label(ctx, 540, 190, 'ОБЕЗЬЯНЫ ТОЖЕ!', NAVY, to, t, 60)

def s9(ctx, t):
    t0 = SC[8]; tm = T('мужскими') - 0.1
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    ks = [smooth((t - tm - 0.15*i)/0.3) for i in range(3)]
    socket(ctx, 250, 760, 0.7, t, must=ks[0])
    house(ctx, 820, 800, 0.75, must=ks[1])
    car_front(ctx, 540, 1200, 0.7, t, must=ks[2])
    if t > tm: pop_card(ctx, 540, 280, 760, 150, tm, t, 'ЧАЩЕ — МУЖСКИЕ', NAVY)
    else: label(ctx, 540, 280, 'А ЛЮДИ…', NAVY, t0 + 0.05, t, 64)

def s10(ctx, t):
    t0 = SC[9]; tp = T('пиши') - 0.1
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    wall(ctx, '#3E6E8C', '#2C4F66', '#22394A')
    socket(ctx, 190, 820, 0.6, t, blink=(0.8 < ((t - t0) % 2.2) < 0.92))
    house(ctx, 880, 760, 0.55)
    person(ctx, 540, 1560, 0.82, HERO, dict(smile=0.8, look=(0, -0.2), la=(150, 40), ra=(150, 40)))
    label(ctx, 540, 190, 'А НА ТЕБЯ ЧТО СМОТРЕЛО?', NAVY, t0 + 0.05, t, 52)
    if t > tp: label(ctx, 540, 320, 'ПИШИ В КОММЕНТАХ', RED, tp, t, 52)

SC = [0.0] + [w - 0.07 for w in (PREV('машины', 0, 2), T('это'), T('мозг'), T('две'), T('зачем'), T('учёные'), PREV('теперь'), PREV('люди'), PREV('тебя', 1, 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
