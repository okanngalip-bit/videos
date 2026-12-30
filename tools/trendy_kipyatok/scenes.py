# ================= «Почему кипяток на морозе превращается в снег» — scenes =================
KEYS = {'КИПЯТКА', 'МОРОЗЕ', 'ОБЛАКО', 'СНЕГА.', 'МИНУС', 'ТРИДЦАТИ', 'ПАР.', 'МИЛЛИОНЫ', 'КРОШЕЧНЫХ', 'КАПЕЛЬ.',
        'МГНОВЕННО', 'ИСПАРЯЮТСЯ,', 'ЗАМЕРЗАЕТ', 'ПЫЛИНКАХ.', 'ЛЕДЯНЫЕ', 'КРИСТАЛЛЫ,', 'СНЕЖИНКЕ.', 'ОБЛАКО!', 'ПОВОРОТ:',
        'ХОЛОДНАЯ', 'МЕДЛЕННО', 'ШЛЁПНЕТСЯ', 'КАПЛЯМИ.', 'СНЕГ', 'КИПЯТКА!', 'ПОВТОРЯЙ:', 'ПЯТИДЕСЯТИ', 'ОБОЖЖЁННЫХ.',
        'ВЕТЕР', 'ОБРАТНО.', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'),
            gloves=hexc('#F4BE3C'))
HOT = hexc('#E8833A'); MUGC = hexc('#D9483B'); COLDW = hexc('#5FA8D3'); STEAM = (1, 1, 1)
GROUND = 1500
HX, HY, HS = 300, 1490, 0.78  # hero placement in the street scenes

def hand_world(x, y, s, ang, side=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = side*108 + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s, y + (hy - 260)*s

def mug(ctx, x, y, s, col=MUGC, tilt=0.0, liquid=HOT, fill=0.8, steam_t=None):
    """mug centred at (x,y); tilt in radians (positive = pour to the right)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, col); ctx.set_line_width(18); ctx.new_path(); ctx.arc(-70, 0, 34, math.pi*0.5, math.pi*1.5); ctx.stroke()
    rrect(ctx, -60, -70, 120, 140, 20); ctx.fill()
    if fill > 0: setc(ctx, liquid); rrect(ctx, -48, -62, 96, 22, 10); ctx.fill()
    setc(ctx, (1, 1, 1, 0.25)); rrect(ctx, -44, -40, 16, 90, 8); ctx.fill()
    ctx.restore()
    if steam_t is not None:
        for i in range(3):
            ph = (steam_t*0.8 + i/3) % 1
            setc(ctx, STEAM + (0.7*(1 - ph),)); circle(ctx, x + (i - 1)*28*s + 14*math.sin(steam_t*3 + i)*s, y - (90 + ph*160)*s, (16 + 20*ph)*s); ctx.fill()

def glass(ctx, x, y, s, tilt=0.0, fill=0.75):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, (0.85, 0.93, 1.0, 0.55)); ctx.move_to(-62, -80); ctx.line_to(62, -80); ctx.line_to(50, 80); ctx.line_to(-50, 80); ctx.close_path(); ctx.fill()
    if fill > 0:
        setc(ctx, COLDW); ctx.move_to(-58, 80 - 160*fill + 0); ctx.line_to(58, 80 - 160*fill); ctx.line_to(50, 80); ctx.line_to(-50, 80); ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); rrect(ctx, -44, -66, 12, 120, 6); ctx.fill()
    ctx.restore()

def snow_cloud(ctx, cx, cy, k, t, seed=3, r=260):
    """billowing white cloud of fresh snow; k grows 0..1"""
    if k <= 0: return
    rnd = random.Random(seed)
    for i in range(26):
        a = rnd.uniform(0, 2*math.pi); d = rnd.uniform(0, 1)**0.6*r*k
        rr = rnd.uniform(50, 110)*(0.4 + 0.6*k)
        x = cx + d*math.cos(a)*1.25 + 10*math.sin(t*1.3 + i); y = cy + d*math.sin(a)*0.7 - 20*k*math.sin(t + i)
        setc(ctx, (0.93, 0.97, 1.0, 0.55 + 0.35*k)); circle(ctx, x, y, rr); ctx.fill()
    for i in range(18):
        a = rnd.uniform(0, 2*math.pi); d = rnd.uniform(0.2, 1.15)*r*k
        x = cx + d*math.cos(a)*1.3; y = cy + d*math.sin(a)*0.8 + ((t*60 + i*40) % 160)*k
        snowflake(ctx, x, y, rnd.uniform(14, 26), ICE, t*0.8 + i, 0.95*k)

def throw_arc(ctx, x0, y0, t, t0, dur=0.7, dx=520, up=380, n=26, col=HOT, spread=1.0, fall=False):
    """droplets flying from (x0,y0) along a parabola, breaking into tiny drops"""
    if t < t0: return
    u = clamp((t - t0)/dur)
    rnd = random.Random(7)
    for i in range(n):
        f = i/(n - 1); p = min(u, f*u + 0.0)
        p = u*(0.35 + 0.65*f)
        jx = rnd.uniform(-1, 1)*60*spread*p; jy = rnd.uniform(-1, 1)*50*spread*p
        x = x0 + dx*p + jx; y = y0 - up*4*p*(1 - p) + jy
        if fall: y = y0 - up*4*p*(1 - p)*0.6 + 600*max(0, p - 0.5)**2*4 + jy*0.3
        r = lerp(22, 7, p*spread) if spread > 0.5 else 18
        setc(ctx, col); circle(ctx, x, y, r); ctx.fill()

def dust(ctx, x, y, r=7):
    setc(ctx, hexc('#7A6A5A')); circle(ctx, x, y, r); ctx.fill()

def warn_sign(ctx, x, y, s, k):
    if k <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.25)); ctx.move_to(10, -150); ctx.line_to(175, 140); ctx.line_to(-155, 140); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.move_to(0, -160); ctx.line_to(165, 125); ctx.line_to(-165, 125); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, -16, -80, 32, 130, 14); ctx.fill(); circle(ctx, 0, 90, 19); ctx.fill()
    ctx.restore()

def wind_lines(ctx, t, a=1.0, y0=600, n=6, dirx=-1):
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ph = (t*1.4 + i/n) % 1
        x = 1250 - ph*1500 if dirx < 0 else -170 + ph*1500; y = y0 + i*110
        setc(ctx, (1, 1, 1, a*0.8*math.sin(math.pi*ph)))
        ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + 120, y - 30, x + 220, y + 30, x + 320, y); ctx.stroke()

def frost_street(ctx, t):
    street(ctx, t, GROUND)

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: mug of boiling water thrown -> snow cloud
    tth = T('превращается') - 0.6; tc = T('облако') - 0.15
    cam(ctx, 1.05 - 0.01*t, 540, 980, t)
    frost_street(ctx, t)
    thr = t > tth
    ra = (130, -10) if thr else (40, 70)
    person(ctx, HX, HY, HS, HERO, dict(la=(15, 10), ra=ra, hat='ushanka', look=(0.8, -0.4) if thr else (0.6, 0.2),
                                        mouth=0.6 if t > tc else 0.0, brow=0.5 if t > tc else 0.0))
    hx, hy = hand_world(HX, HY, HS, ra)
    mug(ctx, hx + 10, hy - 20, 0.6, tilt=1.4 if thr else 0.0, fill=0 if thr else 0.8, steam_t=None if thr else t)
    throw_arc(ctx, hx + 40, hy - 40, t, tth, 0.6, dx=420, up=300)
    k = smooth((t - (tth + 0.35))/0.9)
    snow_cloud(ctx, hx + 380, hy - 230, k, t)
    label(ctx, 230, 250, '−35°', BLUE, 0.3, t, 80)
    if t > tc: burst(ctx, 740, 560, 0.6, tc, t, 'СНЕГ!', YELLOW, 1.0, 100)
    if t > T('как') - 0.1: label(ctx, 540, 400, 'КАК ТАК?', RED, T('как') - 0.1, t, 70)

def s2(ctx, t):  # below -30 the air holds almost no vapour
    t0 = SC[1]; tp = T('держит') - 0.1
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#5B4E7A')); snowfall(ctx, t, 24, 0.5, 5)
    kt = popin(t, t0 + 0.05)
    if kt > 0.01: thermo(ctx, 250, 880, 1.25*kt, 0.12, BLUE)
    if t > t0 + 0.3: label(ctx, 250, 1180, '−30°', BLUE, t0 + 0.3, t, 80)
    # the air as a tiny "cup" for vapour that is already full
    k = popin(t, T('воздух') - 0.1)
    if k > 0.01:
        ctx.save(); ctx.translate(730, 860); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -150 + 10, -60 + 12, 300, 230, 40); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -150, -60, 300, 230, 40); ctx.fill()
        setc(ctx, hexc('#B9DCEB')); rrect(ctx, -130, 40, 260, 110, 26); ctx.fill()
        ctx.restore()
        mtext(ctx, 'ВОЗДУХ', 730, 760, 60, NAVY)
        for i in range(5):
            ph = (t*0.7 + i/5) % 1
            setc(ctx, (1, 1, 1, 0.85*(1 - ph))); circle(ctx, 640 + i*45, 860 - ph*220, 20 + ph*16); ctx.fill()
    if t > tp: label(ctx, 540, 330, 'ПАРУ ТУТ ТЕСНО', RED, tp, t, 66)

def s3(ctx, t):  # boiling water bursts into millions of tiny drops
    t0 = SC[2]; tm = T('миллионы') - 0.1
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t)
    flat_bg(ctx, hexc('#2B2E55'), hexc('#4A3F70'))
    mug(ctx, 210, 900, 1.1, tilt=1.2, fill=0)
    rnd = random.Random(11)
    u = smooth((t - t0)/1.4)
    for i in range(90):
        f = rnd.uniform(0, 1); ang = rnd.uniform(-0.6, 0.5)
        d = (150 + f*700)*u
        x = 300 + d*math.cos(ang); y = 860 + d*math.sin(ang) - 160*math.sin(math.pi*min(1, d/900))
        r = lerp(26, 5, min(1, d/700))
        setc(ctx, HOT if r > 12 else hexc('#F4A060')); circle(ctx, x, y, r); ctx.fill()
    label(ctx, 540, 330, 'КИПЯТОК В ПОЛЁТЕ', NAVY, t0 + 0.1, t, 62)
    if t > tm: label(ctx, 540, 1250, 'МИЛЛИОНЫ КАПЕЛЬ', RED, tm, t, 66)

def s4(ctx, t):  # hot droplets evaporate, vapour freezes on dust specks
    t0 = SC[3]; tz = T('замерзает') - 0.1
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t)
    flat_bg(ctx, hexc('#24345E'), hexc('#3E3A6A'))
    for i, (x, y) in enumerate(((270, 980), (540, 1060), (810, 960))):
        shrink = smooth((t - t0 - 0.2 - i*0.15)/1.6)
        r = lerp(90, 18, shrink)
        setc(ctx, HOT); circle(ctx, x, y, r); ctx.fill(); setc(ctx, (1, 1, 1, 0.4)); circle(ctx, x - r*0.35, y - r*0.35, r*0.25); ctx.fill()
        for j in range(4):
            ph = (t*1.1 + j/4 + i*0.3) % 1
            setc(ctx, (1, 1, 1, 0.8*(1 - ph))); circle(ctx, x + 30*math.sin(j*2 + t*2), y - r - 20 - ph*230, 14 + ph*22); ctx.fill()
        # dust speck above, freezing into a flake
        dx, dy = x + (60 if i % 2 else -60), y - 420
        kf = smooth((t - tz - i*0.12)/0.6)
        dust(ctx, dx, dy, 8)
        if kf > 0: snowflake(ctx, dx, dy, 22 + 48*kf, ICE, 0.3*t, kf)
    label(ctx, 540, 300, 'КАПЛИ ИСПАРЯЮТСЯ', NAVY, t0 + 0.1, t, 62)
    if t > tz: label(ctx, 540, 1260, 'ПАР ЗАМЕРЗАЕТ НА ПЫЛИНКАХ', RED, tz, t, 50)

def s5(ctx, t):  # ice crystals like a snowflake -> there's the cloud
    t0 = SC[4]; to = T('облако', 1) - 0.15
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 920, t)
    if t < to - 0.1:
        flat_bg(ctx, hexc('#24345E'), hexc('#3E3A6A'))
        k = popin(t, t0 + 0.05)
        snowflake(ctx, 540, 850, 300*k, ICE, 0.15*(t - t0), 1.0)
        for i in range(8):
            a = i*math.pi/4 + 0.3*t
            snowflake(ctx, 540 + 420*math.cos(a), 850 + 420*math.sin(a)*0.9, 40*k, ICE, t + i, 0.8)
        label(ctx, 540, 300, 'ЛЕДЯНЫЕ КРИСТАЛЛЫ', NAVY, t0 + 0.1, t, 60)
        if t > T('снежинке') - 0.1: label(ctx, 540, 1320, 'КАК В СНЕЖИНКЕ', RED, T('снежинке') - 0.1, t, 62)
    else:
        frost_street(ctx, t)
        snow_cloud(ctx, 700, 800, 1.0, t, seed=5, r=280)
        person(ctx, HX - 60, HY, HS, HERO, dict(la=(150, 20), ra=(150, -20), hat='ushanka', look=(0.6, -0.8), smile=0.8))
        burst(ctx, 700, 480, 0.75, to, t, 'ОБЛАКО!', YELLOW, 1.2, 100)

def s6(ctx, t):  # twist: cold water just falls as drops
    t0 = SC[5]; tth = T('холодная') - 0.1; tsl = T('шлёпнется') - 0.1
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 980, t)
    frost_street(ctx, t)
    thr = t > tsl - 0.5
    ra = (130, -10) if thr else (40, 70)
    person(ctx, HX, HY, HS, HERO, dict(la=(15, 10), ra=ra, hat='ushanka', look=(0.8, 0.5) if thr else (0.6, 0.2),
                                        brow=0.7 if t > tsl + 0.4 else 0.0, mouth=0.3 if t > tsl + 0.4 else 0.0))
    hx, hy = hand_world(HX, HY, HS, ra)
    glass(ctx, hx + 10, hy - 20, 0.6, tilt=1.4 if thr else 0.0, fill=0 if thr else 0.75)
    # drops arc and fall to the snow
    if thr:
        u = clamp((t - (tsl - 0.5))/0.8)
        rnd = random.Random(4)
        for i in range(9):
            f = u*(0.5 + 0.5*i/8)
            x = hx + 40 + 380*f + rnd.uniform(-30, 30); y = hy - 40 - 220*4*f*(1 - f) + max(0, f - 0.5)*900*f
            y = min(y, GROUND + 20)
            if y < GROUND + 19: droplet(ctx, x, y, 22, 1.0, COLDW)
            else: setc(ctx, COLDW[:3] + (0.8,)); ellipse(ctx, x, GROUND + 30, 46, 12); ctx.fill()
    if t > tsl + 0.3: burst(ctx, 760, 1260, 0.5, tsl + 0.3, t, 'ШЛЁП!', BLUE, 0.9, 90)
    burst(ctx, 540, 700, 1.4, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=0.8, size=90)
    if t > tth: label(ctx, 540, 300, 'ХОЛОДНАЯ ВОДА?', COLDW, tth, t, 66)
    if t > T('медленно') - 0.1: label(ctx, 540, 450, 'СНЕГА НЕ БУДЕТ', RED, T('медленно') - 0.1, t, 60)

def s7(ctx, t):  # comparison: hot -> snow ✓, cold -> drops ✗
    t0 = SC[6]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#5B4E7A')); snowfall(ctx, t, 20, 0.5, 8)
    setc(ctx, (1, 1, 1, 0.15)); ctx.rectangle(535, 500, 10, 850); ctx.fill()
    k1 = popin(t, t0 + 0.05); k2 = popin(t, t0 + 0.35)
    if k1 > 0.01:
        mug(ctx, 270, 1150, 1.0*k1, steam_t=t)
        mtext(ctx, '100°', 270, 1300, 60, HOT)
        snow_cloud(ctx, 270, 760, smooth((t - t0 - 0.3)/0.8), t, seed=9, r=150)
        check(ctx, 270, 560, 1.2, smooth((t - T('кипятка', 1))/0.3))
    if k2 > 0.01:
        glass(ctx, 810, 1150, 1.0*k2)
        mtext(ctx, '+10°', 810, 1300, 60, COLDW)
        for i in range(3):
            ph = ((t - t0)*0.9 + i/3) % 1
            droplet(ctx, 760 + i*50, 820 + ph*200, 20, 1 - ph, COLDW)
        xcross(ctx, 810, 560, 1.2, smooth((t - T('кипятка', 1))/0.3))
    label(ctx, 540, 300, 'СНЕГ — ТОЛЬКО ИЗ КИПЯТКА', RED, t0 + 0.1, t, 52)

def s8(ctx, t):  # warning: burns
    t0 = SC[7]; tn = T('пятидесяти') - 0.1
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t)
    flat_bg(ctx, hexc('#5A2A3A'), hexc('#3A1E2C'))
    warn_sign(ctx, 540, 800, 1.6, popin(t, t0 + 0.05))
    label(ctx, 540, 300, 'НЕ ПОВТОРЯЙ!', RED, t0 + 0.1, t, 84)
    if t > tn:
        n = int(lerp(0, 50, smooth((t - tn)/0.7)))
        pop_card(ctx, 540, 1250, 640, 200, tn, t, f'{n}+', RED, 'ОБОЖЖЁННЫХ', NAVY, size1=90, size2=58)

def s9(ctx, t):  # wind throws boiling water back
    t0 = SC[8]; tb = T('обратно') - 0.1
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 980, t, shake=5 if t > tb else 0)
    frost_street(ctx, t)
    wind_lines(ctx, t, 1.0, 520, 6, -1)
    hit = t > tb
    person(ctx, 380, HY, HS, HERO, dict(la=(150, 30) if hit else (15, 10), ra=(150, -30) if hit else (130, -10), hat='ushanka',
                                         look=(0.8, -0.3), mouth=0.9 if hit else 0.2, brow=0.8 if hit else 0.3, sweat=hit, bow=-0.12 if hit else 0.0))
    # spray blowing back toward the hero
    u = clamp((t - t0)/1.4)
    rnd = random.Random(2)
    for i in range(30):
        f = (u + i/30) % 1
        x = lerp(1000, 520, f) + rnd.uniform(-40, 40); y = 820 + rnd.uniform(-160, 160) + 40*math.sin(t*4 + i)
        setc(ctx, HOT[:3] + (0.9*(1 - f*0.4),)); circle(ctx, x, y, rnd.uniform(8, 16)); ctx.fill()
    label(ctx, 540, 300, 'ВЕТЕР!', NAVY, t0 + 0.1, t, 84)
    if hit: burst(ctx, 760, 520, 0.6, tb, t, 'ГОРЯЧО!', RED, 1.0, 90)

def s10(ctx, t):  # outro
    t0 = SC[9]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 980, t)
    frost_street(ctx, t)
    snow_cloud(ctx, 700, 820, 0.9, t, seed=12, r=240)
    person(ctx, HX - 20, HY, HS, HERO, dict(la=(25, 15), ra=(150, -30), hat='ushanka', look=(0.4, -0.6), smile=0.7))
    label(ctx, 540, 280, 'А ТЫ ЗНАЛ?', RED, t0 + 0.05, t, 80)
    if t > T('пиши') - 0.1: label(ctx, 540, 430, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 54)

SC = [0.0] + [w - 0.07 for w in (T('ниже'), T('кипяток'), T('горячие'), T('получаются'), PREV('теперь'), T('снег'),
                                  T('только'), T('ветер'), PREV('ты'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
