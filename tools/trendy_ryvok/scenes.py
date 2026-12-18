# ================= «Почему дёргаешься, когда засыпаешь» — scenes =================
KEYS = {'ПАДАЕШЬ!', 'ДЁРНУЛСЯ', 'КРОВАТИ.', 'СЕМИ', 'ДЕСЯТИ.', 'ГИПНИЧЕСКИЙ', 'РЫВОК.', 'РАССЛАБЛЯЮТСЯ.', 'МОЗГ', 'ПАДАЕМ!', 'ТРЕВОГУ:',
        'ДЕРЖИСЬ!', 'ПОВОРОТ.', 'МИЛЛИОНЫ', 'ДЕРЕВЬЯХ.', 'ВЕТКИ.', 'ВЫЖИЛ.', 'ГИПОТЕЗА,', 'КОФЕ,', 'НЕРВНИЧАЕТ', 'ВЫСЫПАЕТСЯ.',
        'БЕЗОПАСНО.', 'КОММЕНТАРИЯХ.'}
PJ = dict(top=hexc('#E8833A'), pants=hexc('#C96A3A'), shoes=hexc('#E8B48F'), hair=hexc('#2A1A12'))
PJ2 = dict(top=hexc('#4FA36B'), pants=hexc('#3C7D52'), shoes=hexc('#E8B48F'), hair=hexc('#5A3A22'))
NAVY = hexc('#2E4A6B'); DARK = hexc('#141414')
FUR = hexc('#7A4E30'); FUR2 = hexc('#5F3B23'); FACE = hexc('#DDAE82')
BARK = hexc('#6B4630'); BARK2 = hexc('#553624'); LEAF = hexc('#3E7D4F'); LEAF2 = hexc('#4FA36B')

def moon(ctx, x, y, r, bg):
    # real crescent path (no masking circle, works on gradients)
    setc(ctx, hexc('#F1E6CF')); d = 0.55*r; rr = 0.88*r
    a = (r*r + d*d - rr*rr)/(2*d); th = math.acos(a/r); ph = math.atan2(math.sqrt(r*r - a*a), a - d)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4); ctx.new_path()
    ctx.arc(0, 0, r, th, 2*math.pi - th); ctx.arc_negative(d, 0, rr, 2*math.pi - ph, ph); ctx.close_path(); ctx.fill(); ctx.restore()

def stars(ctx, t, n=60, seed=3, ymax=2000):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, ymax); r = rnd.uniform(2, 6)
        setc(ctx, (1, 1, 1, 0.5 + 0.4*math.sin(t*3 + i))); circle(ctx, x, y, r); ctx.fill()

def bed_top(ctx, t, pose, outfit=PJ, dx=0.0, dy=0.0, blanket=0.0):
    """bed seen from above: head on the pillow, blanket over the body"""
    setc(ctx, hexc('#3A3158')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#453B68'))
    for i in range(-3, 9): ctx.rectangle(i*180, -400, 8, 2800); ctx.fill()
    setc(ctx, hexc('#57446F')); ellipse(ctx, 540, 1120, 520, 520); ctx.fill()          # rug
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, 232, 420, 640, 1030, 50); ctx.fill()
    setc(ctx, hexc('#8A5A35')); rrect(ctx, 210, 400, 660, 1030, 46); ctx.fill()
    setc(ctx, hexc('#6E4629')); rrect(ctx, 210, 400, 660, 90, 40); ctx.fill()
    setc(ctx, hexc('#E9E2D4')); rrect(ctx, 245, 480, 590, 920, 36); ctx.fill()
    setc(ctx, hexc('#CFC6B6')); rrect(ctx, 322, 528, 436, 250, 80); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, 322, 516, 436, 250, 80); ctx.fill()
    s = 0.86; hx, hy = 540 + dx, 660 + dy
    person(ctx, hx, hy + 680*s, s, outfit, pose)
    by = 905 + blanket
    setc(ctx, hexc('#3F7FB0')); rrect(ctx, 232, by, 616, 1420 - by, 44); ctx.fill()
    setc(ctx, hexc('#7FB8DE')); rrect(ctx, 232, by, 616, 90, 40); ctx.fill()
    setc(ctx, hexc('#5394C4'))
    for i, (px, py) in enumerate(((350, 130), (540, 190), (730, 130), (350, 300), (730, 300), (540, 390))):
        if by + py + 30 < 1410: circle(ctx, px, by + py, 26); ctx.fill()

def bolt(ctx, x, y, s, a=1.0, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); setc(ctx, YELLOW[:3] + (a,))
    for i, (px, py) in enumerate(((20, -110), (-45, 15), (-5, 15), (-25, 110), (50, -25), (8, -25))):
        (ctx.move_to if i == 0 else ctx.line_to)(px, py)
    ctx.close_path(); ctx.fill(); ctx.restore()

def heart(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED)
    ctx.move_to(0, 60); ctx.curve_to(-110, -20, -60, -90, 0, -35); ctx.curve_to(60, -90, 110, -20, 0, 60); ctx.fill(); ctx.restore()

def limb(ctx, pts, w, col):
    setc(ctx, col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def ape(ctx, x, y, s, hands, feet, look=(0, 0), closed=False, mouth=0.0, smile=0.0, rot=0.0, behind=False):
    """tree ancestor. origin = pelvis; hands/feet are local targets [(elbow, hand), ...]"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for (kn, ft), sx in zip(feet, (-45, 45)):
        limb(ctx, [(sx, -10), kn, ft], 58, FUR2); setc(ctx, FACE); ellipse(ctx, ft[0], ft[1], 40, 24); ctx.fill()
    setc(ctx, FUR); rrect(ctx, -100, -250, 200, 290, 90); ctx.fill()
    setc(ctx, FACE); ellipse(ctx, 0, -95, 62, 90); ctx.fill()
    hy = -340
    for sx in (-1, 1):
        setc(ctx, FUR2); circle(ctx, sx*122, hy + 5, 38); ctx.fill(); setc(ctx, FACE); circle(ctx, sx*122, hy + 5, 22); ctx.fill()
    setc(ctx, FUR); circle(ctx, 0, hy, 122); ctx.fill()
    setc(ctx, FACE); circle(ctx, -40, hy - 5, 52); ctx.fill(); circle(ctx, 40, hy - 5, 52); ctx.fill(); ellipse(ctx, 0, hy + 52, 78, 56); ctx.fill()
    for ex in (-40, 40):
        if closed:
            setc(ctx, HAIR); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(ex, hy - 14, 24, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
        else:
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, hy - 6, 32, 36); ctx.fill()
            setc(ctx, DARK); circle(ctx, ex + look[0]*12, hy - 6 + look[1]*12, 9); ctx.fill()
    setc(ctx, FUR2); circle(ctx, -10, hy + 36, 6); ctx.fill(); circle(ctx, 10, hy + 36, 6); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if smile > 0: ctx.move_to(-38, hy + 60); ctx.curve_to(-20, hy + 60 + 34*smile, 20, hy + 60 + 34*smile, 38, hy + 60); ctx.close_path(); ctx.fill()
    else: ellipse(ctx, 0, hy + 72, 18 + 8*mouth, 5 + 22*mouth); ctx.fill()
    for (el, hd), sx in zip(hands, (-88, 88)):
        limb(ctx, [(sx, -205), el, hd], 54, FUR); setc(ctx, FACE); circle(ctx, hd[0], hd[1], 30); ctx.fill()
    ctx.restore()

def leaves(ctx, x, y, s, t, seed=1):
    rnd = random.Random(seed)
    for i in range(11):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 150)
        setc(ctx, LEAF if i % 2 else LEAF2)
        circle(ctx, x + (math.cos(a)*r*1.5 + 5*math.sin(t*1.5 + i))*s, y + math.sin(a)*r*0.8*s, rnd.uniform(70, 110)*s); ctx.fill()

BR_Y = 1010
def jungle(ctx, t):
    sky(ctx, '#2A2350', '#B8613F', -400, 2100)
    stars(ctx, t, 40, 5, 700); moon(ctx, 430, 450, 62, '#39294F')
    setc(ctx, hexc('#4A3248'))
    for i in range(7): ellipse(ctx, -60 + i*200, 1560, 190, 170 + 50*(i % 3)); ctx.fill()
    setc(ctx, hexc('#2F2A33')); ctx.rectangle(-900, 1560, 2900, 900); ctx.fill()
    # trunk and branch
    setc(ctx, BARK); ctx.move_to(60, 2300); ctx.curve_to(150, 1500, 130, 700, 120, -400); ctx.line_to(330, -400); ctx.curve_to(310, 700, 320, 1500, 420, 2300); ctx.close_path(); ctx.fill()
    setc(ctx, BARK2)
    for yy in (300, 620, 1230, 1480): rrect(ctx, 190, yy, 22, 120, 11); ctx.fill()

def branch(ctx, t):
    setc(ctx, BARK); ctx.move_to(250, BR_Y - 10); ctx.curve_to(500, BR_Y - 5, 750, BR_Y + 10, 1000, BR_Y - 40)
    ctx.line_to(1000, BR_Y - 10); ctx.curve_to(750, BR_Y + 70, 500, BR_Y + 80, 250, BR_Y + 90); ctx.close_path(); ctx.fill()
    leaves(ctx, 1010, BR_Y - 40, 0.75, t, 2); leaves(ctx, 180, 130, 1.5, t, 4)

# ---------- s1: almost asleep ----------
def s1(ctx, t):
    cam(ctx, 1.08 + 0.03*t, 540, 860, t)
    bed_top(ctx, t, dict(blink=True, smile=0.25, la=(10, 0), ra=(10, 0)), dy=4*math.sin(t*2))
    zzz(ctx, 700, 560, t, 1.0, 1.3)

# ---------- s2: falling ----------
def s2(ctx, t):
    t0 = SC[1]; u = t - t0
    cam(ctx, 1.0 + 0.1*u, 540, 900, t, shake=10)
    sky(ctx, '#141A3C', '#4A3B8A', -400, 2400)
    rnd = random.Random(9)
    for i in range(34):
        x = rnd.uniform(-80, 1160); L = rnd.uniform(120, 320); sp = rnd.uniform(2200, 3400)
        y = 2300 - ((rnd.uniform(0, 2800) + sp*u) % 2800)
        setc(ctx, (1, 1, 1, 0.25)); rrect(ctx, x, y, 10, L, 5); ctx.fill()
    for i in range(3):
        y = 2500 - ((i*1000 + 2600*u) % 3000); cloud(ctx, (40, 760, 260)[i], y, 1.0, hexc('#5A4FA0'))
    ctx.save(); ctx.translate(540, 900); ctx.rotate(0.35*math.sin(u*5 + 0.6)); ctx.translate(-540, -900)
    f = 12*math.sin(t*30)
    person(ctx, 540, 1250, 0.95, PJ, dict(la=(140 + f, 25), ra=(140 - f, 25), mouth=1.0, brow=-1.0, look=(0, 0.7)))
    ctx.restore()

# ---------- s3: jolt, heart pounding, just in bed ----------
def s3(ctx, t):
    t0 = SC[2]; u = t - t0
    j = math.exp(-u*2.2)
    cam(ctx, 1.16 - 0.05*smooth(u/3), 540, 860, t, shake=40*j)
    calm = smooth((t - T('просто') + 0.2)/0.5)
    f = 25*j*math.sin(u*40)
    bed_top(ctx, t, dict(la=(lerp(105, 30, calm) + f, lerp(50, 5, calm)), ra=(lerp(105, 30, calm) - f, lerp(50, 5, calm)), mouth=lerp(0.9, 0.15, calm),
                         brow=-0.8, sweat=True, look=(0.8*math.sin(t*5)*calm, 0)), dy=-25*j, blanket=70*(1 - j)*(1 - calm) + 15)
    if t < T('сердце') - 0.1:
        a = 1 - smooth((u - 0.6)/0.4)
        bolt(ctx, 130, 640, 1.2, a); bolt(ctx, 950, 640, 1.2, a, -1)
    if t > T('сердце') - 0.1:
        k = popin(t, T('сердце') - 0.1); b = 1 + 0.2*abs(math.sin(t*9))
        heart(ctx, 900, 560, 1.15*k*b)
        for r in (0, 1):
            ph = (t*2.8 + r*0.5) % 1.0
            setc(ctx, RED[:3] + ((1 - ph)*0.6*k,)); ctx.set_line_width(8); circle(ctx, 900, 552, 90 + 70*ph); ctx.stroke()

# ---------- s4: 7 of 10 ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    cols = ['#E8833A', '#4FA36B', '#5FA8D3', '#D9483B', '#F4BE3C', '#B5654A', '#7AAE3E']; hairs = ['#2A1A12', '#5A3A22', '#1E1B1A']
    st = T('семи') - 0.7
    for i in range(10):
        x = 164 + (i % 5)*188; y = 980 + (i//5)*390; on = i < 7 and t > st + i*0.12
        if i < 7:
            u = t - (st + i*0.12); hop = 45*math.sin(math.pi*clamp(u/0.3)) if on else 0
            o = dict(top=hexc(cols[i]), pants=NAVY, shoes=DARK, hair=hexc(hairs[i % 3]))
            if on:
                setc(ctx, YELLOW[:3] + (0.22,)); circle(ctx, x, y - 170, 100); ctx.fill()
                person(ctx, x, y - hop, 0.4, o, dict(la=(150, 12), ra=(150, 12), mouth=0.8, brow=-0.6))
            else: person(ctx, x, y, 0.4, o, dict(look=(0, 0)))
        else:
            o = dict(top=hexc('#6A6478'), pants=hexc('#4A4558'), shoes=hexc('#2A2735'), hair=hexc('#3A3548'))
            person(ctx, x, y, 0.4, o, dict(look=(-0.8, 0)))
    pop_card(ctx, 540, 400, 620, 190, T('семи') - 0.15, t, 'ПОЧТИ 7 ИЗ 10', RED, size1=80)

# ---------- s5: the name ----------
def s5(ctx, t):
    t0 = SC[4]
    tw = T('рывок') - 0.1; j = math.exp(-max(0, t - tw)*3) if t > tw else 0
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t, shake=26*j)
    bg_lab(ctx, '#4A3358', '#2A2036')
    f = 30*j*math.sin(t*45)
    aw = t > tw
    person(ctx, 540, 1400 - 60*j, 0.88, PJ, dict(blink=not aw, la=((110 + f) if aw else 12, 35 if aw else 5), ra=((110 - f) if aw else 12, 35 if aw else 5),
                                                mouth=0.9 if aw else 0.0, brow=-0.8 if aw else 0))
    if aw:
        bolt(ctx, 150, 800, 1.2*popin(t, tw)); bolt(ctx, 930, 800, 1.2*popin(t, tw), 1.0, -1)
    else: zzz(ctx, 700, 760, t, 1.0, 1.2)
    pop_card(ctx, 540, 330, 820, 170, T('гипнический') - 0.12, t, 'ГИПНИЧЕСКИЙ', NAVY, size1=92)
    pop_card(ctx, 540, 530, 520, 170, tw, t, 'РЫВОК', RED, size1=100)

# ---------- s6: muscles relax ----------
def gauge(ctx, x, y, h, v, col):
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, x - 62, y - 2, 140, h + 14, 34); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, x - 70, y - 10, 140, h + 20, 34); ctx.fill()
    setc(ctx, hexc('#D8D2C6')); rrect(ctx, x - 54, y + 6, 108, h - 12, 24); ctx.fill()
    hh = max(40, (h - 12)*v); setc(ctx, col); rrect(ctx, x - 54, y + h - 6 - hh, 108, hh, 24); ctx.fill()

def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky(ctx, '#232A52', '#3B3566', -400, 2400); stars(ctx, t, 40, 3, 900); moon(ctx, 880, 300, 60, '#262C55')
    k = smooth((t - T('мышцы') + 0.1)/1.1)
    ctx.save(); ctx.translate(400, 1400); ctx.rotate(0.05*k*math.sin(t*1.5)); ctx.translate(-400, -1400)
    person(ctx, 400, 1400, 0.95, PJ, dict(la=(lerp(60, 4, k), lerp(60, 2, k)), ra=(lerp(60, 4, k), lerp(60, 2, k)), lid=0 if k > 0.75 else 1.0*k, blink=k > 0.75,
                                         bow=0.0, mouth=0.1))
    ctx.restore()
    gauge(ctx, 850, 620, 640, 1 - 0.88*k, GREEN if k < 0.5 else (YELLOW if k < 0.8 else RED))
    label(ctx, 850, 520, 'МЫШЦЫ', NAVY, T('мышцы') - 0.15, t, 50)
    if k > 0.8: zzz(ctx, 560, 700, t, 1.0, 1.2)

# ---------- s7/s8: the brain at the control desk ----------
def desk(ctx, t, alarm, press, mood):
    wall = ('#5A2230', '#34161F') if alarm and math.sin(t*14) > 0 else (('#4A2233', '#2A1620') if alarm else ('#2C3358', '#1C2038'))
    sky(ctx, wall[0], wall[1], -400, 2400)
    # monitor with the body
    setc(ctx, hexc('#15182A')); rrect(ctx, 250, 250, 580, 480, 40); ctx.fill()
    setc(ctx, hexc('#7A2A30' if alarm else '#27506B')); rrect(ctx, 280, 280, 520, 420, 24); ctx.fill()
    ctx.save(); rrect(ctx, 280, 280, 520, 420, 24); ctx.clip()
    fall = mood == 'fall'
    if fall:
        for i in range(9):
            yy = 720 - ((i*97 + t*900) % 520); setc(ctx, (1, 1, 1, 0.3)); rrect(ctx, 310 + i*56, yy, 8, 90, 4); ctx.fill()
        ctx.save(); ctx.translate(540, 490); ctx.rotate(0.35*math.sin(t*7)); ctx.translate(-540, -490)
        person(ctx, 540, 655, 0.44, PJ, dict(la=(140, 20), ra=(140, 20), mouth=1.0, brow=-1)); ctx.restore()
    else:
        person(ctx, 540, 690, 0.46, PJ, dict(blink=True, la=(4, 0), ra=(4, 0)))
        sy = 290 + (t*260 % 400); setc(ctx, (0.6, 0.95, 1, 0.5)); ctx.rectangle(280, sy, 520, 8); ctx.fill()
    ctx.restore()
    # brain operator
    by = 1010 + (8*math.sin(t*25) if alarm else 5*math.sin(t*2))
    hx = 800; hyy = 1190 + 22*press
    limb(ctx, [(650, by + 40), (760, by + 10 + 30*press), (hx, hyy - 20)], 30, BRAIN2)
    limb(ctx, [(430, by + 40), (340, by + 90), (300, 1225)], 30, BRAIN2)
    brain(ctx, 540, by, 1.15, t)
    if mood == 'sleepy':
        for ex in (-35, 35):
            setc(ctx, BRAIN2); ctx.rectangle(540 + (ex - 25)*1.15, by - 32, 58, 34); ctx.fill()
    if alarm:
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 540, by + 62, 24, 20); ctx.fill()
    # desk
    setc(ctx, hexc('#55506E')); rrect(ctx, 100, 1230, 880, 240, 40); ctx.fill()
    setc(ctx, hexc('#6C6788')); rrect(ctx, 100, 1230, 880, 60, 30); ctx.fill()
    for i in range(5):
        on = (int(t*6) + i) % 3 == 0; setc(ctx, (YELLOW if on else hexc('#3E3A54'))); circle(ctx, 190 + i*90, 1370, 26); ctx.fill()
    setc(ctx, hexc('#2A2735')); rrect(ctx, 700, 1205, 200, 50, 20); ctx.fill()
    setc(ctx, RED); rrect(ctx, 725, 1165 + 26*press, 150, 60 - 20*press, 24); ctx.fill()
    for (el, hd) in (((0, 0), (hx, hyy - 40)), ((0, 0), (300, 1225))):
        setc(ctx, BRAIN); circle(ctx, hd[0], hd[1], 28); ctx.fill()
    if alarm:
        for sx in (130, 950):
            setc(ctx, (1, 0.35, 0.3, 0.25 + 0.2*math.sin(t*14))); circle(ctx, sx, 330, 110); ctx.fill()
            setc(ctx, RED); ctx.new_path(); ctx.arc(sx, 350, 55, math.pi, 2*math.pi); ctx.close_path(); ctx.fill(); setc(ctx, hexc('#2A2735')); rrect(ctx, sx - 65, 348, 130, 26, 10); ctx.fill()

def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    tn = T('он') - 0.1
    desk(ctx, t, False, 0.0, 'sleepy' if t < tn else 'ok')
    label(ctx, 540, 190, 'МОЗГ ЕЩЁ НЕ СПИТ' if t < T('тело') - 0.15 else 'ТЕЛО ОБМЯКЛО', NAVY, t0 + 0.1 if t < T('тело') - 0.15 else T('тело') - 0.15, t, 56)

def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.02 + 0.015*(t - t0), 540, 900, t, shake=12)
    p = smooth((t - T('держись') + 0.12)/0.1)
    desk(ctx, t, True, p, 'fall')
    label(ctx, 540, 190, 'МЫ ПАДАЕМ!', RED, T('падаем') - 0.1, t, 64)
    burst(ctx, 800, 930, 0.95, T('держись') - 0.05, t, 'ДЕРЖИСЬ!', YELLOW, dur=4, size=80)

# ---------- s9: twist, millions of years ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    sky(ctx, '#3A2350', '#B8613F', -400, 2300)
    tr = T('возможно') - 0.15
    if t < tr:
        burst(ctx, 540, 820, 1.6, t0, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90); return
    cx, cy = 540, 860
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, cx + 10, cy + 16, 330); ctx.fill()
    setc(ctx, hexc('#8A5A35')); circle(ctx, cx, cy, 330); ctx.fill()
    setc(ctx, WHITE); circle(ctx, cx, cy, 285); ctx.fill()
    setc(ctx, hexc('#2A2438'))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(12):
        a = i*math.pi/6; ctx.set_line_width(14 if i % 3 == 0 else 7)
        ctx.move_to(cx + math.cos(a)*235, cy + math.sin(a)*235); ctx.line_to(cx + math.cos(a)*260, cy + math.sin(a)*260); ctx.stroke()
    a = -(t - tr)*9
    ctx.set_line_width(22); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a/6 - 1)*140, cy + math.sin(a/6 - 1)*140); ctx.stroke()
    ctx.set_line_width(13); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a)*205, cy + math.sin(a)*205); ctx.stroke()
    setc(ctx, RED); circle(ctx, cx, cy, 24); ctx.fill()
    # rewind arrows
    for sx in (-1, 0):
        setc(ctx, YELLOW); x = 540 + sx*90 + 10*math.sin(t*8) + 45
        ctx.move_to(x - 45, 400); ctx.line_to(x + 35, 345); ctx.line_to(x + 35, 455); ctx.close_path(); ctx.fill()
    pop_card(ctx, 540, 1290, 800, 170, T('миллионы') - 0.15, t, 'МИЛЛИОНЫ ЛЕТ', RED, size1=90)

# ---------- s10: ancestors sleep in trees, one falls ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.012*(t - t0), 560, 940, t)
    jungle(ctx, t)
    tf = T('полетел') - 0.1; tr = T('расслабился') - 0.1
    rel = smooth((t - tr)/1.2)
    if t < tf:
        branch(ctx, t)
        ape(ctx, 620, BR_Y - 40, 0.95, [((-150, -110), (-70, -20)), ((150, -110), (70, -20))], [((-90, 60), (-70, 170)), ((90, 60), (70, 170))],
            closed=True, mouth=0.1, rot=0.04*math.sin(t*1.6) + 0.38*rel)
        zzz(ctx, 760, 560, t, 1.0, 1.3)
        label(ctx, 540, 250, 'СПАЛИ НА ДЕРЕВЬЯХ', NAVY, T('спали') - 0.1, t, 54)
    else:
        u = t - tf
        branch(ctx, t)
        ape(ctx, 650 - 110*u, BR_Y - 60 + 120*u + 520*u*u, 0.9, [((-190, -260), (-230, -380)), ((190, -260), (230, -380))], [((-130, 60), (-190, 130)), ((130, 60), (190, 130))],
            look=(0, 0.8), mouth=1.0, rot=0.38 - 0.75*u)
        rnd = random.Random(4)
        for i in range(9):
            lx = 560 + rnd.uniform(-200, 320); ly = BR_Y - 40 + rnd.uniform(-60, 60) + u*rnd.uniform(90, 260)
            setc(ctx, LEAF2 if i % 2 else YELLOW); ctx.save(); ctx.translate(lx, ly); ctx.rotate(u*3 + i); ellipse(ctx, 0, 0, 26, 12); ctx.fill(); ctx.restore()

# ---------- s11: the one who jerked survived ----------
def s11(ctx, t):
    t0 = SC[10]; u = t - t0
    j = math.exp(-max(0, t - T('дёрнулся') + 0.1)*3) if t > T('дёрнулся') - 0.1 else 0
    cam(ctx, 1.0 + 0.012*u, 560, 1150, t, shake=22*j)
    jungle(ctx, t); branch(ctx, t)
    ok = t > T('выжил') - 0.15
    sw = 0.10*math.sin(u*3.2)
    bx, by = 620, BR_Y + 35
    ctx.save(); ctx.translate(bx, by); ctx.rotate(sw)
    ape(ctx, 0, 440, 0.82, [((-135, -380), (-105, -540)), ((135, -380), (105, -540))], [((-80, 80), (-60, 170)), ((80, 80), (60, 170))],
        look=(0, -0.6 if not ok else 0), mouth=0.8 if not ok else 0, smile=1.0 if ok else 0)
    ctx.restore()
    if not ok:
        bolt(ctx, 400, 1290, 1.0*popin(t, T('дёрнулся') - 0.1)); bolt(ctx, 900, 1290, 1.0*popin(t, T('дёрнулся') - 0.1), 1, -1)
    check(ctx, 900, 800, 1.2, popin(t, T('выжил') - 0.15))
    label(ctx, 560, 620, 'УСПЕЛ СХВАТИТЬСЯ', NAVY, T('вовремя') - 0.1, t, 54)

# ---------- s12: it is a hypothesis ----------
def s12(ctx, t):
    t0 = SC[11]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#35506B', '#22303F')
    person(ctx, 540, 1400, 0.95, SCI, dict(la=(50, 60), ra=(50, 60), look=(0.7*math.sin(t*2), -0.5), brow=0.6, flat=True))
    for i, (x, y, sz) in enumerate(((190, 700, 190), (880, 660, 230), (150, 1080, 130), (940, 1050, 140))):
        k = popin(t, T('точного') - 0.15 + 0.15*i)
        if k > 0: mtext(ctx, '?', x, y + 12*math.sin(t*3 + i), int(max(2, sz*k)), YELLOW)
    pop_card(ctx, 540, 400, 660, 170, T('гипотеза') - 0.12, t, 'ГИПОТЕЗА', RED, size1=96)

# ---------- s13: coffee, nerves, lack of sleep ----------
def row(ctx, y, t_in, t, txt, icon):
    if t < t_in: return
    k = popin(t, t_in)
    ctx.save(); ctx.translate(540, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -422, -118, 860, 260, 50); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -430, -130, 860, 260, 50); ctx.fill()
    ctx.save(); ctx.translate(-290, 0); icon(ctx, t); ctx.restore()
    sz = _fit(txt, 76, 500); mtext(ctx, txt, 125, sz*0.36, sz, hexc('#2A2438'))
    ctx.restore()
def ic_cup(ctx, t):
    setc(ctx, RED); ctx.set_line_width(20); ctx.new_path(); ctx.arc(62, 10, 34, -math.pi/2, math.pi/2); ctx.stroke()
    rrect(ctx, -70, -35, 135, 120, 30); ctx.fill(); setc(ctx, hexc('#4A2A1A')); ellipse(ctx, -2, -32, 58, 16); ctx.fill()
    setc(ctx, hexc('#B8B4AC')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-30, 25):
        ctx.move_to(dx, -58); ctx.curve_to(dx - 16, -75, dx + 16 + 6*math.sin(t*4), -88, dx, -106); ctx.stroke()
def ic_nerv(ctx, t):
    setc(ctx, SKIN); jx = 3*math.sin(t*40); circle(ctx, jx, 22, 82); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        ctx.move_to(jx + sd*48, -20); ctx.line_to(jx + sd*16, -8); ctx.stroke()
        setc(ctx, hexc('#FFFFFF')); circle(ctx, jx + sd*30, 16, 22); ctx.fill(); setc(ctx, DARK); circle(ctx, jx + sd*30, 18, 6); ctx.fill(); setc(ctx, HAIR)
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(jx - 34, 68)
    for i in range(1, 7): ctx.line_to(jx - 34 + i*11.5, 68 + (8 if i % 2 else -6))
    ctx.stroke()
    setc(ctx, RED); ctx.set_line_width(9); ctx.new_path()
    for i in range(60):
        a = i*0.55 + t*3; r = 14 + 14*math.sin(i*0.9); x = jx + math.cos(a)*r*2.0; y = -84 + math.sin(a)*r*0.9
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
def ic_clock(ctx, t):
    setc(ctx, NAVY); circle(ctx, 0, 0, 98); ctx.fill(); setc(ctx, hexc('#F1E6CF')); circle(ctx, 0, 0, 80); ctx.fill()
    setc(ctx, DARK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
    ctx.move_to(0, 0); ctx.line_to(42, 0); ctx.stroke(); ctx.set_line_width(8); ctx.move_to(0, 0); ctx.line_to(0, -62); ctx.stroke()
    setc(ctx, RED); circle(ctx, 0, 0, 10); ctx.fill()
def s13(ctx, t):
    t0 = SC[12]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#4A3358', '#2A2036')
    label(ctx, 540, 290, 'ДЁРГАЕТ ЧАЩЕ, ЕСЛИ…', NAVY, t0 + 0.15, t, 56)
    tc = T('пьёт') - 0.1; u = t - T('дёргаются'); j = math.exp(-u*3) if u > 0 else 0; f = 25*j*math.sin(u*45)
    k0 = 1 - smooth((t - tc + 0.12)/0.14)
    if k0 > 0.01:
        ctx.save(); ctx.translate(540, 900); ctx.scale(k0, k0); ctx.translate(-540, -900)
        up = u > 0
        person(ctx, 540, 1400 - 50*j, 0.95, PJ, dict(la=((105 + f) if up else 12, 35 if up else 5), ra=((105 - f) if up else 12, 35 if up else 5), mouth=0.9 if up else 0.1,
                                                  brow=-0.8 if up else 0, blink=not up))
        if up: bolt(ctx, 150, 800, 1.1); bolt(ctx, 930, 800, 1.1, 1, -1)
        ctx.restore()
    row(ctx, 540, T('пьёт') - 0.1, t, 'МНОГО КОФЕ', ic_cup)
    row(ctx, 850, T('нервничает') - 0.1, t, 'НЕРВЫ', ic_nerv)
    row(ctx, 1160, T('не', 2) - 0.1, t, 'НЕДОСЫП', ic_clock)

# ---------- s14: usually harmless ----------
def s14(ctx, t):
    cam(ctx, 1.06 + 0.012*(t - SC[13]), 540, 860, t)
    bed_top(ctx, t, dict(blink=True, smile=0.8, la=(10, 0), ra=(10, 0)), dy=4*math.sin(t*2))
    zzz(ctx, 700, 560, t, 1.0, 1.2)
    check(ctx, 840, 1010, 1.2, popin(t, T('безопасно') - 0.05))
    label(ctx, 540, 300, 'ОБЫЧНО БЕЗОПАСНО', GREEN, SC[13] + 0.1, t, 58)

# ---------- s15: CTA ----------
def s15(ctx, t):
    t0 = SC[14]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky(ctx, '#232A52', '#3B3566', -400, 2400); stars(ctx, t, 40, 3, 1200); moon(ctx, 540, 620, 60, '#282E58')
    f = 10*math.sin(t*6)
    person(ctx, 300, 1400, 0.82, PJ, dict(look=(0.7, 0), brow=0.5, mouth=0.4, ra=(120 + f, 30)))
    person(ctx, 780, 1400, 0.82, PJ2, dict(look=(-0.7, 0), smile=0.6, la=(120 - f, 30)))
    label(ctx, 540, 290, 'А ТЫ ПАДАЛ ВО СНЕ?', RED, t0 + 0.05, t, 64)
    if t > T('пиши') - 0.15: label(ctx, 540, 440, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.15, t, 52)

SC = [0.0, PREV('вдруг') - 0.05, T('дёрнулся') - 0.1, T('такое') - 0.12, T('этого') - 0.3, T('когда') - 0.12, PREV('мозг') - 0.12,
      T('значит') - 0.12, PREV('теперь') - 0.12, T('наши') - 0.12, T('кто') - 0.12, T('это') - 0.12, T('зато') - 0.12, T('обычно') - 0.12, PREV('ты', 2) - 0.15]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15))]
CUTS = [b for (a, b, f) in SCENES[:-1]]
