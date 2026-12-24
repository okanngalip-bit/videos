# ================= «Почему зимой бьёт током» — scenes =================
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

KEYS = {'ТОКОМ', 'РУЧКИ?', 'КОВРУ,', 'ЗАРЯД.', 'ВЛАЖНЫЙ', 'УНОСИТ,', 'ЗИМОЙ', 'СУШИТ', 'ЩЁЛК!', 'ИСКРОЙ.', 'СТРАННОЕ:',
        'ТЫСЯЧИ', 'ВОЛЬТ,', 'ДВАДЦАТИ', 'ТЫСЯЧ.', 'РОЗЕТКЕ', 'ДВЕСТИ', 'ДВАДЦАТЬ,', 'МИЛЛИОННОЙ', 'КАПЛЯ.', 'ДВУХ', 'ТЫСЯЧ',
        'ВОЛЬТ', 'ЧУВСТВУЕМ.', 'ХИТРОСТЬ:', 'КЛЮЧОМ.', 'КЛЮЧ,', 'ПАЛЕЦ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B'); GREY = hexc('#B8B4AC')
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
DOOR = hexc('#8A5A3A'); DOOR2 = hexc('#6E4529'); METAL = hexc('#D8D4CC'); METAL2 = hexc('#A9A49A')
RUG = hexc('#B5463C'); RUG2 = hexc('#D9654F'); SPARK = hexc('#BFE8FF'); KEYC = hexc('#E8B23C')
PLUS = hexc('#F4BE3C'); WATER = hexc('#7FC4F0')

def flat_bg(ctx, top, bot):
    g = cairo.LinearGradient(0, -400, 0, 2400); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()

def home(ctx, wall='#3B3350', floor='#2A2438', window=True, snow_t=None):
    setc(ctx, hexc(wall)); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc(floor)); ctx.rectangle(-900, 1500, 2900, 1000); ctx.fill()
    setc(ctx, (0, 0, 0, 0.15)); ctx.rectangle(-900, 1490, 2900, 14); ctx.fill()
    if window:
        setc(ctx, hexc('#2A2540')); rrect(ctx, 60, 250, 320, 420, 30); ctx.fill()
        setc(ctx, hexc('#24345A')); rrect(ctx, 80, 270, 280, 380, 20); ctx.fill()
        setc(ctx, hexc('#2A2540')); ctx.rectangle(214, 270, 12, 380); ctx.fill()
        if snow_t is not None:
            ctx.save(); rrect(ctx, 80, 270, 280, 380, 20); ctx.clip()
            for i in range(22):
                x = 80 + (i*67) % 280 + 10*math.sin(snow_t*1.3 + i)
                y = 270 + ((i*53 + snow_t*70) % 380)
                setc(ctx, (1, 1, 1, 0.85)); circle(ctx, x, y, 6 + (i % 3)*2); ctx.fill()
            ctx.restore()

def rug(ctx, x, y, w, h):
    setc(ctx, RUG); rrect(ctx, x - w/2, y - h/2, w, h, 30); ctx.fill()
    setc(ctx, RUG2); ctx.set_line_width(10); rrect(ctx, x - w/2 + 30, y - h/2 + 20, w - 60, h - 40, 20); ctx.stroke()
    setc(ctx, YELLOW)
    for i in range(7): circle(ctx, x - w/2 + 80 + i*(w - 160)/6, y, 10); ctx.fill()

def door(ctx, x, y, s=1.0, glow=0.0):
    """door with round knob; (x,y) = bottom centre. knob at (x+s*150, y-s*820)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2A2030')); rrect(ctx, -240, -1300, 480, 1310, 18); ctx.fill()
    setc(ctx, DOOR); rrect(ctx, -215, -1280, 430, 1280, 12); ctx.fill()
    setc(ctx, DOOR2)
    rrect(ctx, -170, -1220, 340, 440, 16); ctx.fill(); rrect(ctx, -170, -700, 340, 600, 16); ctx.fill()
    knob(ctx, 150, -820, 1.0, glow)
    ctx.restore()

def knob(ctx, x, y, s=1.0, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 160); g.add_color_stop_rgba(0, SPARK[0], SPARK[1], SPARK[2], 0.7*glow); g.add_color_stop_rgba(1, SPARK[0], SPARK[1], SPARK[2], 0)
        ctx.set_source(g); circle(ctx, 0, 0, 160); ctx.fill()
    setc(ctx, METAL2); circle(ctx, 0, 0, 58); ctx.fill()
    setc(ctx, METAL); circle(ctx, -4, -4, 46); ctx.fill()
    setc(ctx, (1, 1, 1, 0.7)); ellipse(ctx, -18, -20, 14, 9); ctx.fill()
    ctx.restore()

def spark(ctx, x0, y0, x1, y1, k, t, w=10):
    """jagged electric spark from (x0,y0) to (x1,y1), k = intensity 0..1"""
    if k <= 0: return
    rnd = random.Random(int(t*30))
    n = 7; pts = []
    for i in range(n + 1):
        u = i/n; px = lerp(x0, x1, u); py = lerp(y0, y1, u)
        if 0 < i < n:
            nx, ny = -(y1 - y0), (x1 - x0); L = max(1, math.hypot(nx, ny))
            o = rnd.uniform(-1, 1)*0.18*math.hypot(x1 - x0, y1 - y0)
            px += nx/L*o; py += ny/L*o
        pts.append((px, py))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, col in ((w*4, SPARK[:3] + (0.35*k,)), (w*1.8, SPARK[:3] + (0.9*k,)), (w*0.7, (1, 1, 1, k))):
        setc(ctx, col); ctx.set_line_width(lw)
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()
    g = cairo.RadialGradient(x1, y1, 0, x1, y1, 140); g.add_color_stop_rgba(0, 1, 1, 1, 0.8*k); g.add_color_stop_rgba(1, SPARK[0], SPARK[1], SPARK[2], 0)
    ctx.set_source(g); circle(ctx, x1, y1, 140); ctx.fill()

def charge(ctx, x, y, r, a=1.0, sign='+', col=PLUS):
    if a <= 0 or r <= 0: return
    setc(ctx, col[:3] + (a,)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#2A2236')[:3] + (a,)); ctx.set_line_width(r*0.28); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - r*0.5, y); ctx.line_to(x + r*0.5, y); ctx.stroke()
    if sign == '+': ctx.move_to(x, y - r*0.5); ctx.line_to(x, y + r*0.5); ctx.stroke()

def body_charges(ctx, x, y, s, t, k, n=14):
    """charges sprinkled over a person() with feet at (x,y)"""
    rnd = random.Random(5)
    for i in range(n):
        if k*n <= i: break
        px = x + rnd.uniform(-150, 150)*s; py = y - rnd.uniform(70, 470)*s
        wob = 6*math.sin(t*5 + i)
        a = clamp(k*n - i)
        charge(ctx, px + wob, py, 26*s*1.3, a)

def zap_hair(ctx, x, y, s, k):
    """hair standing on end above head"""
    if k <= 0: return
    hx, hy = head_c(x, y, s)
    setc(ctx, HERO['hair']); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(26*s)
    for i in range(9):
        a = -math.pi/2 + (i - 4)*0.28
        r0 = 110*s; r1 = (110 + 90*k)*s
        ctx.move_to(hx + math.cos(a)*r0, hy - 20*s + math.sin(a)*r0); ctx.line_to(hx + math.cos(a)*r1, hy - 20*s + math.sin(a)*r1); ctx.stroke()

def droplet(ctx, x, y, r, a=1.0, col=WATER):
    if a <= 0 or r <= 0.5: return
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    ctx.move_to(x, y - r*1.6); ctx.curve_to(x + r*0.9, y - r*0.4, x + r, y + r*0.9, x, y + r); ctx.curve_to(x - r, y + r*0.9, x - r*0.9, y - r*0.4, x, y - r*1.6); ctx.fill()
    setc(ctx, (1, 1, 1, 0.6*a)); ellipse(ctx, x - r*0.35, y, r*0.18, r*0.3); ctx.fill()

def radiator(ctx, x, y, s, t, hot=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for i in range(7):
        setc(ctx, hexc('#E9E6DE') if i % 2 == 0 else hexc('#D6D2C8')); rrect(ctx, -210 + i*60, -300, 56, 300, 24); ctx.fill()
    setc(ctx, hexc('#B8B4AC')); ctx.rectangle(-220, -60, 440, 16); ctx.fill(); ctx.rectangle(-220, -270, 440, 16); ctx.fill()
    if hot > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
        for i in range(4):
            ph = (t*0.8 + i*0.25) % 1.0
            setc(ctx, ORANGE[:3] + (hot*(1 - ph)*0.9,))
            bx = -150 + i*100; by = -330 - ph*220
            ctx.move_to(bx, by)
            for j in range(1, 5): ctx.line_to(bx + 18*math.sin(j*1.6 + t*4), by - j*26)
            ctx.stroke()
    ctx.restore()

def hygrometer(ctx, x, y, r, val, col):
    """dial showing humidity percentage"""
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 10, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(r*0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, hexc('#E2DDD2')); ctx.new_path(); ctx.arc(x, y, r*0.72, math.pi*0.8, math.pi*2.2); ctx.stroke()
    setc(ctx, col); ctx.new_path(); ctx.arc(x, y, r*0.72, math.pi*0.8, math.pi*(0.8 + 1.4*val/100)); ctx.stroke()
    droplet(ctx, x, y - r*0.18, r*0.2, 1.0, col)
    mtext(ctx, f'{int(round(val))}%', x, y + r*0.55, r*0.42, hexc('#2A2236'))

def socket(ctx, x, y, s):
    if s <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -150 + 10, -150 + 14, 300, 300, 50); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -150, -150, 300, 300, 50); ctx.fill()
    setc(ctx, hexc('#DCD7CC')); circle(ctx, 0, 0, 110); ctx.fill()
    setc(ctx, hexc('#2A2236')); circle(ctx, -45, 0, 20); ctx.fill(); circle(ctx, 45, 0, 20); ctx.fill()
    ctx.restore()

def stopwatch(ctx, x, y, r, t, spin=0.0):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 12, r); ctx.fill()
    setc(ctx, hexc('#2A2236')); rrect(ctx, x - r*0.18, y - r*1.28, r*0.36, r*0.25, 10); ctx.fill()
    setc(ctx, RED); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r*0.84); ctx.fill()
    setc(ctx, hexc('#2A2236'))
    for i in range(12):
        a = i*math.pi/6; ctx.set_line_width(8)
        ctx.move_to(x + math.cos(a)*r*0.68, y + math.sin(a)*r*0.68); ctx.line_to(x + math.cos(a)*r*0.78, y + math.sin(a)*r*0.78); ctx.stroke()
    a = -math.pi/2 + spin
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.62, y + math.sin(a)*r*0.62); ctx.stroke()
    circle(ctx, x, y, 14); ctx.fill()

def key(ctx, x, y, s, ang=0.0):
    """key; tip at local (260, 0) * s"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, KEYC); circle(ctx, -60, 0, 70); ctx.fill()
    setc(ctx, hexc('#3B3350')); circle(ctx, -80, 0, 24); ctx.fill()
    setc(ctx, KEYC); rrect(ctx, -10, -18, 270, 36, 12); ctx.fill()
    ctx.rectangle(170, 10, 26, 40); ctx.fill(); ctx.rectangle(220, 10, 26, 30); ctx.fill()
    ctx.restore()

def hand(ctx, x, y, s, finger=True, sleeve=None):
    """hand reaching right; fingertip at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, sleeve or HERO['top']); rrect(ctx, -900, -80, 560, 160, 60); ctx.fill()
    setc(ctx, SKIN); rrect(ctx, -380, -85, 250, 170, 70); ctx.fill()
    if finger:
        rrect(ctx, -180, -60, 180, 50, 25); ctx.fill()
        setc(ctx, hexc('#D99A74')); rrect(ctx, -200, -5, 110, 44, 22); ctx.fill()
        rrect(ctx, -220, 35, 90, 40, 20); ctx.fill()
    else:
        for i, dy in enumerate((-55, -10, 35)):
            setc(ctx, SKIN if i == 0 else hexc('#D99A74')); rrect(ctx, -200, dy, 100, 42, 21); ctx.fill()
    ctx.restore()

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: zap at the door handle
    tz = 0.9
    sh = 14 if tz < t < tz + 0.5 else 0
    cam(ctx, 1.05 + 0.01*t, 540, 960, t, shake=sh)
    home(ctx, snow_t=t)
    door(ctx, 760, 1560, 1.0, glow=clamp(1 - (t - tz)/0.8) if t > tz else 0.0)
    jolt = t > tz
    reach = smooth(t/0.8)
    hx = 330; hy = 1560
    pose = dict(ra=(lerp(20, 82, reach), 0), la=(20, 10), look=(1, -0.2), mouth=0.9 if jolt else 0.1, brow=1.0 if jolt else 0.0)
    if jolt: pose.update(ra=(70, -40), look=(0.6, -0.5))
    person(ctx, hx, hy, 0.82, HERO, pose)
    zap_hair(ctx, hx, hy, 0.82, smooth((t - tz)/0.2) if jolt else 0)
    if tz - 0.05 < t < tz + 0.35:
        spark(ctx, hx + 378*0.82 + 10, hy - 520*0.82, 910, 740, 1.0, t, 9)
    burst(ctx, 880, 520, 0.9, tz, t, 'БАХ!', YELLOW, 1.4, 110)
    if t > T('током') - 0.1: label(ctx, 540, 230, 'ПОЧЕМУ БЬЁТ ТОКОМ?', NAVY, T('током') - 0.1, t, 54)

def s2(ctx, t):  # shuffling on carpet, charge builds up
    t0 = SC[1]; tz = T('заряд')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    home(ctx, snow_t=t)
    rug(ctx, 540, 1600, 960, 200)
    x = 540 + 90*math.sin((t - t0)*2.6)
    bob = 10*abs(math.sin((t - t0)*5.2))
    person(ctx, x, 1600 - bob, 0.85, HERO, dict(la=(25, 15), ra=(25, 15), look=(0, 0.2), smile=0.3))
    # rubbing sparks under shoes
    for i in range(3):
        ph = ((t - t0)*2 + i*0.33) % 1
        charge(ctx, x - 60 + i*60, 1590 - ph*160, 18, (1 - ph)*0.9, '-', BLUE)
    k = smooth((t - T('копится') + 0.1)/(tz - T('копится') + 0.4))
    body_charges(ctx, x, 1600 - bob, 0.85, t, k, 14)
    zap_hair(ctx, x, 1600 - bob, 0.85, k*0.6)
    label(ctx, 540, 230, 'ТРЕНИЕ О КОВЁР', NAVY, T('трутся') - 0.1, t, 52)
    if t > tz - 0.1: pop_card(ctx, 540, 400, 640, 140, tz - 0.1, t, 'ЗАРЯД КОПИТСЯ', ORANGE)

def s3(ctx, t):  # summer: humid air carries the charge away
    t0 = SC[2]; tu = T('уносит')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FCBE8'), hexc('#E9F4E0'))
    setc(ctx, hexc('#7FBF6A')); ctx.rectangle(-900, 1500, 2900, 1000); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 850, 330, 90); ctx.fill()
    person(ctx, 540, 1580, 0.85, HERO, dict(la=(25, 10), ra=(25, 10), smile=0.7, look=(0, -0.3)))
    hygrometer(ctx, 200, 520, 120, lerp(30, 70, smooth((t - t0)/1.2)), BLUE)
    rnd = random.Random(9)
    k_away = smooth((t - T('воздух') + 0.1)/1.6)
    for i in range(12):
        bx = 540 + rnd.uniform(-130, 130); by = 1580 - rnd.uniform(100, 460)*0.85
        dx = rnd.uniform(-1, 1); dy = rnd.uniform(-1, -0.3)
        px = bx + dx*520*k_away; py = by + dy*420*k_away
        a = 1 - smooth((k_away - 0.6)/0.4)
        charge(ctx, px, py, 26, a)
        droplet(ctx, px + 26, py - 30, 16*clamp(k_away*3), a)
    for i in range(10):
        x = (i*137 + (t - t0)*40) % 1200 - 60; y = 300 + (i*211) % 1000 + 15*math.sin(t*2 + i)
        droplet(ctx, x, y, 14, 0.55)
    label(ctx, 540, 230, 'ЛЕТОМ ВЛАЖНО', BLUE, t0 + 0.05, t, 56)
    if t > tu: pop_card(ctx, 700, 520, 520, 130, tu, t, 'ЗАРЯД УХОДИТ', GREEN)

def s4(ctx, t):  # winter: heating dries the air, charge stays
    t0 = SC[3]; ts = T('сушит'); td = T('деться')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    home(ctx, wall='#3B3350', snow_t=t)
    radiator(ctx, 260, 1480, 0.8, t, hot=smooth((t - T('отопление'))/0.4))
    hum = lerp(45, 7, smooth((t - ts)/1.4))
    hygrometer(ctx, 800, 470, 130, hum, RED if hum < 20 else BLUE)
    person(ctx, 680, 1580, 0.82, HERO, dict(la=(25, 10), ra=(25, 10), look=(-0.6, 0.1), brow=0.6 if t > td else 0.2, sweat=t > td))
    k = 0.6 + 0.4*smooth((t - T('заряду') + 0.1)/0.6)
    body_charges(ctx, 680, 1580, 0.82, t, k, 16)
    zap_hair(ctx, 680, 1580, 0.82, k)
    label(ctx, 540, 230, 'ЗИМОЙ СУХО', RED, t0 + 0.05, t, 58)
    if t > td - 0.2: pop_card(ctx, 540, 820, 640, 140, td - 0.2, t, 'ЗАРЯДУ НЕКУДА ДЕТЬСЯ', NAVY, size1=54)

def s5(ctx, t):  # close-up: finger to knob, ZAP
    t0 = SC[4]; tz = T('щёлк')
    sh = 18 if tz - 0.05 < t < tz + 0.45 else 0
    cam(ctx, 1.0 + 0.03*(t - t0), 540, 960, t, shake=sh)
    flat_bg(ctx, hexc('#4A3A30'), hexc('#2A2030'))
    # big door surface
    setc(ctx, DOOR); rrect(ctx, 560, -200, 900, 2400, 20); ctx.fill()
    setc(ctx, DOOR2); rrect(ctx, 640, 100, 700, 600, 20); ctx.fill(); rrect(ctx, 640, 1250, 700, 900, 20); ctx.fill()
    kx, ky = 760, 960
    setc(ctx, METAL2); rrect(ctx, kx - 70, ky - 200, 140, 400, 60); ctx.fill()
    knob(ctx, kx, ky, 2.0, glow=clamp(1 - (t - tz)/0.8) if t > tz else 0.25*smooth((t - t0)/1.5))
    k = smooth((t - t0)/(tz - t0 - 0.05))
    gap = lerp(520, 150, k) if t < tz else 150 + 160*smooth((t - tz)/0.25)
    fx = kx - 110 - gap
    hand(ctx, fx, ky - 10, 1.0)
    # charges crowding at fingertip
    for i in range(6):
        a = (1 - smooth((t - tz)/0.15)) if t > tz else k
        charge(ctx, fx - 60 - (i % 3)*70, ky - 70 + (i//3)*110, 22, a*0.95)
    if tz - 0.04 < t < tz + 0.4:
        spark(ctx, fx + 10, ky - 35, kx - 110, ky - 20, 1.0 - smooth((t - tz - 0.25)/0.15), t, 12)
    burst(ctx, 380, 560, 0.95, tz, t, 'ЩЁЛК!', YELLOW, 1.4, 110)
    if t > T('искрой') - 0.1: label(ctx, 540, 1250, 'ИСКРА', NAVY, T('искрой') - 0.1, t, 60)

def s6(ctx, t):  # thousands of volts
    t0 = SC[5]; tv = T('тысячи'); t20 = T('двадцати')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E2850'), hexc('#1E1A30'))
    for i in range(5):
        a = 0.25 + 0.2*math.sin(t*6 + i)
        spark(ctx, 100 + i*220, 500, 160 + i*220, 1300, a*smooth((t - tv)/0.3), t + i, 6)
    person(ctx, 540, 1640, 0.62, HERO, dict(la=(30, 10), ra=(30, 10), mouth=0.8, brow=1.0, look=(0, -0.6)))
    zap_hair(ctx, 540, 1640, 0.62, 1.0)
    label(ctx, 540, 230, 'САМОЕ СТРАННОЕ', NAVY, t0 + 0.05, t, 56)
    if t > tv:
        val = 3000 if t < t20 else int(round(lerp(3000, 20000, smooth((t - t20)/0.5))/1000)*1000)
        txt = f'{val:,}'.replace(',', ' ') + ' В'
        if t >= t20 + 0.5: txt = '20 000+ В'
        pop_card(ctx, 540, 560, 780, 220, tv, t, txt, RED, size1=120)
        if t < t20: mtext(ctx, 'ТЫСЯЧИ ВОЛЬТ', 540, 760, 52, WHITE)
        else: mtext(ctx, 'ИНОГДА БОЛЬШЕ 20 000', 540, 760, 52, YELLOW)

def s7(ctx, t):  # vs socket 220 V
    t0 = SC[6]; tn = T('двести')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    # bars
    hb = 1000*smooth((t - t0)/0.5); hs = 1000*220/20000*smooth((t - tn + 0.1)/0.4)
    setc(ctx, YELLOW); rrect(ctx, 200, 1250 - hb*0.9, 260, hb*0.9, 20); ctx.fill()
    setc(ctx, BLUE); rrect(ctx, 620, 1250 - max(hs, 0.1), 260, max(hs, 0.1), 10); ctx.fill()
    if hb > 100: bolt(ctx, 330, 1250 - hb*0.9 + 130, 0.9)
    mtext(ctx, 'ИСКРА', 330, 1330, 56, WHITE); mtext(ctx, '20 000 В', 330, 1250 - hb*0.9 - 40, 60, YELLOW)
    socket(ctx, 750, 1020, 0.7*popin(t, t0 + 0.1))
    mtext(ctx, 'РОЗЕТКА', 750, 1330, 56, WHITE)
    if t > tn: label(ctx, 750, 790, '220 В', BLUE, tn, t, 72)

def s8(ctx, t):  # very short, tiny energy
    t0 = SC[7]; tm = T('миллионной'); tk = T('капля')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E4A6B'), hexc('#1E2A40'))
    stopwatch(ctx, 540, 700, 230, t, spin=(t - t0)*0.4)
    if t > tm: pop_card(ctx, 540, 1060, 860, 200, tm, t, '< 0,000001 СЕК', RED, 'МЕНЬШЕ МИЛЛИОННОЙ', NAVY, size1=84, size2=48)
    if t > T('энергии') - 0.1:
        k = popin(t, T('энергии') - 0.1)
        droplet(ctx, 540, 1330, 60*k, 1.0, YELLOW)
        if t > tk: label(ctx, 540, 1210, 'ЭНЕРГИИ — КАПЛЯ', ORANGE, tk, t, 56)
    if t > tk + 0.3: check(ctx, 820, 1330, 0.8, smooth((t - tk - 0.3)/0.3))
    label(ctx, 540, 230, 'ПОЧЕМУ НЕ ОПАСНО?', NAVY, t0 + 0.05, t, 54)

def s9(ctx, t):  # we do not feel below 2000 V
    t0 = SC[8]; tc = T('чувствуем')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    home(ctx, snow_t=t)
    # meter
    setc(ctx, WHITE); rrect(ctx, 100, 380, 120, 1100, 60); ctx.fill()
    lvl = 0.5 + 0.35*math.sin((t - t0)*2.2)
    setc(ctx, GREEN); rrect(ctx, 115, 1465 - 1070*lvl*0.55, 90, 1070*lvl*0.55, 45); ctx.fill()
    ty = 1465 - 1070*0.55
    setc(ctx, RED); ctx.set_line_width(10); ctx.set_dash([24, 16]); ctx.move_to(60, ty); ctx.line_to(1020, ty); ctx.stroke(); ctx.set_dash([])
    label(ctx, 640, ty - 70, '2 000 В — ПОРОГ', RED, T('двух') - 0.1, t, 48)
    person(ctx, 640, 1600, 0.75, HERO, dict(la=(25, 10), ra=(25, 10), smile=0.6, look=(-0.4, 0)))
    rnd = random.Random(3)
    for i in range(7):
        ph = ((t - t0)*1.2 + i/7) % 1
        x = 640 + rnd.uniform(-260, 260); y = 1500 - ph*300
        spark(ctx, x, y, x + 20, y - 40, 0.5*(1 - ph), t + i, 3)
    if t > tc: pop_card(ctx, 640, 1000, 620, 140, tc, t, 'НЕ ЧУВСТВУЕМ', GREEN)
    label(ctx, 540, 230, 'СЛАБЫЕ РАЗРЯДЫ', NAVY, t0 + 0.05, t, 54)

def s10(ctx, t):  # trick: key first
    t0 = SC[9]; tk = T('ключом'); ti = T('искра', 1); tp = T('палец')
    sh = 12 if ti < t < ti + 0.4 else 0
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t, shake=sh)
    flat_bg(ctx, hexc('#4A3A30'), hexc('#2A2030'))
    setc(ctx, DOOR); rrect(ctx, 560, -200, 900, 2400, 20); ctx.fill()
    setc(ctx, DOOR2); rrect(ctx, 640, 100, 700, 600, 20); ctx.fill(); rrect(ctx, 640, 1250, 700, 900, 20); ctx.fill()
    kx, ky = 760, 960
    setc(ctx, METAL2); rrect(ctx, kx - 70, ky - 200, 140, 400, 60); ctx.fill()
    knob(ctx, kx, ky, 2.0, glow=clamp(1 - (t - ti)/0.8) if t > ti else 0.0)
    k = smooth((t - T('коснись'))/(ti - T('коснись')))
    gap = lerp(420, 30, k)
    kxt = kx - 110 - gap  # key tip x
    hand(ctx, kxt - 250, ky + 10, 1.0, finger=False)
    key(ctx, kxt - 260, ky - 10, 1.0)
    if ti - 0.04 < t < ti + 0.45:
        spark(ctx, kxt, ky - 10, kx - 110, ky - 10, 1.0 - smooth((t - ti - 0.3)/0.15), t, 11)
    label(ctx, 540, 230, 'ХИТРОСТЬ', GREEN, t0 + 0.05, t, 60)
    if t > tk: label(ctx, 300, 700, 'КЛЮЧ', ORANGE, tk, t, 56)
    if t > tp - 0.1:
        check(ctx, 300, 1180, 1.0, smooth((t - tp + 0.1)/0.3))
        mtext(ctx, 'ПАЛЕЦ ЦЕЛ', 300, 1330, 54, WHITE)

def s11(ctx, t):  # CTA
    t0 = SC[10]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    home(ctx, snow_t=t)
    door(ctx, 820, 1560, 0.9)
    person(ctx, 380, 1560, 0.85, HERO, dict(smile=0.8, look=(0.3, -0.2), la=(150, 40), ra=(25, 10)))
    zap_hair(ctx, 380, 1560, 0.85, 0.8)
    body_charges(ctx, 380, 1560, 0.85, t, 1.0, 6)
    label(ctx, 540, 230, 'ТЕБЯ ТОЖЕ БЬЁТ?', NAVY, t0 + 0.05, t, 58)
    if t > tp: label(ctx, 540, 370, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('ты'), T('летом'), PREV('зимой', 1), T('тянешься'), PREV('теперь'), PREV('розетке'),
                                  T('но'), PREV('заряды'), T('хитрость'), PREV('тебя', 1))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]
