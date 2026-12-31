# ================= «Почему у снежинки шесть лучей» — scenes =================
KEYS = {'СНЕЖИНКИ', 'ШЕСТЬ', 'ШЕСТЬ.', 'ШЕСТЬ,', 'ЛУЧЕЙ?', 'ПЯТЬ', 'ВОСЕМЬ.', '1611', 'КЕПЛЕР', 'ПРАГЕ,', 'СНЕЖИНКА.',
        'КНИЖКУ', 'ПОДАРОК', 'СМОГ.', 'ТРИСТА', 'МОЛЕКУЛА', 'ВОДЫ', 'УШКАМИ.', 'МОРОЗЕ', 'ШЕСТИУГОЛЬНЫЕ', 'СОТЫ,',
        'СОТ.', 'ОДИНАКОВЫЕ', 'ВМЕСТЕ', 'ОБЛАКЕ,', 'ХОЛОДЕ.', 'НАКАЯ', 'ПИСЬМАМИ', 'НЕБА.', 'ПОГОДУ,', 'БУМАГИ?',
        'ЛУЧЕЙ,', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC'); ICE = hexc('#CFEFFF'); ICE2 = hexc('#8FD3F4')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
KEPLER = dict(top=hexc('#7A4E3A'), pants=hexc('#2A2530'), shoes=hexc('#151515'), hair=hexc('#4A3226'))
NAKAYA = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#1E1B1A'))
GROUND = 1400


def night(ctx, t, top='#10142E', bot='#2E2650', seed=3):
    sky(ctx, top, bot, -400, 2400)
    rnd = random.Random(seed)
    for i in range(60):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, 1100); r = rnd.uniform(2, 5)
        setc(ctx, (1, 1, 0.9, 0.35 + 0.3*math.sin(t*2 + i))); circle(ctx, x, y, r); ctx.fill()

def snowfall(ctx, t, n=50, seed=11, a=0.8):
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(-50, 1130); sp = rnd.uniform(60, 140); r = rnd.uniform(4, 10); ph = rnd.uniform(0, 3000)
        y = (ph + t*sp) % 2100 - 100; x = x0 + 25*math.sin(t*0.8 + i)
        setc(ctx, (1, 1, 1, a)); circle(ctx, x, y, r); ctx.fill()

def flake(ctx, x, y, s, rot=0.0, col=WHITE, grow=1.0, arms=6, a=1.0, glow=True, ok=None):
    """crystal with `arms` identical arms; grow 0..1 extends all arms together"""
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if glow:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 260)
        g.add_color_stop_rgba(0, 0.75, 0.92, 1, 0.45*a); g.add_color_stop_rgba(1, 0.75, 0.92, 1, 0)
        ctx.set_source(g); circle(ctx, 0, 0, 260); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    L = 200*grow
    for i in range(arms):
        ctx.save(); ctx.rotate(i*2*math.pi/arms)
        setc(ctx, col[:3] + (a,)); ctx.set_line_width(22)
        ctx.move_to(0, 0); ctx.line_to(0, -L); ctx.stroke()
        ctx.set_line_width(14)
        for k, bl in ((0.45, 70), (0.75, 48)):
            if grow > k:
                b = bl*min(1, (grow - k)/0.25)
                for sd in (-1, 1):
                    ctx.move_to(0, -200*k); ctx.line_to(sd*b*0.87, -200*k - b*0.5); ctx.stroke()
        ctx.restore()
    setc(ctx, col[:3] + (a,)); circle(ctx, 0, 0, 34); ctx.fill()
    setc(ctx, ICE2[:3] + (a,)); circle(ctx, 0, 0, 16); ctx.fill()
    ctx.restore()

def star_shape(ctx, x, y, r, n, col, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ang = i*2*math.pi/n - math.pi/2
        ctx.move_to(x, y); ctx.line_to(x + math.cos(ang)*r, y + math.sin(ang)*r); ctx.stroke()
    circle(ctx, x, y, 22); ctx.fill()

def qmark(ctx, x, y, s, k, col=YELLOW):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 10, 110); ctx.fill()
    setc(ctx, col); circle(ctx, 0, 0, 110); ctx.fill()
    mtext(ctx, '?', 0, 50, 150, hexc('#222222'))
    ctx.restore()

def molecule(ctx, x, y, s, t, rot=0.0, face=True, a=1.0):
    """water: red oxygen 'head' with two white hydrogen 'ears' (104.5° apart)"""
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sd in (-1, 1):
        ang = math.radians(-90 + sd*52)
        hx, hy = math.cos(ang)*120, math.sin(ang)*120
        setc(ctx, WHITE[:3] + (a,)); circle(ctx, hx, hy, 58); ctx.fill()
    setc(ctx, RED[:3] + (a,)); circle(ctx, 0, 0, 100); ctx.fill()
    if face:
        for ex in (-34, 34):
            setc(ctx, (0.98, 0.96, 0.93, a)); ellipse(ctx, ex, 0, 24, 28); ctx.fill()
            setc(ctx, (0.08, 0.08, 0.08, a)); circle(ctx, ex, 4, 8); ctx.fill()
        setc(ctx, (0.35, 0.1, 0.1, a)); ctx.move_to(-24, 40); ctx.curve_to(-10, 58, 10, 58, 24, 40); ctx.close_path(); ctx.fill()
    ctx.restore()

def hex_path(ctx, x, y, r, rot=0.0):
    for i in range(6):
        ang = rot + i*math.pi/3
        px, py = x + math.cos(ang)*r, y + math.sin(ang)*r
        ctx.line_to(px, py) if i else ctx.move_to(px, py)
    ctx.close_path()

def book(ctx, x, y, s, k):
    if k <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -142, -182, 300, 380, 24); ctx.fill()
    setc(ctx, hexc('#8A3B2E')); rrect(ctx, -150, -190, 300, 380, 24); ctx.fill()
    setc(ctx, hexc('#F1E6CF')); rrect(ctx, -120, -160, 240, 320, 14); ctx.fill()
    flake(ctx, 0, -10, 0.45, 0.0, hexc('#5FA8D3'), glow=False)
    # gift ribbon
    setc(ctx, YELLOW); ctx.rectangle(-150, 120, 300, 26); ctx.fill(); ctx.rectangle(-13, -190, 26, 380); ctx.fill()
    for sd in (-1, 1):
        ctx.save(); ctx.translate(0, -190); ctx.scale(sd, 1)
        ctx.move_to(0, 0); ctx.curve_to(40, -80, 110, -40, 0, 0); ctx.fill(); ctx.restore()
    ctx.restore()

def bridge(ctx, y):
    setc(ctx, hexc('#4A4258')); ctx.rectangle(-200, y - 40, 1500, 60); ctx.fill()
    for x in (-100, 300, 700, 1100):
        setc(ctx, hexc('#3A3348')); ctx.rectangle(x - 40, y + 20, 80, 600); ctx.fill()
    setc(ctx, hexc('#1C2440'))
    for x in (100, 500, 900):
        ctx.new_path(); ctx.arc(x, y + 260, 160, math.pi, 2*math.pi); ctx.line_to(x + 160, y + 700); ctx.line_to(x - 160, y + 700); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A3B66')); ctx.rectangle(-200, y + 420, 1500, 400); ctx.fill()   # river
    for x in range(-150, 1300, 60):
        setc(ctx, hexc('#5A4E6A')); ctx.rectangle(x, y - 110, 18, 74); ctx.fill()
    setc(ctx, hexc('#5A4E6A')); ctx.rectangle(-200, y - 120, 1500, 18); ctx.fill()
    setc(ctx, hexc('#EDEAF5')); ctx.rectangle(-200, y - 46, 1500, 12); ctx.fill()  # snow on deck

def town(ctx, y):
    rnd = random.Random(4); x = -150
    while x < 1250:
        w = rnd.uniform(120, 190); h = rnd.uniform(200, 380)
        setc(ctx, hexc('#262040')); ctx.rectangle(x, y - h, w, h); ctx.fill()
        ctx.move_to(x - 10, y - h); ctx.line_to(x + w/2, y - h - 90); ctx.line_to(x + w + 10, y - h); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F4BE3C', 0.8))
        for wy in range(int(y - h + 40), int(y - 40), 70):
            if rnd.random() < 0.6: rrect(ctx, x + w/2 - 14, wy, 28, 36, 6); ctx.fill()
        x += w + 20
    # spire
    setc(ctx, hexc('#262040')); ctx.rectangle(820, y - 560, 80, 560); ctx.fill()
    ctx.move_to(800, y - 560); ctx.line_to(860, y - 760); ctx.line_to(920, y - 560); ctx.close_path(); ctx.fill()

def kepler_hat(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    setc(ctx, hexc('#1E1B1A'))
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    rrect(ctx, -170, -110, 340, 34, 16); ctx.fill(); rrect(ctx, -105, -200, 210, 110, 30); ctx.fill()
    # beard
    setc(ctx, hexc('#4A3226')); ctx.move_to(-70, 70); ctx.curve_to(-60, 170, 60, 170, 70, 70); ctx.curve_to(30, 100, -30, 100, -70, 70); ctx.fill()
    # white ruff collar
    setc(ctx, WHITE)
    for i in range(-3, 4): circle(ctx, i*34, 150, 30); ctx.fill()
    ctx.restore()

def scarf(ctx, x, y, s, col=YELLOW):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); rrect(ctx, -110, 120, 220, 50, 22); ctx.fill(); rrect(ctx, 40, 140, 46, 150, 18); ctx.fill()
    ctx.restore()


# ---------- scenes ----------
def s1(ctx, t):  # hook: big snowflake, count its arms; not 5, not 8
    cam(ctx, 1.0 + 0.015*t, 540, 900, t)
    night(ctx, t); snowfall(ctx, t)
    setc(ctx, hexc('#EDEAF5')); ctx.rectangle(-900, GROUND, 2900, 900); ctx.fill()
    k = popin(t, 0.35)
    flake(ctx, 540, 560, 1.25*k, 0.15*t)
    # count the arms 1..6
    t6 = T('шесть')
    for i in range(6):
        ti = t6 - 0.3 + i*0.09
        if t >= ti:
            ang = 0.15*t + i*math.pi/3 - math.pi/2
            bx, by = 540 + math.cos(ang)*330, 560 + math.sin(ang)*330
            kk = popin(t, ti)
            setc(ctx, YELLOW); circle(ctx, bx, by, 44*kk); ctx.fill()
            if kk > 0.5: mtext(ctx, str(i + 1), bx, by + 20, 56, hexc('#222222'))
    # 5 and 8 crossed out
    for w, n, x in (('пять', 5, 200), ('восемь', 8, 880)):
        if t >= T(w) - 0.1:
            kk = max(0.001, popin(t, T(w) - 0.1))
            ctx.save(); ctx.translate(x, 1000); ctx.scale(kk, kk)
            star_shape(ctx, 0, 0, 120, n, hexc('#9FB0D0'))
            xmark(ctx, 0, 0, 1.3, smooth((t - T(w) - 0.2)/0.25))
            ctx.restore()
    person(ctx, 540, 1440, 0.45, HERO, dict(look=(0, -1), smile=0.6 if t > T('ровно') else 0, mouth=0.4 if t <= T('ровно') else 0))
    scarf(ctx, 540, 1440, 0.45)

def s2(ctx, t):  # Prague 1611: Kepler on the bridge, a snowflake lands on his coat
    u = t - SC[1]
    cam(ctx, 1.0 + 0.01*u, 540, 900, t)
    night(ctx, t, '#151A3A', '#3A3060', seed=5); town(ctx, 900); snowfall(ctx, t, 40, 21, 0.6)
    bridge(ctx, 1150)
    kx = lerp(180, 560, smooth(u/3.5))
    walk = u < 3.5
    ph = math.sin(u*7) if walk else 0
    person(ctx, kx, 1110, 0.62, KEPLER, dict(look=(0.3, 0.6) if t > T('упала') else (1, 0), la=(15 + 20*ph, 10), ra=(15 - 20*ph, -10),
                                             mouth=0.4 if t > T('упала') else 0))
    kepler_hat(ctx, kx, 1110, 0.62)
    # falling flake lands on the coat (chest)
    tl = T('упала')
    cx, cy = kx + 30, 1110 - 0.62*420
    if t < tl + 0.6:
        kk = smooth((t - (tl - 1.6))/2.2)
        fx, fy = lerp(kx + 260, cx, kk), lerp(80, cy, kk)
        flake(ctx, fx, fy, 0.22, t*1.5, glow=True)
    else:
        flake(ctx, cx, cy, 0.22, 0.3, glow=True)
        flake(ctx, 820, 520, 0.9*popin(t, tl + 0.5), 0.2*t)
    pop_card(ctx, 540, 190, 600, 140, SC[1] + 0.1, t, 'ПРАГА, 1611', hexc('#222222'), size1=70)

def s3(ctx, t):  # he writes a book as a New Year gift
    cam(ctx, 1.0, 540, 900, t)
    room(ctx, '#3B3350', '#2A2438')
    snowfall(ctx, t, 18, 3, 0.25)
    person(ctx, 300, 1450, 0.8, KEPLER, dict(look=(1, -0.2), smile=0.7, la=(20, 10), ra=(80, 50)))
    kepler_hat(ctx, 300, 1450, 0.8)
    book(ctx, 760, 820, 1.25, popin(t, T('книжку') - 0.1))
    label(ctx, 700, 1140, 'ПОДАРОК НА НОВЫЙ ГОД', RED, T('новогодний'), t, size=46)

def s4(ctx, t):  # ...but couldn't explain why six
    cam(ctx, 1.0, 540, 900, t)
    room(ctx, '#3B3350', '#2A2438')
    flake(ctx, 540, 520, 1.0, 0.2*t)
    sad = t > T('смог') - 0.1
    person(ctx, 540, 1550, 0.8, KEPLER, dict(look=(0, -1), brow=0.8, mouth=0.3 if not sad else 0, flat=sad, la=(160, 40), ra=(20, -10)))
    kepler_hat(ctx, 540, 1550, 0.8)
    qmark(ctx, 880, 860, 0.7, popin(t, T('почему', 1)))
    qmark(ctx, 200, 900, 0.5, popin(t, T('шесть', 2)))

def s5(ctx, t):  # 300 years later — the water molecule
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2B2445', '#1E1A33')
    pop_card(ctx, 540, 260, 560, 150, SC[4] + 0.1, t, '+300 ЛЕТ', hexc('#2F5FD0'), size1=84)
    tm = T('молекула')
    k = popin(t, SC[4] + 0.35)
    wob = 0.06*math.sin(t*3)
    molecule(ctx, 540, 900, 1.9*k, t, wob)
    label(ctx, 540, 1230, 'H₂O', hexc('#222222'), T('воды'), t, size=64)
    if t >= T('ушками'):
        kk = smooth((t - T('ушками'))/0.3)
        for sd in (-1, 1):
            ang = math.radians(-90 + sd*52); hx, hy = 540 + math.cos(ang)*228, 900 + math.sin(ang)*228
            arrow(ctx, hx + sd*230, hy - 140, hx + sd*90, hy - 40, YELLOW, a=kk)

LAT = []
for _r in range(-3, 4):
    for _c in range(-3, 4):
        _x = 540 + _c*190 + (_r % 2)*95; _y = 820 + _r*165
        LAT.append((_x, _y))

def s6(ctx, t):  # molecules lock into hexagonal honeycomb → six arms
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#1F2A4A', '#141B33')
    t0 = T('морозе'); tl = T('сцепляются'); th = T('шестиугольные'); tg = T('снежинка', 1); t6 = T('отсюда')
    # honeycomb lines
    if t >= th:
        a = smooth((t - th)/0.4)*(1 - smooth((t - t6)/0.6))
        ctx.set_line_width(10); setc(ctx, ICE2[:3] + (a,))
        for r in range(-2, 3):
            for c in range(-2, 3):
                x = 540 + c*230 + (r % 2)*115; y = 820 + r*200
                hex_path(ctx, x, y, 128, math.pi/6); ctx.stroke()
        setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_width(16); hex_path(ctx, 540, 820, 128, math.pi/6); ctx.stroke()
    # molecules drifting then snapping to lattice
    rnd = random.Random(9)
    sn = smooth((t - tl)/0.9)
    fade = 1 - smooth((t - t6)/0.6)
    for i in range(6):
        ang = i*math.pi/3 + math.pi/6
        lx, ly = 540 + math.cos(ang)*128, 820 + math.sin(ang)*128
        fx, fy = 540 + rnd.uniform(-420, 420), 820 + rnd.uniform(-560, 560)
        fx += 40*math.sin(t*2 + i); fy += 40*math.cos(t*1.7 + i)
        x, y = lerp(fx, lx, sn), lerp(fy, ly, sn)
        molecule(ctx, x, y, 0.42*popin(t, t0 - 0.1 + i*0.05), t, rot=lerp(rnd.uniform(-1, 1), ang + math.pi/2, sn), face=False, a=fade)
    # grows into a six-armed snowflake
    if t >= tg:
        g = smooth((t - tg)/1.4)
        flake(ctx, 540, 820, 1.6, 0.0 + 0.1*(t - tg), grow=max(0.15, g))
    if t >= t6:
        label(ctx, 540, 1300, '6 ЛУЧЕЙ', hexc('#B8860B'), t6 + 0.1, t, size=72)
    label(ctx, 540, 200, 'МОРОЗ', hexc('#2F5FD0'), t0, t, size=60)

def thermo(ctx, x, y, s, level):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -38, -470, 90, 520, 45); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -45, -480, 90, 500, 45); ctx.fill(); circle(ctx, 0, 30, 80); ctx.fill()
    setc(ctx, hexc('#5FA8D3')); rrect(ctx, -20, -440 + 400*(1 - level), 40, 400*level + 60, 20); ctx.fill(); circle(ctx, 0, 30, 58); ctx.fill()
    ctx.restore()

def s7(ctx, t):  # all arms grow together in one cloud, same cold
    cam(ctx, 1.0, 540, 900, t)
    night(ctx, t, '#1A2550', '#3A4A80', seed=8)
    for x, y, s in ((60, 260, 2.2), (420, 200, 2.6), (760, 260, 2.2)):
        cloud(ctx, x, y, s, (0.85, 0.88, 0.95, 0.95))
    u = t - SC[6]
    fy = 720 + u*25
    g = 0.2 + 0.8*smooth((t - T('вместе'))/2.2)
    flake(ctx, 540, fy, 1.2, 0.05*u, grow=g)
    if T('вместе') <= t < T('облаке') + 1.0:
        for i in range(6):
            ang = i*math.pi/3 - math.pi/2 + 0.05*u
            r = 1.2*200*g + 60
            arrow(ctx, 540 + math.cos(ang)*(r - 60), fy + math.sin(ang)*(r - 60), 540 + math.cos(ang)*r, fy + math.sin(ang)*r, YELLOW, w=16)
    label(ctx, 540, 400, 'ОДНО ОБЛАКО', hexc('#2F5FD0'), T('облаке'), t, size=48)
    thermo(ctx, 950, 1250, 0.6, 0.25*popin(t, T('холоде') - 0.2))
    label(ctx, 860, 1380, 'ОДИН ХОЛОД', hexc('#2F5FD0'), T('холоде'), t, size=44)

def envelope(ctx, x, y, s, open_k, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -232, -142, 480, 300, 20); ctx.fill()
    if open_k > 0:   # letter sliding out
        ly = -40 - 220*open_k
        setc(ctx, WHITE); rrect(ctx, -200, ly - 120, 400, 300, 14); ctx.fill()
        flake(ctx, -70, ly + 10, 0.34, 0.0, hexc('#5FA8D3'), glow=False)
        # weather pictogram: cloud + thermometer
        cloud(ctx, 40, ly - 10, 0.55, hexc('#8FA3C4'));
        setc(ctx, hexc('#5FA8D3')); rrect(ctx, 150, ly - 50, 22, 100, 11); ctx.fill(); circle(ctx, 161, ly + 58, 20); ctx.fill()
    setc(ctx, hexc('#E9DCC0')); rrect(ctx, -240, -150, 480, 300, 20); ctx.fill()
    setc(ctx, hexc('#D6C6A4')); ctx.move_to(-240, -150); ctx.line_to(0, 30); ctx.line_to(240, -150); ctx.close_path(); ctx.fill()
    setc(ctx, RED); rrect(ctx, 130, -120, 80, 90, 8); ctx.fill()
    flake(ctx, 170, -75, 0.14, 0, WHITE, glow=False)
    ctx.restore()

def s8(ctx, t):  # Nakaya: snowflakes are letters from the sky
    cam(ctx, 1.0, 540, 900, t)
    night(ctx, t, '#1A2245', '#2E3A66', seed=6); snowfall(ctx, t, 30, 31, 0.5)
    setc(ctx, hexc('#EDEAF5')); ctx.rectangle(-900, 1400, 2900, 900); ctx.fill()
    person(ctx, 250, 1440, 0.7, NAKAYA, dict(look=(1, -0.6), smile=0.7, la=(20, 10), ra=(120, 30)))
    tp = T('письмами')
    ey = lerp(-300, 760, smooth((t - (tp - 0.6))/1.0)) if t < tp + 0.4 else 760 + 12*math.sin(t*2)
    envelope(ctx, 700, ey, 0.95, smooth((t - T('узору'))/0.6), t)
    label(ctx, 700, 260, 'ПИСЬМО С НЕБА', hexc('#2F5FD0'), tp, t, size=52)
    label(ctx, 700, 1150, 'УЗОР = ПОГОДА', RED, T('погоду') - 0.1, t, size=48)

def paper_flake(ctx, x, y, s, rot):
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, 10, 12, 200); ctx.fill()
    setc(ctx, WHITE); circle(ctx, 0, 0, 200); ctx.fill()
    setc(ctx, hexc('#2A3B66'))
    for i in range(8):   # 8 folds → 8 cut-outs
        ctx.save(); ctx.rotate(i*math.pi/4)
        ctx.move_to(0, -200); ctx.line_to(-40, -110); ctx.line_to(40, -110); ctx.close_path(); ctx.fill()
        circle(ctx, 0, -70, 22); ctx.fill()
        ctx.restore()
    circle(ctx, 0, 0, 26); ctx.fill()
    ctx.restore()

def s9(ctx, t):  # outro: paper snowflake — how many arms?
    cam(ctx, 1.0 - 0.01*(t - SC[8]), 540, 900, t)
    night(ctx, t, '#2A2450', '#3B3350', seed=2); snowfall(ctx, t, 30, 41, 0.5)
    setc(ctx, hexc('#EDEAF5')); ctx.rectangle(-900, GROUND + 100, 2900, 900); ctx.fill()
    PS = 0.62
    person(ctx, 300, 1440, PS, HERO, dict(look=(1, -0.4), smile=0.8, la=(20, 10), ra=(100, 40)))
    scarf(ctx, 300, 1440, PS)
    # scissors in hand
    hx, hy = 300 + PS*330, 1440 - PS*644
    setc(ctx, hexc('#9AA6B8')); ctx.set_line_width(12)
    ctx.move_to(hx - 10, hy); ctx.line_to(hx + 90, hy - 60); ctx.stroke(); ctx.move_to(hx - 10, hy - 20); ctx.line_to(hx + 90, hy + 30); ctx.stroke()
    setc(ctx, RED); circle(ctx, hx - 20, hy - 22, 18); ctx.fill(); circle(ctx, hx - 20, hy + 18, 18); ctx.fill()
    paper_flake(ctx, 760, 680, 1.15*popin(t, T('бумаги') - 0.3), 0.1*math.sin(t))
    qmark(ctx, 180, 760, 0.5, popin(t, T('сколько')))
    pop_card(ctx, 540, 250, 720, 140, T('лучей', 3) - 0.1, t, 'СКОЛЬКО ЛУЧЕЙ?', RED, size1=64)


SC = [0.0] + [w - 0.07 for w in (T('в'), T('он'), T('а'), T('ответ'), T('на', 1), T('а', 1), T('японский'), T('а', 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
