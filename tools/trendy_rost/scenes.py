# ================= «Почему утром ты выше» — scenes =================
KEYS = {'УТРОМ', 'ВЫШЕ,', 'ВЕЧЕРОМ.', 'САНТИМЕТР!', 'ДИСКИ,', 'ПОДУШЕЧКИ,', 'ЖИДКОСТИ.', 'ДАВИТ', 'ВЫЖИМАЕТСЯ,', 'ПРОСЕДАЮТ,',
        'НИЖЕ.', 'ПЕРВЫЕ', 'ЧАСЫ', 'ЛЕЖИШЬ.', 'ГУБКА.', 'ВЫШЕ.', 'ПОВОРОТ.', 'КОСМОСЕ', 'ТРЁХ', 'ПРОЦЕНТОВ', 'ПЯТИ',
        'САНТИМЕТРОВ!', 'ЗЕМЛЕ', 'ОБРАТНО.', 'УТРА.', 'НИЖЕ?', 'КОММЕНТАРИЯХ.'}
HERO = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
PJ = dict(top=hexc('#E8833A'), pants=hexc('#C96A3A'), shoes=hexc('#E8B48F'), hair=hexc('#2A1A12'))
ASTRO = dict(top=hexc('#F2EFE8'), pants=hexc('#DCD8CF'), shoes=hexc('#8A8F99'), hair=hexc('#2A1A12'), gloves=hexc('#F4F4F4'), zip=hexc('#D9483B'))
NAVY = hexc('#2E4A6B'); DISC = hexc('#7FC4F0'); DISC2 = hexc('#4F9AD0')
FLOOR_Y = 1380

def tall(ctx, x, y, k, fn):
    """draw fn() stretched vertically by k around the feet (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(1, k); ctx.translate(-x, -y); fn(); ctx.restore()

def ruler(ctx, x, y0, y1, w=90):
    setc(ctx, hexc('#F1E6CF')); rrect(ctx, x - w/2, y1, w, y0 - y1, 14); ctx.fill()
    setc(ctx, hexc('#8A6C55')); ctx.set_line_width(5)
    i = 0; yy = y0 - 20
    while yy > y1 + 10:
        L = 50 if i % 5 == 0 else 25
        ctx.move_to(x - w/2, yy); ctx.line_to(x - w/2 + L, yy); ctx.stroke(); yy -= 24; i += 1

def mark(ctx, x0, x1, y, col, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(10); ctx.set_dash([24, 14]); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke(); ctx.set_dash([])

def sun(ctx, x, y, r, t):
    setc(ctx, YELLOW); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i*math.pi/5 + t*0.6
        ctx.move_to(x + math.cos(a)*(r + 18), y + math.sin(a)*(r + 18)); ctx.line_to(x + math.cos(a)*(r + 48), y + math.sin(a)*(r + 48)); ctx.stroke()

def moon(ctx, x, y, r, bg):
    setc(ctx, hexc('#F1E6CF')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc(bg)); circle(ctx, x + r*0.45, y - r*0.2, r*0.85); ctx.fill()

def stars(ctx, t, n=60, seed=3, a=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, 2000); r = rnd.uniform(2, 6)
        setc(ctx, (1, 1, 1, a*(0.5 + 0.5*math.sin(t*3 + i)))); circle(ctx, x, y, r); ctx.fill()

def spine(ctx, cx, yb, n, vh, dh, w, squeeze=0.0, t=0.0, face=True):
    """vertical stack from bottom yb upward; squeeze 0..1 flattens discs. returns top y"""
    y = yb
    dhh = dh*(1 - 0.6*squeeze)
    for i in range(n):
        # vertebra
        setc(ctx, BONE2); rrect(ctx, cx - w/2 - 40, y - vh*0.62, w + 80, vh*0.3, 14); ctx.fill()
        setc(ctx, BONE); rrect(ctx, cx - w/2, y - vh, w, vh, 26); ctx.fill()
        y -= vh
        if i < n - 1:
            ww = w*(0.92 + 0.12*squeeze)
            setc(ctx, DISC2); rrect(ctx, cx - ww/2, y - dhh, ww, dhh, dhh/2); ctx.fill()
            setc(ctx, DISC); rrect(ctx, cx - ww/2 + 10, y - dhh + 6, ww - 20, dhh - 16, (dhh - 16)/2); ctx.fill()
            if face and dhh > 30:
                for ex in (-28, 28):
                    setc(ctx, WHITE); circle(ctx, cx + ex, y - dhh/2, 11); ctx.fill()
                    setc(ctx, hexc('#141414')); circle(ctx, cx + ex, y - dhh/2 + (2 if squeeze < 0.5 else 4), 5); ctx.fill()
            y -= dhh
    return y

def drop(ctx, x, y, s, a=1.0):
    setc(ctx, DISC[:3] + (a,)); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -30); ctx.curve_to(18, -5, 22, 10, 0, 22); ctx.curve_to(-22, 10, -18, -5, 0, -30); ctx.fill(); ctx.restore()

def bed(ctx, x, y, w):
    setc(ctx, hexc('#6B4F3A')); rrect(ctx, x - w/2, y - 40, w, 120, 20); ctx.fill()
    rrect(ctx, x - w/2 - 10, y - 200, 50, 300, 20); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, x - w/2 + 50, y - 110, 200, 80, 34); ctx.fill()

def window(ctx, x, y, night, t):
    setc(ctx, hexc('#2A2540')); rrect(ctx, x - 160, y - 190, 320, 380, 30); ctx.fill()
    setc(ctx, hexc('#1E2A4A' if night else '#8FD0F0')); rrect(ctx, x - 140, y - 170, 280, 340, 20); ctx.fill()
    if night: moon(ctx, x + 40, y - 60, 50, '#1E2A4A')
    else: sun(ctx, x + 30, y - 50, 45, t)
    setc(ctx, hexc('#2A2540')); ctx.rectangle(x - 6, y - 170, 12, 340); ctx.fill(); ctx.rectangle(x - 140, y - 6, 280, 12); ctx.fill()

def astronaut(ctx, x, y, s, k, pose, t):
    def f():
        person(ctx, x, y, s, ASTRO, pose)
        hx, hy = head_c(x, y, s)
        setc(ctx, (0.75, 0.88, 1.0, 0.28)); circle(ctx, hx, hy, 165*s); ctx.fill()
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(14*s); circle(ctx, hx, hy, 165*s); ctx.stroke()
        setc(ctx, (1, 1, 1, 0.7)); ctx.new_path(); ctx.arc(hx, hy, 130*s, 3.6, 4.3); ctx.stroke()
    tall(ctx, x, y, k, f)

# ---------- s1: hook — morning vs evening ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.01*t, 540, 960, t)
    setc(ctx, hexc('#F4D9A6')); ctx.rectangle(-900, -400, 1440, 2800); ctx.fill()
    setc(ctx, hexc('#2B2747')); ctx.rectangle(540, -400, 1500, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877')); ctx.rectangle(-900, FLOOR_Y, 1440, 900); ctx.fill()
    setc(ctx, hexc('#1E1B33')); ctx.rectangle(540, FLOOR_Y, 1500, 900); ctx.fill()
    sun(ctx, 120, 300, 55, t); moon(ctx, 960, 300, 55, '#2B2747')
    s = 0.68; kk = 1.0 + 0.08*smooth((t - T('сантиметр!') + 0.3)/0.5)
    ruler(ctx, 470, FLOOR_Y, 600); ruler(ctx, 1010, FLOOR_Y, 600)
    tall(ctx, 290, FLOOR_Y, kk, lambda: person(ctx, 290, FLOOR_Y, s, HERO, dict(smile=0.6, la=(20, 10), ra=(150, 30))))
    person(ctx, 780, FLOOR_Y, s, HERO, dict(lid=0.6, mouth=0.1, la=(10, 5), ra=(10, 5)))
    top_m = FLOOR_Y - 805*s*kk; top_e = FLOOR_Y - 805*s
    mark(ctx, 120, 520, top_m, RED); mark(ctx, 620, 1000, top_e, YELLOW)
    label(ctx, 290, 520, 'УТРО', RED, 0.15, t, 58)
    label(ctx, 780, 520, 'ВЕЧЕР', NAVY, T('вечером.') - 0.15, t, 58)
    pop_card(ctx, 540, 1200, 560, 150, T('сантиметр!') - 0.2, t, '≈ 1 СМ', RED, size1=82)

# ---------- s2: discs between vertebrae ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    # small silhouette with highlighted spine
    person(ctx, 250, FLOOR_Y, 0.72, HERO, dict(look=(1, 0), smile=0.3))
    hx, hy = head_c(250, FLOOR_Y, 0.72)
    setc(ctx, BONE); ctx.set_line_width(16); ctx.set_dash([14, 8]); ctx.move_to(250, hy + 120); ctx.line_to(250, FLOOR_Y - 230); ctx.stroke(); ctx.set_dash([])
    k = smooth((t - t0)/0.5)
    setc(ctx, WHITE[:3] + (0.8*k,)); ctx.set_line_width(6); ctx.move_to(275, hy + 300); ctx.line_to(560, 760); ctx.stroke()
    spine(ctx, 760, 1330, 5, 120, 70, 260, 0.0, t, face=t > T('мягкие') - 0.2)
    label(ctx, 760, 330, 'ПОЗВОНКИ', NAVY, T('позвонками') - 0.15, t, 56)
    if t > T('диски,') - 0.15:
        label(ctx, 760, 460, 'ДИСКИ', hexc('#2F7FB8'), T('диски,') - 0.15, t, 56)
        a = smooth((t - T('диски,'))/0.4)
        for yy in (1330 - 120 - 35, 1330 - 2*120 - 70 - 35):
            setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_width(8); circle(ctx, 760, yy, 170); ctx.stroke()
    if t > T('жидкости.') - 0.2:
        for i in range(3):
            drop(ctx, 960 + 40*i, 640 - 20*math.sin(t*4 + i), 1.2, smooth((t - T('жидкости.') + 0.2)/0.3))

# ---------- s3: all day the weight presses ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    setc(ctx, hexc('#F4D9A6')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    sun(ctx, 900, 260, 60, t)
    ph = 0 if t < T('ходишь,') - 0.1 else (1 if t < T('сидишь,') - 0.1 else 2)
    s = 0.7
    if ph == 0:
        person(ctx, 540, FLOOR_Y, s, HERO, dict(smile=0.3))
        label(ctx, 540, 330, 'СТОИШЬ', NAVY, t0, t, 60)
    elif ph == 1:
        sw = math.sin(t*9)*25
        person(ctx, 540 + 40*math.sin(t*2), FLOOR_Y, s, HERO, dict(la=(sw, 10), ra=(-sw, 10), look=(1, 0), smile=0.3))
        label(ctx, 540, 330, 'ХОДИШЬ', NAVY, T('ходишь,') - 0.1, t, 60)
    else:
        sy = 1160
        setc(ctx, hexc('#8A5A35'))
        rrect(ctx, 380, sy - 520, 44, 520 + 10, 16); ctx.fill()          # chair back
        rrect(ctx, 380, sy, 330, 40, 14); ctx.fill()                     # seat
        ctx.rectangle(395, sy + 40, 26, FLOOR_Y - sy - 40); ctx.fill(); ctx.rectangle(668, sy + 40, 26, FLOOR_Y - sy - 40); ctx.fill()
        for dx in (0, 24):
            setc(ctx, HERO['pants']); rrect(ctx, 480 + dx, sy - 60, 230, 62, 28); ctx.fill()   # thigh
            rrect(ctx, 652 + dx, sy - 50, 58, FLOOR_Y - sy + 20, 26); ctx.fill()              # shin
            setc(ctx, HERO['shoes']); rrect(ctx, 650 + dx, FLOOR_Y - 38, 96, 40, 18); ctx.fill()
        person(ctx, 540, sy + 90, s, HERO, dict(legs=False, look=(0.6, 0), smile=0.2))
        label(ctx, 540, 330, 'СИДИШЬ', NAVY, T('сидишь,') - 0.1, t, 60)
    if t > T('вес') - 0.2:
        k = smooth((t - T('вес') + 0.2)/0.4)
        hx, hy = head_c(540, FLOOR_Y if ph < 2 else 1250, s)
        for dx in (-160, 0, 160):
            arrow(ctx, 540 + dx, hy - 330 + 30*math.sin(t*6 + dx), 540 + dx, hy - 190, RED, 26, k)
        if t > T('давит') - 0.15:
            pop_card(ctx, 540, 520, 520, 140, T('давит') - 0.15, t, 'ДАВИТ!', RED, size1=86)

# ---------- s4: fluid squeezed out — you get shorter ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    sq = smooth((t - T('выжимается,') + 0.3)/2.2)
    top = spine(ctx, 540, 1350, 5, 120, 80, 280, sq, t)
    # weight on top
    setc(ctx, hexc('#55505E')); rrect(ctx, 360, top - 190, 360, 180, 30); ctx.fill()
    mtext(ctx, 'ВЕС', 540, top - 75, 80, WHITE)
    # flying droplets
    if sq > 0.02:
        for i in range(8):
            ph = ((t*0.9 + i*0.37) % 1.0)
            side = -1 if i % 2 else 1
            yy = 1350 - 120 - 40 - (i % 4)*(120 + 80*(1 - 0.6*sq))
            drop(ctx, 540 + side*(170 + 260*ph), yy - 80*ph + 120*ph*ph, 1.0, (1 - ph)*min(1, sq*4))
    # height marker before/after
    full = 1350 - 5*120 - 4*80 - 190
    mark(ctx, 120, 330, full, YELLOW, 0.9)
    mark(ctx, 750, 960, top - 190, RED, 0.9)
    if t > T('ниже.') - 0.2:
        burst(ctx, 820, 420, 0.9, T('ниже.') - 0.2, t, 'НИЖЕ!', YELLOW, dur=4, size=100)

# ---------- s5: most of it in the first hours ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    cx, cy = 540, 820
    setc(ctx, WHITE); circle(ctx, cx, cy, 280); ctx.fill()
    setc(ctx, hexc('#E8833A', 0.35)); ctx.move_to(cx, cy)
    sweep = smooth((t - T('первые') + 0.2)/1.2)*math.pi*0.5
    ctx.arc(cx, cy, 260, -math.pi/2, -math.pi/2 + sweep); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2438'))
    for i in range(12):
        a = i*math.pi/6; ctx.set_line_width(12 if i % 3 == 0 else 6)
        ctx.move_to(cx + math.cos(a)*230, cy + math.sin(a)*230); ctx.line_to(cx + math.cos(a)*255, cy + math.sin(a)*255); ctx.stroke()
    ang = -math.pi/2 + sweep
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(22); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(ang)*150, cy + math.sin(ang)*150); ctx.stroke()
    ctx.set_line_width(12); a2 = t*6; ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a2)*210, cy + math.sin(a2)*210); ctx.stroke()
    setc(ctx, RED); circle(ctx, cx, cy, 22); ctx.fill()
    label(ctx, 540, 330, 'БОЛЬШЕ ВСЕГО —', NAVY, t0, t, 56)
    pop_card(ctx, 540, 1250, 720, 160, T('первые') - 0.15, t, 'ПЕРВЫЕ ЧАСЫ', RED, size1=84)

# ---------- s6: night — discs refill, morning taller ----------
def s6(ctx, t):
    t0 = SC[5]
    morning = t > T('утром', 1) - 0.15
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    setc(ctx, hexc('#F4D9A6' if morning else '#2B2747')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877' if morning else '#1E1B33')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    window(ctx, 820, 330, not morning, t)
    if not morning:
        bed(ctx, 480, FLOOR_Y - 120, 760)
        ctx.save(); ctx.translate(200, FLOOR_Y - 180); ctx.rotate(-math.pi/2)
        person(ctx, 0, 820*0.62, 0.62, PJ, dict(blink=True, la=(10, 0), ra=(10, 0)))
        ctx.restore()
        setc(ctx, hexc('#5FA8D3')); rrect(ctx, 380, FLOOR_Y - 210, 520, 130, 40); ctx.fill()  # blanket over legs
        zzz(ctx, 300, 820, t, 1.0, 1.4)
        # mini spine refilling
        if t > T('давление') - 0.2:
            sw = smooth((t - T('диски', 2) + 0.2)/1.5)
            ctx.save(); ctx.translate(0, 0)
            spine(ctx, 540, 640, 3, 80, 30 + 50*sw, 200, 0.0, t, face=False)
            ctx.restore()
            if sw > 0:
                for i in range(4):
                    ph = ((t*0.8 + i*0.25) % 1.0)
                    drop(ctx, 540 + (-1 if i % 2 else 1)*(320 - 200*ph), 520 - 40*ph, 0.9, (1 - ph)*sw)
        if t > T('губка.') - 0.2:
            label(ctx, 540, 140, 'КАК ГУБКА', hexc('#2F7FB8'), T('губка.') - 0.2, t, 56)
    else:
        ruler(ctx, 760, FLOOR_Y, 600)
        kk = 1.0 + 0.08*smooth((t - T('опять') + 0.1)/0.4)
        tall(ctx, 470, FLOOR_Y, kk, lambda: person(ctx, 470, FLOOR_Y, 0.68, HERO, dict(smile=0.7, la=(160, 30), ra=(160, 30))))
        mark(ctx, 300, 820, FLOOR_Y - 805*0.68*kk, RED)
        label(ctx, 540, 330, 'УТРОМ ОПЯТЬ ВЫШЕ!', RED, T('утром', 1) - 0.15, t, 56)

# ---------- s7: twist + space ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    sky(ctx, '#0E1230', '#1E1A3A')
    stars(ctx, t, 70)
    # earth in the corner
    setc(ctx, hexc('#3F7FC4')); circle(ctx, 960, 1720, 420); ctx.fill()
    setc(ctx, hexc('#4FA36B')); ellipse(ctx, 860, 1480, 140, 70); ctx.fill(); ellipse(ctx, 1060, 1600, 90, 120); ctx.fill()
    if t < T('космосе') - 0.15:
        burst(ctx, 540, 820, 1.2, t0 - 0.05, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)
        return
    t1 = T('космосе') - 0.15
    k = 1.0 + 0.09*smooth((t - T('вытягиваются') + 0.1)/1.2)
    fy = FLOOR_Y - 60 + 30*math.sin(t*1.5)
    ctx.save(); ctx.translate(540, fy - 300); ctx.rotate(0.12*math.sin(t*0.9)); ctx.translate(-540, -(fy - 300))
    astronaut(ctx, 540, fy, 0.66, k, dict(la=(120, 30), ra=(120, 30), smile=0.6, look=(0, -0.4)), t)
    ctx.restore()
    if t < T('вытягиваются') - 0.2:
        label(ctx, 540, 300, 'НЕТ ГРАВИТАЦИИ', NAVY, t1, t, 54)
    else:
        top = fy - 805*0.66*k
        arrow(ctx, 900, fy - 380, 900, top - 20, YELLOW, 18, smooth((t - T('вытягиваются') + 0.2)/0.4))
        pop_card(ctx, 540, 300, 600, 220, T('трёх') - 0.15, t, '+3% РОСТА', RED,
                 'ДО +5 СМ' if t > T('пяти') - 0.15 else ' ', NAVY, size1=96, size2=70)

# ---------- s8: back on Earth ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky(ctx, '#8FD0F0', '#DDEFF5')
    cloud(ctx, 120, 300, 1.0); cloud(ctx, 760, 420, 0.8)
    setc(ctx, hexc('#4FA36B')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    k = 1.09 - 0.09*smooth((t - T('возвращает') + 0.1)/0.8)
    astronaut(ctx, 540, FLOOR_Y, 0.66, k, dict(la=(15, 10), ra=(15, -10), brow=0.6, mouth=0.4, look=(0, -0.6)), t)
    a = smooth((t - T('гравитация') + 0.2)/0.4)
    for dx in (-330, 330):
        arrow(ctx, 540 + dx, 520 + 30*math.sin(t*6), 540 + dx, 900, RED, 24, a)
    label(ctx, 540, 300, 'ЗЕМЛЯ ТЯНЕТ ВНИЗ', RED, t0, t, 54)

# ---------- s9: measure in the morning ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    setc(ctx, hexc('#F4D9A6')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    window(ctx, 860, 380, False, t)
    ruler(ctx, 640, FLOOR_Y, 560)
    person(ctx, 400, FLOOR_Y, 0.7, HERO, dict(smile=0.8, ra=(160, 30), la=(20, 10), look=(0.6, -0.4)))
    mark(ctx, 260, 700, FLOOR_Y - 805*0.7, RED)
    pop_card(ctx, 540, 1180, 760, 150, T('меряйся') - 0.15, t, 'МЕРЯЙСЯ С УТРА', RED, size1=74)

# ---------- s10: CTA ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    ruler(ctx, 540, 1350, 560)
    person(ctx, 300, 1350, 0.62, HERO, dict(look=(0.8, -0.3), brow=0.5, mouth=0.3))
    person(ctx, 780, 1350, 0.62, PJ, dict(look=(-0.8, -0.3), smile=0.5))
    label(ctx, 540, 300, 'А ТЫ ЗАМЕЧАЛ?', RED, t0 + 0.05, t, 64)
    for j, (txt, xx, yy) in enumerate((('ПИШИ', 300, 440), ('В КОММЕНТАХ', 700, 440))):
        if t > T('пиши') - 0.2 + 0.15*j:
            label(ctx, xx, yy, txt, NAVY, T('пиши') - 0.2 + 0.15*j, t, 46)

SC = [0.0, T('между') - 0.12, T('весь') - 0.12, T('жидкость') - 0.12, T('больше') - 0.12, T('ночью') - 0.3,
      T('теперь') - 0.2, T('но') - 0.12, T('так') - 0.12, T('замечал,') - 0.3]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
CUTS = [b for (a, b, f) in SCENES[:-1]]
