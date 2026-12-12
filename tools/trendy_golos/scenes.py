
# ===== «Почему свой голос на записи звучит чужим» — scenes =====
KEYS = {'ЗАПИСИ', 'ПРОВАЛИТЬСЯ', 'СПОКОЙНО.', 'ДВУМЯ', 'ВОЗДУХУ,', 'КОСТИ', 'КОСТИ,', 'ЧЕРЕПА.', 'НИЗКИЕ', 'БАРХАТНЫЕ',
        'ГЛУБЖЕ', 'МИКРОФОН', 'ВОЗДУХ.', 'ТОНЬШЕ', 'ЧУЖОЙ.', 'ПРОВЕРЬ.', 'ЗАТКНИ', 'ОТРЕЗАН,', 'ГУДИТ.', 'ПОВОРОТ.',
        '2013', '80', 'ТАЙКОМ', 'СОБСТВЕННЫЕ.', 'УЗНАЛИ', 'ВЫШЕ,', 'ЛЮБИШЬ,', 'ТВОЙ.', 'НРАВИТСЯ', 'КОММЕНТАРИИ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
SKIN2 = hexc('#D49C78')

def head_w(x, y, s):  # world centre of person's head (legs=False, bow=0)
    return x, y - 680*s

def wave(ctx, x0, x1, y, amp, period, col, lw=12, ph=0.0, a=1.0, env=True):
    if a <= 0: return
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    n = 120
    for i in range(n + 1):
        u = i/n; xx = lerp(x0, x1, u)
        e = math.sin(math.pi*u) if env else 1.0
        yy = y + amp*e*math.sin(2*math.pi*(xx - x0)/period - ph)
        ctx.line_to(xx, yy)
    ctx.stroke()

def rings(ctx, x, y, t, col, rmax=260, n=3, lw=10, speed=0.8, a=1.0):
    for k in range(n):
        u = ((t*speed + k/n) % 1.0)
        setc(ctx, col[:3] + (a*(1 - u),)); ctx.set_line_width(lw); ctx.new_path(); ctx.arc(x, y, 40 + u*rmax, 0, 2*math.pi); ctx.stroke()

def phone(ctx, x, y, s, t, thin=False, play=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, -90, -170, 180, 340, 30); ctx.fill()
    setc(ctx, hexc('#2E4A6B')); rrect(ctx, -75, -150, 150, 300, 18); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 80, 32); ctx.fill()
    setc(ctx, WHITE); circle(ctx, 0, 80, 12); ctx.fill()
    if play:
        wave(ctx, -60, 60, -40, 22 if not thin else 10, 30 if not thin else 12, YELLOW if not thin else BLUE, 7, t*12)
    ctx.restore()

def mic(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#55595F')); rrect(ctx, -14, 60, 28, 200, 10); ctx.fill()
    rrect(ctx, -80, 250, 160, 30, 14); ctx.fill()
    setc(ctx, hexc('#2A2D33')); ctx.set_line_width(16); ctx.new_path(); ctx.arc(0, -10, 100, 0.1*math.pi, 0.9*math.pi); ctx.stroke()
    setc(ctx, hexc('#9AA0A8')); rrect(ctx, -70, -190, 140, 230, 70); ctx.fill()
    setc(ctx, hexc('#7A8088')); ctx.set_line_width(6)
    for k in range(5):
        ctx.move_to(-60, -150 + k*38); ctx.line_to(60, -150 + k*38); ctx.stroke()
    ctx.restore()

def xmark(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, RED); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-60, -60); ctx.line_to(60, 60); ctx.move_to(60, -60); ctx.line_to(-60, 60); ctx.stroke()
    ctx.restore()

def star(ctx, x, y, r, col):
    setc(ctx, col); ctx.new_path()
    for i in range(10):
        rr = r if i % 2 == 0 else r*0.45; a = -math.pi/2 + i*math.pi/5
        ctx.line_to(x + rr*math.cos(a), y + rr*math.sin(a))
    ctx.close_path(); ctx.fill()

def stars(ctx, x, y, r, n, k=1.0):
    for i in range(5):
        star(ctx, x + (i - 2)*r*2.3, y, r*k, YELLOW if i < n else hexc('#5A5566'))

def heart(ctx, x, y, s, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col); ctx.new_path()
    ctx.move_to(0, 60); ctx.curve_to(-140, -30, -70, -130, 0, -60); ctx.curve_to(70, -130, 140, -30, 0, 60); ctx.close_path(); ctx.fill()
    ctx.restore()

def headphones(ctx, x, y, s):
    hx, hy = head_w(x, y, s)
    setc(ctx, hexc('#2B2B33')); ctx.set_line_width(26*s); ctx.new_path(); ctx.arc(hx, hy - 10*s, 150*s, math.pi*1.05, math.pi*1.95); ctx.stroke()
    for sd in (-1, 1):
        setc(ctx, hexc('#2B2B33')); rrect(ctx, hx + sd*140*s - 34*s, hy - 50*s, 68*s, 120*s, 30*s); ctx.fill()
        setc(ctx, YELLOW); rrect(ctx, hx + sd*140*s - 14*s, hy - 30*s, 28*s, 80*s, 12*s); ctx.fill()

def rec_card(ctx, x, y, s, t, col, k, mark=None):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -142, -82, 300, 180, 30); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -150, -90, 300, 180, 30); ctx.fill()
    setc(ctx, col); circle(ctx, -95, 0, 34); ctx.fill()
    setc(ctx, WHITE); ctx.move_to(-105, -18); ctx.line_to(-105, 18); ctx.line_to(-77, 0); ctx.close_path(); ctx.fill()
    wave(ctx, -45, 125, 0, 34, 34, col, 8, t*8)
    ctx.restore()

# --- S1: hook — hearing your recorded voice
def s1(ctx, t):
    t1 = SC[1]; ts = T('спокойно'); tp = T('провалиться')
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 1.5)
    room(ctx)
    sink = 90*smooth((t - tp)/0.5)*(1 - smooth((t - ts)/0.5))
    cringe = t < ts
    hands = person(ctx, 540, 1900 + sink, 1.15, HERO, dict(legs=False, look=(0.5, 0.2), brow=1.0 if cringe else 0.0, sweat=cringe and t > 1.0,
                                                    mouth=0.5 if cringe else 0, smile=0 if cringe else 0.6, la=(10, 20), ra=(40, 120)))
    hx, hy = hands[1]; px, py = 540 + 1.15*hx, 1900 + sink + 1.15*(hy - 260)
    phone(ctx, px + 30, py - 120, 0.9, t)
    if cringe: rings(ctx, px + 30, py - 120, t, YELLOW, 200, 3, 8, 1.2, 0.8)
    pop_card(ctx, 540, 250, 820, 160, 0.25, t, 'ЭТО МОЙ ГОЛОС?!', RED, size1=72) if cringe else \
        pop_card(ctx, 540, 250, 820, 160, ts, t, 'ЭТО НОРМАЛЬНО', GREEN, size1=72)

# --- S2: two paths to the ear
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; ta = T('воздуху'); tb = T('кости')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx)
    s = 1.5; hx, hy = head_w(540, 2000, s)
    person(ctx, 540, 2000, s, HERO, dict(legs=False, mouth=talking(t), look=(0.4, 0), la=(10, 15), ra=(10, 15)))
    mx, my = hx, hy + 105*s; ex, ey = hx + 140*s, hy + 10*s
    pop_card(ctx, 540, 230, 780, 150, T('двумя'), t, '2 ПУТИ К УХУ', hexc('#333333'), size1=70)
    if t > ta:  # air: out of the mouth, around, into the ear
        k = smooth((t - ta)/0.8)
        setc(ctx, BLUE); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_dash([2, 34], -t*120)
        ctx.new_path(); ctx.move_to(mx + 40, my + 20)
        ctx.curve_to(lerp(mx, 1000, k), my + 160*k, lerp(mx, 1010, k), lerp(my, ey - 200, k), lerp(mx + 40, ex + 40, k), lerp(my + 20, ey, k)); ctx.stroke()
        ctx.set_dash([])
        label(ctx, 860, 560, 'ВОЗДУХ', BLUE, ta, t, 56)
    if t > tb:  # bones: straight through the head
        k = smooth((t - tb)/0.5)
        g = cairo.RadialGradient(hx, hy + 40, 0, hx, hy + 40, 220*s); g.add_color_stop_rgba(0, 0.91, 0.51, 0.23, 0.35*k); g.add_color_stop_rgba(1, 0.91, 0.51, 0.23, 0)
        ctx.set_source(g); circle(ctx, hx, hy + 40, 220*s); ctx.fill()
        for j in range(4):
            u = ((t*1.5 + j/4) % 1.0)
            setc(ctx, ORANGE[:3] + (k*(1 - u*0.5),)); circle(ctx, lerp(mx + 20, ex - 20, u), lerp(my - 20, ey + 10, u) - 30*math.sin(math.pi*u), 16); ctx.fill()
        label(ctx, 220, 560, 'КОСТИ', ORANGE, tb, t, 56)

# --- S3: bones add low notes -> deeper voice in your head
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]; tl = T('низкие'); tg = T('глубже')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#3B2F3F', '#2A2230')
    # equalizer: low bars grow
    bx0 = 150; n = 10; kk = smooth((t - tl)/0.6)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, 100, 380, 880, 420, 40); ctx.fill()
    for i in range(n):
        base = 70 + 40*abs(noise1(t*3, i))
        boost = (1 - i/n)**1.5*260*kk
        hgt = base + boost
        setc(ctx, ORANGE if i < 4 else BLUE); rrect(ctx, bx0 + i*80, 760 - hgt, 56, hgt, 16); ctx.fill()
    mtext(ctx, 'НИЗКИЕ', 300, 850, 40, ORANGE); mtext(ctx, 'ВЫСОКИЕ', 780, 850, 40, BLUE)
    happy = t > tg
    person(ctx, 540, 2050, 1.05, HERO, dict(legs=False, smile=0.7 if happy else 0, mouth=talking(t), look=(0, -0.4), brow=-0.3 if happy else 0,
                                            la=(20, 30), ra=(20, 30)))
    if happy:
        hx, hy = head_w(540, 2050, 1.05)
        rings(ctx, hx, hy + 30, t, ORANGE, 220, 3, 10, 0.7, 0.7)
    pop_card(ctx, 540, 220, 860, 200, tg, t, 'В ГОЛОВЕ:', hexc('#333333'), 'ГЛУБЖЕ И СОЛИДНЕЕ', ORANGE, size1=58, size2=64)

# --- S4: the microphone hears only air
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]; to = T('только'); tp = T('поэтому'); tc = T('чужой')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    room(ctx, '#2F3A4F', '#232B3B')
    mic(ctx, 260, 820, 1.2)
    # blue waves go in, orange bounce off
    for j in range(3):
        u = ((t*0.7 + j/3) % 1.0)
        wave(ctx, lerp(900, 420, u), lerp(900, 420, u) + 140, 640 + j*0, 24, 45, BLUE, 10, t*10, 1 - 0.3*u)
    for j in range(2):
        u = ((t*0.7 + j/2) % 1.0)
        bx = 900 - 380*min(u, 0.5)*2 if u < 0.5 else 520 + 380*(u - 0.5)*2
        wave(ctx, bx, bx + 160, 900, 60, 110, ORANGE, 14, t*6, 0.9)
    xmark(ctx, 540, 900, 0.8, popin(t, t0 + 0.6))
    label(ctx, 760, 470, 'ТОЛЬКО ВОЗДУХ', BLUE, to, t, 50)
    if t > tp:
        k = popin(t, tp)
        ctx.save(); ctx.translate(540, 1240); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -400, -150, 800, 300, 40); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -410, -160, 800, 300, 40); ctx.fill()
        mtext(ctx, 'В ГОЛОВЕ', -200, -95, 40, ORANGE); mtext(ctx, 'НА ЗАПИСИ', 200, -95, 40, BLUE)
        wave(ctx, -370, -40, 20, 70, 120, ORANGE, 16, t*5, env=False)
        wave(ctx, 40, 370, 20, 26, 28, BLUE, 7, t*14, env=False)
        ctx.restore()
    pop_card(ctx, 540, 220, 820, 160, tc, t, 'ТОНЬШЕ И ЧУЖОЙ', RED, size1=70)

# --- S5: plug your ears
def s5(ctx, t):
    t0, t1 = SC[4], SC[5]; tz = T('заткни'); tv = T('отрезан'); tk = T('кости', 2); tg = T('гудит')
    shake = 6 if t > tg else 1
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, shake)
    room(ctx)
    plug = t > tz
    s = 1.3; x, y = 540, 2000
    pose = dict(legs=False, mouth=talking(t), look=(0, 0), brow=0.3)
    if plug: pose.update(la=(120, 105), ra=(120, 105), blink=t > tk)
    else: pose.update(la=(10, 15), ra=(10, 15))
    person(ctx, x, y, s, HERO, pose)
    hx, hy = head_w(x, y, s)
    if plug:
        for sd in (-1, 1):
            setc(ctx, SKIN2); circle(ctx, hx + sd*128*s, hy + 8*s, 30*s); ctx.fill()
            setc(ctx, SKIN); circle(ctx, hx + sd*136*s, hy + 2*s, 24*s); ctx.fill()
    # outside air waves blocked
    if t > tv:
        for sd in (-1, 1):
            wave(ctx, hx + sd*430 - 70, hx + sd*430 + 70, hy - 20, 30, 50, BLUE, 10, t*10)
            xmark(ctx, hx + sd*330, hy - 20, 0.5, popin(t, tv + 0.1))
    if t > tk:
        rings(ctx, hx, hy + 40, t, ORANGE, 200, 4, 12, 1.4, 0.9)
    pop_card(ctx, 540, 220, 760, 160, t0 + 0.05, t, 'ПРОВЕРЬ!', hexc('#333333'), size1=76)
    burst(ctx, 800, 560, 0.85, tg, t, 'ГУ-У-У', ORANGE, dur=1.2, size=80)

# --- S6: twist — 2013, USA, 80 people
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]; ty = T('2013'); tn = T('80'); to = T('оценить')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#2F2A45', '#211D33')
    burst(ctx, 540, 620, 1.1, t0 + 0.15, t, 'ПОВОРОТ!', RED, dur=1.2, size=70)
    pop_card(ctx, 540, 260, 640, 160, ty, t, '2013 · США', hexc('#333333'), size1=78)
    if t < tn + 0.3:
        k = 1 - smooth((t - tn)/0.3)
        ctx.save(); ctx.translate(540, 1950); ctx.scale(k, k); ctx.translate(-540, -1950)
        hands = person(ctx, 540, 1950, 1.05, SCI, dict(legs=False, look=(0, -0.3), smile=0.4, la=(10, 15), ra=(40, 120)))
        hx, hy = hands[1]; cx, cy = 540 + 1.05*hx, 1950 + 1.05*(hy - 260)
        setc(ctx, hexc('#8A6C55')); rrect(ctx, cx - 70, cy - 190, 140, 190, 14); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, cx - 55, cy - 170, 110, 155, 8); ctx.fill()
        for j in range(4): setc(ctx, GREY); rrect(ctx, cx - 40, cy - 150 + j*34, 80, 12, 6); ctx.fill()
        ctx.restore()
    if t > tn:
        cols = [hexc('#D9483B'), hexc('#4FA36B'), hexc('#5FA8D3'), hexc('#E8833A'), hexc('#B5654A')]
        for i in range(80):
            r, c = divmod(i, 10)
            k = popin(t, tn + i*0.008)
            if k <= 0: continue
            cx, cy = 135 + c*90, 560 + r*95
            ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
            setc(ctx, cols[(i*7) % 5]); rrect(ctx, -30, 10, 60, 40, 18); ctx.fill()
            setc(ctx, SKIN); circle(ctx, 0, -10, 24); ctx.fill()
            setc(ctx, HAIR); ctx.new_path(); ctx.arc(0, -14, 25, math.pi, 2*math.pi); ctx.fill()
            ctx.restore()
        label(ctx, 540, 1380, '80 ЧЕЛОВЕК', hexc('#333333'), tn + 0.2, t, 56)
    if t > to:
        stars(ctx, 540, 455, 36, 3, popin(t, to))

# --- S7: own voice hidden among the recordings, rated higher
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]; tsb = T('собственные'); tb = T('большинство'); to = T('оценки'); tw = T('выше')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    room(ctx, '#3B3350', '#2A2438')
    shrug = tb < t < to
    person(ctx, 540, 2050, 1.0, HERO, dict(legs=False, look=(0, -0.6), brow=0.8 if shrug else 0, smile=0.6 if t > to else 0,
                                           mouth=0.3 if shrug else 0, la=(60, 60) if shrug else (10, 15), ra=(60, 60) if shrug else (10, 15)))
    headphones(ctx, 540, 2050, 1.0)
    xs = (200, 540, 880)
    for i, xx in enumerate(xs):
        mine = (i == 1)
        rec_card(ctx, xx, 640, 0.95, t, ORANGE if mine else BLUE, popin(t, t0 + 0.1 + i*0.15))
        if mine and t > tsb:  # secret tag
            label(ctx, xx, 470, 'ЭТО ТЫ', RED, tsb, t, 46)
        if t > to:
            stars(ctx, xx, 810, 24, 5 if mine else 3, popin(t, to + 0.1*i))
    if shrug:
        k = popin(t, tb)
        ctx.save(); ctx.translate(800, 1000); ctx.scale(k, k); mtext(ctx, '?', 0, 50, 150, YELLOW); ctx.restore()
    pop_card(ctx, 540, 220, 820, 160, tw, t, 'СЕБЕ — ВЫШЕ!', GREEN, size1=74)

# --- S8: you love your voice — you just don't know it's yours
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]; tz = T('знаешь')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#45303F', '#2E2030')
    hb = 1 + 0.06*math.sin(t*9)
    if popin(t, t0 + 0.05) > 0: heart(ctx, 540, 760, 2.6*hb*popin(t, t0 + 0.05))
    if t > t0 + 0.2: wave(ctx, 380, 700, 720, 40, 60, WHITE, 12, t*8)
    person(ctx, 540, 2080, 1.0, HERO, dict(legs=False, smile=0.8, look=(0, -0.5), la=(10, 15), ra=(10, 15)))
    pop_card(ctx, 540, 230, 900, 200, t0 + 0.1, t, 'ТЫ ЛЮБИШЬ', hexc('#333333'), 'СВОЙ ГОЛОС', RED, size1=66, size2=72)
    if t > tz: label(ctx, 540, 1080, 'ПРОСТО НЕ ЗНАЕШЬ ЭТОГО', hexc('#333333'), tz, t, 44)

# --- S9: question
def s9(ctx, t):
    t0 = SC[8]; tq = T('пиши')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(DUR - t0))), 540, 960, t, 1)
    room(ctx)
    hands = person(ctx, 540, 1900, 1.1, HERO, dict(legs=False, look=(0.3, -0.3), smile=0.7, la=(10, 20), ra=(40, 120)))
    hx, hy = hands[1]; phone(ctx, 540 + 1.1*hx + 30, 1900 + 1.1*(hy - 260) - 120, 0.85, t)
    pop_card(ctx, 540, 240, 900, 210, t0 + 0.05, t, 'А ТЕБЕ НРАВИТСЯ', RED, 'ТВОЙ ГОЛОС?', hexc('#333333'), size1=64, size2=70)
    if t > tq:
        k = popin(t, tq)
        ctx.save(); ctx.translate(300, 620); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -150, -90, 300, 160, 40); ctx.fill()
        ctx.move_to(70, 60); ctx.line_to(110, 130); ctx.line_to(10, 60); ctx.close_path(); ctx.fill()
        for dx in (-70, 0, 70): setc(ctx, RED); circle(ctx, dx, -10, 18); ctx.fill()
        ctx.restore()

SC = [0.0, T('когда') - 0.1, T('кости', 1) - 0.1, T('микрофон') - 0.15, T('проверь') - 0.1, PREV('теперь') - 0.1,
      T('тайком') - 0.1, T('так') - 0.1, PREV('тебе') - 0.1]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
CUTS = [b for (a, b, f) in SCENES[:-1]]
