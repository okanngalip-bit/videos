# ================= «Почему мы дрожим от холода» — scenes =================
KEYS = {'ДРОЖИМ', 'ХОЛОДА?', 'АВАРИЙНАЯ', 'ПЕЧКА.', 'ДАТЧИКИ', 'МОЗГУ:', 'ТЕПЛО', 'УХОДИТ.', 'ПРИКАЗ', 'МЫШЦАМ:',
        'СЖИМАТЬСЯ', 'РАССЛАБЛЯТЬСЯ,', 'СЕКУНДУ.', 'НИКУДА', 'ТЕПЛО.', 'ЗУБЫ', 'СТУЧАТ', 'ЧЕЛЮСТИ.', 'ПРОЖОРЛИВАЯ:',
        'ПЯТНАДЦАТЬ', 'МИНУТ', 'ЧАС', 'ТРЕНИРОВКИ.', 'МЛАДЕНЦЫ', 'НЕ', 'УМЕЮТ.', 'БУРЫЙ', 'ЖИР:', 'ТРЯСКИ.',
        'РАБОТАЕТ.', 'ПРОШЛА', 'ТРЕВОЖНЫЙ', 'ЗНАК,', 'СРОЧНО', 'ТЕПЛО!', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'),
            gloves=hexc('#F4BE3C'))
FRIEND = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'), zip=hexc('#3D8A57'))
IRON = hexc('#3A3434'); IRON2 = hexc('#2A2525'); FIRE = hexc('#F2A65A'); FIRE2 = hexc('#F4BE3C')
MUSCLE = hexc('#E06A5E'); MUSCLE2 = hexc('#B84A40'); BROWN = hexc('#9A6340'); BROWN2 = hexc('#7A4A2E')
BABY = dict(top=hexc('#F4E6B8'), pants=hexc('#F4E6B8'), shoes=hexc('#F4E6B8'), hair=hexc('#5A3A22'))

def jit(t, amp=7.0):
    """per-frame shiver offset"""
    f = int(t*30)
    return (amp*(1 if f % 2 else -1)*(0.6 + 0.4*math.sin(f*1.7)), amp*0.4*math.sin(f*2.3))

def teeth(ctx, x, y, s, t, chatter=True):
    """chattering teeth over the mouth of person() with feet at (x,y)"""
    hx, hy = head_c(x, y, s); my = hy + 70*s
    gap = (6 + 10*abs(math.sin(t*40)))*s if chatter else 4*s
    setc(ctx, hexc('#5a1a1a')); rrect(ctx, hx - 42*s, my - 16*s, 84*s, 32*s + gap, 12*s); ctx.fill()
    setc(ctx, WHITE)
    rrect(ctx, hx - 38*s, my - 14*s, 76*s, 14*s, 5*s); ctx.fill()
    rrect(ctx, hx - 38*s, my + gap + 2*s, 76*s, 14*s, 5*s); ctx.fill()
    setc(ctx, hexc('#D8D2C4')); ctx.set_line_width(3*s)
    for i in (-1, 0, 1):
        ctx.move_to(hx + i*19*s, my - 14*s); ctx.line_to(hx + i*19*s, my); ctx.stroke()
        ctx.move_to(hx + i*19*s, my + gap + 2*s); ctx.line_to(hx + i*19*s, my + gap + 16*s); ctx.stroke()

def shiver_lines(ctx, x, y, s, t, a=1.0):
    """little motion marks on both sides of a shivering body"""
    hx, hy = head_c(x, y, s)
    setc(ctx, (1, 1, 1, 0.75*a)); ctx.set_line_width(8*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        for i in range(3):
            ph = 0.5 + 0.5*math.sin(t*25 + i)
            bx = hx + sd*(190 + 20*ph)*s; by = hy + (120 + i*110)*s
            ctx.move_to(bx, by - 30*s); ctx.line_to(bx + sd*18*s, by); ctx.line_to(bx, by + 30*s); ctx.stroke()

def stove(ctx, x, y, s, t, fire=1.0, face=True, chew=0.0, check=0.0):
    """cute pot-belly stove, base centre at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, IRON2)
    for dx in (-110, 110): rrect(ctx, dx - 22, -60, 44, 70, 10); ctx.fill()
    setc(ctx, IRON2); rrect(ctx, -40, -760, 80, 300, 12); ctx.fill()
    setc(ctx, IRON); rrect(ctx, -60, -790, 120, 50, 14); ctx.fill()
    for i in range(3):
        ph = (t*0.5 + i/3) % 1
        setc(ctx, (0.85, 0.85, 0.88, 0.5*(1 - ph))); circle(ctx, 20*math.sin(t + i*2) + ph*40, -820 - ph*260, 35 + ph*50); ctx.fill()
    setc(ctx, IRON); ellipse(ctx, 0, -280, 210, 240); ctx.fill()
    setc(ctx, IRON2); rrect(ctx, -230, -480, 460, 50, 20); ctx.fill(); rrect(ctx, -200, -90, 400, 40, 16); ctx.fill()
    # door with fire
    dh = 150 + 60*chew
    setc(ctx, IRON2); rrect(ctx, -120, -250, 240, dh + 20, 30); ctx.fill()
    g = cairo.RadialGradient(0, -250 + dh*0.6, 10, 0, -250 + dh*0.6, 160)
    g.add_color_stop_rgba(0, FIRE2[0], FIRE2[1], FIRE2[2], fire); g.add_color_stop_rgba(1, RED[0], RED[1], RED[2], 0.8*fire)
    ctx.set_source(g); rrect(ctx, -105, -240, 210, dh, 26); ctx.fill()
    if fire > 0.05:
        for i in range(4):
            fx = -66 + i*44; fh = (60 + 30*math.sin(t*9 + i*1.3))*fire
            setc(ctx, FIRE2[:3] + (0.95*fire,)); ctx.new_path(); ctx.move_to(fx - 22, -240 + dh); ctx.curve_to(fx - 20, -240 + dh - fh*0.6, fx, -240 + dh - fh, fx, -240 + dh - fh); ctx.curve_to(fx, -240 + dh - fh, fx + 20, -240 + dh - fh*0.6, fx + 22, -240 + dh); ctx.close_path(); ctx.fill()
    if face:
        for ex in (-70, 70):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -360, 34, 40); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex + 6*math.sin(t*1.3), -352, 12); ctx.fill()
    if check > 0:
        ctx.save(); ctx.translate(150, -560); ctx.scale(check, check)
        setc(ctx, GREEN); circle(ctx, 0, 0, 70); ctx.fill()
        setc(ctx, WHITE); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(-30, 0); ctx.line_to(-6, 26); ctx.line_to(34, -24); ctx.stroke()
        ctx.restore()
    ctx.restore()

def log_(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, BROWN); rrect(ctx, -90, -28, 180, 56, 26); ctx.fill()
    setc(ctx, hexc('#D9B98A')); ellipse(ctx, 90, 0, 18, 28); ctx.fill()
    setc(ctx, BROWN2); ctx.set_line_width(4); ctx.new_path(); ctx.arc(90, 0, 10, 0, 2*math.pi); ctx.stroke()
    ctx.restore()

def heat_glow(ctx, x, y, r, a):
    if a <= 0: return
    g = cairo.RadialGradient(x, y, r*0.2, x, y, r)
    g.add_color_stop_rgba(0, FIRE[0], FIRE[1], FIRE[2], 0.55*a); g.add_color_stop_rgba(1, FIRE[0], FIRE[1], FIRE[2], 0)
    ctx.set_source(g); circle(ctx, x, y, r); ctx.fill()

def wavy(ctx, x, y, s, t, col, a=1.0, n=3):
    """rising heat squiggles"""
    if a <= 0: return
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(12*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        bx = x + (i - (n - 1)/2)*50*s; ph = (t*0.8 + i*0.3) % 1
        by = y - ph*60*s
        ctx.move_to(bx, by)
        for k in range(1, 9):
            ctx.line_to(bx + 14*s*math.sin(k*1.2 + t*6), by - k*14*s)
        ctx.stroke()

def bubble_think(ctx, x, y, r, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, 8, 12, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, 0, 0, r); ctx.fill()
    ctx.restore()

def muscle(ctx, x, y, s, t, act=1.0, rot=0.0):
    """muscle 'spindle' that squeezes and relaxes fast"""
    q = 0.5 + 0.5*math.sin(t*30)*act
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rx = 120*(1 - 0.18*q); ry = 55*(1 + 0.3*q)
    setc(ctx, hexc('#F1E6CF')); rrect(ctx, -170, -12, 60, 24, 10); ctx.fill(); rrect(ctx, 110, -12, 60, 24, 10); ctx.fill()
    setc(ctx, MUSCLE); ellipse(ctx, 0, 0, rx, ry); ctx.fill()
    setc(ctx, MUSCLE2); ctx.set_line_width(6)
    for i in (-1, 0, 1):
        ctx.move_to(-rx*0.7, i*ry*0.45); ctx.curve_to(-rx*0.2, i*ry*0.6, rx*0.2, i*ry*0.6, rx*0.7, i*ry*0.45); ctx.stroke()
    ctx.restore()

def blanket_baby(ctx, x, y, s, t, glow=0.0):
    """swaddled baby lying in a basket, head on the left"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C98A4B')); rrect(ctx, -330, -40, 660, 200, 80); ctx.fill()
    setc(ctx, hexc('#A86E36')); ctx.set_line_width(10)
    for i in range(-5, 6): ctx.move_to(i*55, -30); ctx.line_to(i*55 + 20, 150); ctx.stroke()
    # swaddle
    setc(ctx, hexc('#8FC7E8')); ellipse(ctx, 60, -60, 240, 110); ctx.fill()
    setc(ctx, hexc('#B9DDF2')); ctx.set_line_width(14)
    for i in range(3): ctx.move_to(-40 + i*90, -160); ctx.curve_to(0 + i*90, -90, -20 + i*90, -20, 20 + i*90, 40); ctx.stroke()
    # brown fat glow between shoulders
    if glow > 0:
        heat_glow(ctx, -60, -60, 230, glow)
        setc(ctx, BROWN[:3] + (glow,)); ellipse(ctx, -60, -70, 70, 42); ctx.fill()
        setc(ctx, BROWN2[:3] + (glow,)); circle(ctx, -80, -78, 12); ctx.fill(); circle(ctx, -40, -62, 10); ctx.fill()
    # head
    setc(ctx, SKIN); circle(ctx, -200, -90, 105); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.new_path(); ctx.arc(-200, -100, 105, math.pi*1.05, math.pi*1.6); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F3A49A', 0.7)); circle(ctx, -270, -60, 20); ctx.fill(); circle(ctx, -140, -60, 20); ctx.fill()
    # sleeping eyes
    setc(ctx, HAIR); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ex in (-240, -165):
        ctx.new_path(); ctx.arc(ex, -100, 18, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
    setc(ctx, hexc('#5a1a1a')); ctx.new_path(); ctx.arc(-202, -48, 14, 0.1*math.pi, 0.9*math.pi); ctx.stroke()
    ctx.restore()

# ---------- 1: shivering on a winter street ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.02*t, 540, 960, t)
    street(ctx, t)
    jx, jy = jit(t, 8)
    x, y, s = 540 + jx, 1500 + jy, 0.72
    person(ctx, x, y, s, HERO, dict(la=(-25, 60), ra=(-25, 60), look=(0, -0.2), brow=1.0, hat='ushanka', mouth=0.2))
    teeth(ctx, x, y, s, t)
    shiver_lines(ctx, 540, 1500, s, t)
    hx, hy = head_c(540, 1500, s)
    breath(ctx, hx + 60, hy + 60*s, 0.8, t, 0.7)
    if t > T('аварийная') - 0.1:
        k = popin(t, T('аварийная') - 0.1)
        bubble_think(ctx, 800, 420, 200, k)
        if k > 0:
            ctx.save(); ctx.translate(800, 420); ctx.scale(k, k)
            stove(ctx, 0, 140, 0.32, t, face=False)
            ctx.restore()
        for i, (bx, by, r) in enumerate(((640, 640, 28), (600, 720, 18))):
            if t > T('аварийная') + 0.1*i: setc(ctx, WHITE); circle(ctx, bx, by, r*popin(t, T('аварийная') + 0.1*i)); ctx.fill()
    pop_card(ctx, 540, 190, 760, 130, 0.25, t, 'ЗАЧЕМ МЫ ДРОЖИМ?', YELLOW, bg=hexc('#2F3A4F'), size1=64)

# ---------- 2: sensors -> brain -> muscles ----------
def s2(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#2B2E55'), hexc('#4A3A6A'))
    snowfall(ctx, t, 20, 0.5, 4)
    jx, jy = jit(t, 5)
    x, y, s = 330 + jx, 1520, 0.62
    sens = [(x - 70*s, y - 420*s), (x + 80*s, y - 140*s), (x + 150*s, y - 470*s)]
    bx, by = 790, 560
    # signals up: blue dots from sensors to brain
    t1, t2 = T('сообщают'), T('мозг')
    if t1 <= t < t2 + 0.3:
        for i, (sx, sy) in enumerate(sens):
            for j in range(3):
                u = ((t - t1)*0.9 + j/3 + i*0.1) % 1
                px = lerp(sx, bx - 120, u); py = lerp(sy, by + 60, u) - 120*math.sin(math.pi*u)
                setc(ctx, hexc('#8FD0F5')); circle(ctx, px, py, 12); ctx.fill()
    hands = person(ctx, x, y, s, HERO, dict(la=(-25, 60), ra=(-25, 60), brow=1.0, mouth=0.3, look=(0.5, -0.4), hat='ushanka'))
    teeth(ctx, x, y, s, t)
    # skin sensors on the arm/leg
    sens = [(x - 70*s, y - 420*s), (x + 80*s, y - 140*s), (x + 150*s, y - 470*s)]
    for i, (sx, sy) in enumerate(sens):
        pulse = 0.5 + 0.5*math.sin(t*6 + i)
        setc(ctx, hexc('#8FD0F5', 0.35)); circle(ctx, sx, sy, 26 + 10*pulse); ctx.fill()
        setc(ctx, hexc('#8FD0F5')); circle(ctx, sx, sy, 14); ctx.fill()
    if t > T('датчики') - 0.1:
        label(ctx, 330, y - 1000*s - 30, 'ДАТЧИКИ В КОЖЕ', BLUE, T('датчики') - 0.1, t, 46)
    # brain big on the right
    bx, by = 790, 560
    k = popin(t, T('сообщают') - 0.15)
    if k > 0:
        ctx.save(); ctx.translate(bx, by); ctx.scale(k, k); ctx.translate(-bx, -by)
        setc(ctx, (1, 1, 1, 0.08)); circle(ctx, bx, by, 230); ctx.fill()
        brain(ctx, bx, by, 1.15, t)
        ctx.restore()
    if T('тепло') - 0.1 <= t < T('мозг') + 0.3:
        for sd in (-1, 1): wavy(ctx, 330 + sd*175, y - 520*s, 0.8, t, RED, smooth((t - T('тепло') + 0.1)/0.3), 2)
        pop_card(ctx, 540, 190, 700, 120, T('тепло') - 0.1, t, 'ТЕПЛО УХОДИТ!', RED, bg=WHITE)
    # orders down: yellow zaps from brain to muscles
    if t > T('мозг') - 0.05:
        for j in range(4):
            u = ((t - T('мозг'))*1.4 + j/4) % 1
            px = lerp(bx - 100, 760, u); py = lerp(by + 150, 1080, u)
            setc(ctx, YELLOW); circle(ctx, px, py, 13); ctx.fill()
        pop_card(ctx, 540, 190, 760, 120, T('приказ') - 0.1, t, 'ПРИКАЗ: ДРОЖАТЬ!', RED, bg=YELLOW)
    if t > T('сжиматься') - 0.1:
        k2 = popin(t, T('сжиматься') - 0.1)
        ctx.save(); ctx.translate(780, 1130); ctx.scale(k2, k2)
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -230 + 8, -130 + 12, 460, 260, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -230, -130, 460, 260, 50); ctx.fill()
        muscle(ctx, 0, -10, 1.0, t, 1.0)
        ctx.restore()
    if t > T('много') - 0.1:
        label(ctx, 700, 1340, 'МНОГО РАЗ В СЕКУНДУ', RED, T('много') - 0.1, t, 42)

# ---------- 3: standing still, all work becomes heat ----------
def s3(ctx, t):
    cam(ctx, 1.0 + 0.015*(t - SC[2]), 540, 960, t)
    street(ctx, t)
    jx, jy = jit(t, 7)
    x, y, s = 540 + jx, 1500 + jy, 0.72
    hx, hy = head_c(540, 1500, s)
    ga = smooth((t - T('почти') + 0.2)/0.8)
    heat_glow(ctx, 540, hy + 260*s, 560, ga)
    person(ctx, x, y, s, HERO, dict(la=(-25, 60), ra=(-25, 60), brow=1.0, mouth=0.2, hat='ushanka', look=(0, -0.3)))
    teeth(ctx, x, y, s, t)
    shiver_lines(ctx, 540, 1500, s, t)
    # walking arrow crossed out
    if t > T('никуда') - 0.1:
        k = popin(t, T('никуда') - 0.1)
        arrow(ctx, 760, 1120, 760 + 220*k, 1120, WHITE, 22, k)
        xmark(ctx, 880, 1120, 0.9, popin(t, T('идёт') - 0.05))
    if t > T('работа') - 0.1:
        wavy(ctx, 540, hy - 160*s, 1.0, t, FIRE, ga, 5)
        pop_card(ctx, 540, 190, 820, 140, T('работа') - 0.1, t, 'ДВИЖЕНИЕ → ТЕПЛО', RED, bg=WHITE, size1=64)

# ---------- 4: chattering teeth close-up ----------
def s4(ctx, t):
    hx, hy = head_c(540, 1500, 0.72)
    z = lerp(1.0, 2.3, smooth((t - SC[3])/0.6))
    cam(ctx, z, 540, lerp(960, hy + 120, smooth((t - SC[3])/0.6)), t)
    street(ctx, t)
    jx, jy = jit(t, 4)
    x, y, s = 540 + jx, 1500 + jy, 0.72
    person(ctx, x, y, s, HERO, dict(la=(-25, 60), ra=(-25, 60), brow=1.0, mouth=0.2, hat='ushanka', look=(0.3, 0)))
    teeth(ctx, x, y, s, t)
    cam(ctx, 1.0, 540, 960, t)
    burst(ctx, 250, 350, 0.75, T('стучат') - 0.05, t, 'ТУК-ТУК!', YELLOW, 1.0, 72)
    if t > T('челюсти') - 0.4:
        label(ctx, 540, 1300, 'МЫШЦЫ ЧЕЛЮСТИ', RED, T('мышцы') - 0.1, t, 52)

# ---------- 5: greedy stove + 15 min = 1 hour ----------
def panel(ctx, cx, cy, k, title, col):
    if k <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -230 + 8, -330 + 12, 460, 640, 50); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -230, -330, 460, 640, 50); ctx.fill()
    mtext(ctx, title, 0, 270, 64, col)
    ctx.restore()

def dumbbell(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#3A3F4B')); rrect(ctx, -110, -12, 220, 24, 10); ctx.fill()
    for sd in (-1, 1): rrect(ctx, sd*110 - 28, -60, 56, 120, 16); ctx.fill()
    ctx.restore()

def s5(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    tp = T('учёные') - 0.1
    if t < tp:
        # stove eating logs
        chew = abs(math.sin((t - SC[4])*7))
        stove(ctx, 540, 1350, 1.05, t, 1.0, True, chew)
        for i in range(3):
            u = ((t - SC[4])*0.9 + i/3) % 1
            log_(ctx, lerp(1100, 560, u), lerp(700, 1110, u) - 120*math.sin(math.pi*u), 0.8*(1 - 0.5*u), u*3)
        burst(ctx, 820, 330, 0.7, T('прожорливая') - 0.05, t, 'ЕЩЁ!', YELLOW, 1.0, 100)
        return
    k1 = popin(t, tp); k2 = popin(t, T('час') - 0.15)
    panel(ctx, 290, 780, k1, '15 МИН', BLUE)
    if k1 > 0:
        ctx.save(); ctx.translate(290, 780); ctx.scale(k1, k1)
        jx, jy = jit(t, 5)
        snowfall(ctx, t, 8, 0.6, 2, -210, 210, -320, 200)
        person(ctx, jx, 190 + jy, 0.42, HERO, dict(la=(-25, 60), ra=(-25, 60), brow=1.0, hat='ushanka'))
        teeth(ctx, jx, 190 + jy, 0.42, t)
        ctx.restore()
    if t > T('организма') - 0.1:
        kk = max(1e-3, popin(t, T('организма') - 0.1)); ctx.save(); ctx.translate(540, 780); ctx.scale(kk, kk)
        setc(ctx, YELLOW); circle(ctx, 0, 0, 62); ctx.fill(); mtext(ctx, '≈', 0, 26, 90, hexc('#222222'))
        ctx.restore()
    panel(ctx, 790, 780, k2, '1 ЧАС', GREEN)
    if k2 > 0:
        ctx.save(); ctx.translate(790, 780); ctx.scale(k2, k2)
        up = 0.5 + 0.5*math.sin(t*6)
        hands = person(ctx, 0, 190, 0.42, FRIEND, dict(la=(lerp(160, 175, up), 0), ra=(lerp(160, 175, up), 0), smile=0.6, sweat=True))
        ang = math.radians(lerp(160, 175, up))
        for sd in (-1, 1):
            a1 = ang*sd
            hx_ = sd*108 + math.sin(a1)*270; hy_ = -260 - 262 + math.cos(a1)*270
            dumbbell(ctx, hx_*0.42, 190 + hy_*0.42, 0.32, 0.0)
        ctx.restore()
    pop_card(ctx, 540, 190, 820, 130, tp, t, 'ИССЛЕДОВАНИЕ В США', YELLOW, bg=hexc('#2F3A4F'), size1=58)

# ---------- 6: babies: brown fat ----------
def s6(ctx, t):
    cam(ctx, 1.0 + 0.02*(t - SC[5]), 540, 960, t)
    flat_bg(ctx, hexc('#4A3A6A'), hexc('#2A2438'))
    # cosy room hint: window with snow
    setc(ctx, hexc('#2B2E55')); rrect(ctx, 640, 380, 330, 400, 30); ctx.fill()
    snowfall(ctx, t, 10, 0.8, 7, 650, 960, 390, 770)
    setc(ctx, hexc('#6A5A8A')); ctx.set_line_width(18); ctx.rectangle(640, 380, 330, 400); ctx.stroke()
    ctx.move_to(805, 380); ctx.line_to(805, 780); ctx.stroke()
    glow = smooth((t - T('бурый') + 0.15)/0.5)
    blanket_baby(ctx, 520, 1180, 1.25, t, glow)
    if t < T('бурый') - 0.2:
        xmark(ctx, 900, 950, 0.8, popin(t, T('не', 2) - 0.1))
        label(ctx, 330, 330, 'НЕ ДРОЖИТ', RED, T('дрожать') - 0.1, t, 56)
    else:
        wavy(ctx, 445, 1000, 1.0, t, FIRE, glow, 3)
        label(ctx, 450, 700, 'БУРЫЙ ЖИР', BROWN, T('бурый') - 0.1, t, 58, 445, 1090)
    if t > T('греет') - 0.1:
        pop_card(ctx, 540, 190, 820, 130, T('греет') - 0.1, t, 'ГРЕЕТ БЕЗ ТРЯСКИ', RED, bg=WHITE, size1=62)
    zzz(ctx, 150, 930, t, 1.0, 1.0)

# ---------- 7: shivering = stove works ----------
def s7(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    street(ctx, t)
    jx, jy = jit(t, 7)
    x, y, s = 360 + jx, 1500 + jy, 0.66
    person(ctx, x, y, s, HERO, dict(la=(-25, 60), ra=(-25, 60), brow=1.0, mouth=0.2, hat='ushanka', look=(0.6, -0.2)))
    teeth(ctx, x, y, s, t)
    shiver_lines(ctx, 360, 1500, s, t)
    stove(ctx, 820, 1480, 0.62, t, 1.0, True, 0.0, popin(t, T('работает') - 0.1))
    heat_glow(ctx, 820, 1300, 300, 0.8)

# ---------- 8: shivering stopped = danger -> go warm ----------
def house(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#7A4A2E')); ctx.rectangle(-200, -300, 400, 300); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.move_to(-250, -290); ctx.line_to(0, -500); ctx.line_to(250, -290); ctx.close_path(); ctx.fill()
    setc(ctx, SNOW); ctx.move_to(-260, -285); ctx.line_to(0, -505); ctx.line_to(260, -285); ctx.line_to(230, -270); ctx.line_to(0, -460); ctx.line_to(-230, -270); ctx.close_path(); ctx.fill()
    g = cairo.RadialGradient(70, -170, 10, 70, -170, 200); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.6); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
    ctx.set_source(g); circle(ctx, 70, -170, 200); ctx.fill()
    setc(ctx, YELLOW); rrect(ctx, 10, -230, 120, 110, 10); ctx.fill()
    setc(ctx, hexc('#3A2418')); rrect(ctx, -140, -190, 90, 190, 10); ctx.fill()
    ctx.restore()

def s8(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#1E2244'), hexc('#3B3A62'))
    setc(ctx, SNOW); ctx.rectangle(-900, 1500, 2900, 1000); ctx.fill()
    snowfall(ctx, t, 60, 0.95, 9)
    tw = T('срочно') - 0.1
    stopped = t > T('прошла') - 0.05
    if t < tw:
        jx, jy = jit(t, 0 if stopped else 7)
        x, y, s = 540 + jx, 1500 + jy, 0.72
        person(ctx, x, y, s, HERO, dict(la=(10, 10), ra=(10, 10), lid=1.2 if stopped else 0.0, flat=stopped, hat='ushanka', look=(0, 0.3)))
        if not stopped: teeth(ctx, x, y, s, t); shiver_lines(ctx, 540, 1500, s, t)
        if t > T('тревожный') - 0.1:
            k = popin(t, T('тревожный') - 0.1)
            ctx.save(); ctx.translate(820, 520); ctx.scale(k, k)
            setc(ctx, (0, 0, 0, 0.3)); ctx.move_to(8, -150 + 12); ctx.line_to(158, 110 + 12); ctx.line_to(-142, 110 + 12); ctx.close_path(); ctx.fill()
            setc(ctx, RED); ctx.move_to(0, -150); ctx.line_to(150, 110); ctx.line_to(-150, 110); ctx.close_path(); ctx.fill()
            mtext(ctx, '!', 0, 80, 170, WHITE)
            ctx.restore()
        if stopped:
            label(ctx, 300, 420, 'ДРОЖЬ ПРОШЛА', BLUE, T('прошла') - 0.05, t, 50)
    else:
        house(ctx, 760, 1500, 1.15, t)
        u = smooth((t - tw)/1.6)
        x = lerp(160, 470, u); ph = (t - tw)*8
        person(ctx, x, 1500 - abs(math.sin(ph))*14, 0.62, HERO, dict(la=(30*math.sin(ph), 10), ra=(-30*math.sin(ph), 10), hat='ushanka', look=(0.8, 0), brow=1.0, mouth=0.5))
        pop_card(ctx, 540, 220, 760, 140, tw, t, 'СРОЧНО В ТЕПЛО!', RED, bg=YELLOW)

# ---------- 9: CTA ----------
def s9(ctx, t):
    cam(ctx, 1.0 + 0.02*(t - SC[8]), 540, 960, t)
    flat_bg(ctx, hexc('#4A3A6A'), hexc('#2A2438'))
    setc(ctx, hexc('#2B2E55')); rrect(ctx, 360, 480, 360, 420, 30); ctx.fill()
    snowfall(ctx, t, 12, 0.8, 5, 370, 710, 490, 890)
    setc(ctx, hexc('#6A5A8A')); ctx.set_line_width(18); ctx.rectangle(360, 480, 360, 420); ctx.stroke()
    stove(ctx, 880, 1450, 0.55, t, 1.0, True)
    heat_glow(ctx, 880, 1300, 300, 0.7)
    jx, jy = jit(t, 3)
    person(ctx, 300 + jx, 1460, 0.6, HERO, dict(la=(-25, 60), ra=(-25, 60), smile=0.6, look=(0.5, -0.3)))
    person(ctx, 590, 1460, 0.58, FRIEND, dict(la=(150, 20), look=(-0.5, -0.3), mouth=0.6, brow=1))
    if t > T('пиши') - 0.1:
        k = popin(t, T('пиши') - 0.1)
        ctx.save(); ctx.translate(540, 240); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -250 + 10, -110 + 14, 500, 200, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -250, -110, 500, 200, 50); ctx.fill()
        ctx.move_to(-120, 80); ctx.line_to(-170, 160); ctx.line_to(-40, 80); ctx.close_path(); ctx.fill()
        for i in range(3):
            setc(ctx, (YELLOW, RED, GREEN)[i]); circle(ctx, -110 + i*110, -10, 34 + 6*math.sin(t*6 + i)); ctx.fill()
        ctx.restore()

SC = [0.0] + [w - 0.07 for w in (T('датчики'), T('тело'), T('даже'), T('печка', 1), T('вот'), T('дрожишь'), PREV('если'), T('тебя'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
