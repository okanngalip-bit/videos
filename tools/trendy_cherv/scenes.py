
# ================= «Почему песня застревает в голове» — scenes =================
KEYS = {'ВЫКЛЮЧАЕТСЯ?', 'УШНОЙ', 'ЧЕРВЬ.', 'НЕМЦЫ.', 'ДЕВЯНОСТА', 'ВОСЬМИ', 'ПРОЦЕНТОВ', 'КУСОЧЕК', 'ПЯТНАДЦАТЬ-ТРИДЦАТЬ,',
        'ПРИПЕВ,', 'КРУГУ.', 'ПОВОРОТ.', '2015', 'РЕДИНГА', 'ЖВАЧКУ.', 'РЕЖЕ.', 'ВНУТРЕННИМ', 'ГОЛОСОМ,', 'СБИВАЕТ.',
        'ХУЖЕ.', 'ЖУЙ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
GUM = hexc('#F28DB2'); GUM2 = hexc('#D96A95'); WORM = hexc('#9BCB5A'); WORM2 = hexc('#7AAE3E')
HERO = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#E8833A'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
FLOOR_Y = 1380

def check(ctx, x, y, s, k, col=GREEN):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); circle(ctx, 0, 0, 80); ctx.fill()
    setc(ctx, WHITE); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-38, 2); ctx.line_to(-10, 32); ctx.line_to(40, -28); ctx.stroke()
    ctx.restore()

def xcross(ctx, x, y, s, k, col=RED):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-50, -50); ctx.line_to(50, 50); ctx.stroke(); ctx.move_to(50, -50); ctx.line_to(-50, 50); ctx.stroke()
    ctx.restore()


def head_c(x, y, s):  # head centre of person() with feet at (x,y)
    return x, y - 680*s

def worm(ctx, x, y, s, t, a=1.0, phones=True, happy=True):
    """cute green worm, head at the right end, wiggling"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    n = 7
    for i in range(n - 1, -1, -1):
        px = -i*38; py = 18*math.sin(t*7 - i*0.9)
        setc(ctx, (WORM if i % 2 == 0 else WORM2)[:3] + (a,)); circle(ctx, px, py, 34 + (6 if i == 0 else 0)); ctx.fill()
    hy = 18*math.sin(t*7)
    for ex in (-14, 16):
        setc(ctx, WHITE[:3] + (a,)); ellipse(ctx, ex, hy - 8, 13, 15); ctx.fill()
        setc(ctx, hexc('#141414')[:3] + (a,)); circle(ctx, ex + 3, hy - 6, 5); ctx.fill()
    setc(ctx, hexc('#3A5A1A')[:3] + (a,)); ctx.set_line_width(5); ctx.new_path()
    if happy: ctx.arc(2, hy + 12, 12, 0.15*math.pi, 0.85*math.pi)
    else: ctx.move_to(-8, hy + 18); ctx.line_to(12, hy + 18)
    ctx.stroke()
    if phones:
        setc(ctx, hexc('#2F3A4F')[:3] + (a,)); ctx.set_line_width(9); ctx.new_path(); ctx.arc(0, hy - 6, 44, math.pi*1.05, math.pi*1.95); ctx.stroke()
        setc(ctx, RED[:3] + (a,)); rrect(ctx, -52, hy - 20, 18, 34, 8); ctx.fill(); rrect(ctx, 34, hy - 20, 18, 34, 8); ctx.fill()
    ctx.restore()

def orbit_notes(ctx, cx, cy, r, t, n=5, a=1.0, speed=2.2, s=0.6):
    for i in range(n):
        ang = t*speed + i*2*math.pi/n
        col = (YELLOW, ORANGE, GUM, BLUE, GREEN)[i % 5]
        note(ctx, cx + math.cos(ang)*r, cy + math.sin(ang)*r*0.45, s, col, a)

def loop_arrow(ctx, cx, cy, r, t, col=YELLOW, w=16, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a0 = t*3
    ctx.new_path(); ctx.arc(cx, cy, r, a0, a0 + 1.6*math.pi); ctx.stroke()
    ae = a0 + 1.6*math.pi; tx, ty = cx + math.cos(ae)*r, cy + math.sin(ae)*r
    dx, dy = -math.sin(ae), math.cos(ae)
    ctx.move_to(tx + dx*w*1.6, ty + dy*w*1.6); ctx.line_to(tx + math.cos(ae)*w*1.6, ty + math.sin(ae)*w*1.6)
    ctx.line_to(tx - math.cos(ae)*w*1.6, ty - math.sin(ae)*w*1.6); ctx.close_path(); ctx.fill()

def gum_pack(ctx, x, y, s, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(-0.12)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -150 + 10, -80 + 14, 300, 160, 24); ctx.fill()
    setc(ctx, GUM); rrect(ctx, -150, -80, 300, 160, 24); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -150, -24, 300, 48, 4); ctx.fill()
    for i in range(3):
        setc(ctx, GUM2); rrect(ctx, -110 + i*80, -12, 60, 24, 10); ctx.fill()
    ctx.restore()

def chewing(t, t0, speed=11):
    return 0.25 + 0.55*abs(math.sin((t - t0)*speed)) if t >= t0 else 0.0

def head_person(ctx, x, y, s, outfit, t, pose=None):
    return person(ctx, x, y, s, outfit, pose)

def gum_bubble(ctx, x, y, r, a=1.0):
    if r <= 2: return
    setc(ctx, GUM[:3] + (a,)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5*a)); circle(ctx, x - r*0.35, y - r*0.35, r*0.2); ctx.fill()

# ---------- s1: hook — the song won't stop ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.012*t, 540, 960, t)
    room(ctx)
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, FLOOR_Y, 2900, 1200); ctx.fill()
    s = 0.78; x = 540
    hx, hy = head_c(x, FLOOR_Y, s)
    annoyed = t > T('выключается?') - 0.2
    pose = dict(la=(150, 40), ra=(150, 40), brow=0.8, mouth=0.3, look=(0, -0.6), sweat=True) if annoyed else dict(smile=0.4, look=(0.8, -0.3))
    person(ctx, x, FLOOR_Y, s, HERO, pose)
    orbit_notes(ctx, hx, hy - 250, 250, t, n=6, a=1.0, speed=2.6 if annoyed else 1.6, s=0.7)
    pop_card(ctx, 540, 260, 560, 150, T('третий') - 0.1, t, '3-Й ЧАС', RED, size1=92)
    if t > T('ушной') - 0.25:
        k = smooth((t - T('ушной') + 0.25)/0.45)
        worm(ctx, hx + 130 + 290*k, hy - 30 - 140*k, 0.6 + 0.6*k, t)
    if t > T('немцы.') - 0.1:
        label(ctx, 540, 450, 'OHRWURM = УШНОЙ ЧЕРВЬ', hexc('#2E4A6B'), T('немцы.') - 0.1, t, 50)

# ---------- s2: almost everyone ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    outfits = [HERO, HERO2, SCI, dict(top=GREEN, pants=hexc('#2E3445'), shoes=hexc('#151515')),
               dict(top=RED, pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))]
    lit = int(clamp((t - T('девяноста') + 0.2)/1.0)*49 + 0.5) if t > T('девяноста') - 0.2 else 0
    for r in range(5):
        for c in range(10):
            i = r*10 + c
            x = 90 + c*100; y = 640 + r*165
            on = i < lit
            setc(ctx, (WHITE if on else GREY)[:3] + (0.18 if not on else 0.28,)); circle(ctx, x, y + 40, 46); ctx.fill()
            setc(ctx, SKIN if on else hexc('#7A706A')); circle(ctx, x, y, 34); ctx.fill()
            setc(ctx, hexc('#2A1A12')); ctx.new_path(); ctx.arc(x, y - 6, 36, math.pi, 2*math.pi); ctx.fill()
            setc(ctx, outfits[i % 5]['top'] if on else hexc('#5A5560')); rrect(ctx, x - 36, y + 34, 72, 56, 20); ctx.fill()
            if on:
                note(ctx, x + 30, y - 36 - 6*math.sin(t*6 + i), 0.32, YELLOW)
    pop_card(ctx, 540, 330, 640, 230, T('девяноста') - 0.15, t, 'ДО 98%', RED, 'ЛЮДЕЙ', hexc('#2E4A6B'), size1=120, size2=60)
    if t < T('девяноста') - 0.15:
        label(ctx, 540, 330, 'ПОЧТИ У ВСЕХ', hexc('#2E4A6B'), t0 + 0.05, t, 66)

# ---------- s3: brain loops a 15–30 s piece ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    brain(ctx, 540, 520, 1.25, t)
    # song strip (whole song)
    y = 900; x0, x1 = 90, 990
    setc(ctx, hexc('#1B2230')); rrect(ctx, x0 - 10, y - 70, x1 - x0 + 20, 140, 26); ctx.fill()
    rnd = random.Random(3)
    for i in range(60):
        xx = x0 + 10 + i*14.8; hh = 18 + 44*abs(math.sin(i*0.7)) * rnd.uniform(0.6, 1.0)
        inpiece = 430 <= xx <= 640 and t > T('кусочек') - 0.1
        setc(ctx, YELLOW if inpiece else GREY); rrect(ctx, xx, y - hh, 8, hh*2, 4); ctx.fill()
    label(ctx, 540, 760, 'ВСЯ ПЕСНЯ', GREY, t0 + 0.05, t, 40) if t < T('кусочек') - 0.1 else None
    if t > T('кусочек') - 0.1:
        k = popin(t, T('кусочек') - 0.1)
        setc(ctx, YELLOW[:3] + (0.9,)); ctx.set_line_width(10); rrect(ctx, 420, y - 82, 230, 164, 22); ctx.stroke()
    if t > T('пятнадцать-тридцать,') - 0.1:
        label(ctx, 535, 1050, '15–30 СЕКУНД', RED, T('пятнадцать-тридцать,') - 0.1, t, 54)
    if t > T('припев,') - 0.1:
        label(ctx, 535, 1170, 'ПРИПЕВ', hexc('#2E4A6B'), T('припев,') - 0.1, t, 54)
    if t > T('крутит') - 0.15:
        a = smooth((t - T('крутит') + 0.15)/0.3)
        loop_arrow(ctx, 540, 1320, 90, t, YELLOW, 18, a)
        note(ctx, 540 + math.cos(t*3 + 2)*90, 1320 + math.sin(t*3 + 2)*90 + 30, 0.5, WHITE, a)

# ---------- s4: what triggers it ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    worm(ctx, 600, 470, 2.0, t)
    items = [('настроение,', 'НАСТРОЕНИЕ', 230), ('воспоминания,', 'ВОСПОМИНАНИЕ', 540), ('одно', 'СЛОВО', 850)]
    for w, txt, x in items:
        if t < T(w) - 0.12: continue
        k = popin(t, T(w) - 0.12)
        ctx.save(); ctx.translate(x, 900); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 12, 120); ctx.fill()
        setc(ctx, WHITE); circle(ctx, 0, 0, 120); ctx.fill()
        if txt == 'НАСТРОЕНИЕ':
            setc(ctx, YELLOW); circle(ctx, 0, 0, 70); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, -24, -14, 9); ctx.fill(); circle(ctx, 24, -14, 9); ctx.fill()
            setc(ctx, hexc('#5a1a1a')); ctx.move_to(-34, 14); ctx.curve_to(-15, 46, 15, 46, 34, 14); ctx.close_path(); ctx.fill()
        elif txt == 'ВОСПОМИНАНИЕ':
            ctx.rotate(-0.1)
            setc(ctx, hexc('#E9E2D0')); rrect(ctx, -70, -60, 140, 120, 8); ctx.fill()
            setc(ctx, BLUE); rrect(ctx, -58, -48, 116, 80, 4); ctx.fill()
            setc(ctx, GREEN); ctx.move_to(-58, 32); ctx.line_to(-20, -10); ctx.line_to(20, 32); ctx.close_path(); ctx.fill()
            setc(ctx, YELLOW); circle(ctx, 30, -24, 14); ctx.fill()
        else:
            setc(ctx, hexc('#2E4A6B')); rrect(ctx, -75, -50, 150, 90, 26); ctx.fill()
            ctx.move_to(-30, 38); ctx.line_to(-50, 70); ctx.line_to(0, 38); ctx.close_path(); ctx.fill()
            mtext(ctx, '«ЛЯ»', 0, 12, 40, WHITE)
        ctx.restore()
        if t > T(w) + 0.1:
            label(ctx, x, 1090, txt, hexc('#2E4A6B'), T(w) + 0.05, t, 34)
    label(ctx, 540, 230, 'ЗАПУСКАЕТ ЧТО УГОДНО', RED, t0 + 0.05, t, 52)

# ---------- s5: plot twist — 2015, Reading, gum ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    burst(ctx, 540, 360, 1.25, t0 + 0.05, t, 'ПОВОРОТ!', YELLOW, dur=T('2015') - t0 - 0.1, size=80)
    if t > T('2015') - 0.15:
        pop_card(ctx, 540, 260, 520, 170, T('2015') - 0.15, t, '2015', RED, size1=110)
    if t > T('англии,') - 0.1:
        # tiny building of the university
        k = popin(t, T('англии,') - 0.1)
        ctx.save(); ctx.translate(540, 720); ctx.scale(k, k)
        setc(ctx, hexc('#B5654A')); rrect(ctx, -260, -120, 520, 240, 10); ctx.fill()
        setc(ctx, hexc('#8A4A35')); ctx.move_to(-290, -120); ctx.line_to(0, -230); ctx.line_to(290, -120); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#1E2A4A'))
        for i in range(5):
            rrect(ctx, -220 + i*92, -80, 54, 80, 6); ctx.fill()
        setc(ctx, hexc('#6B4429')); rrect(ctx, -40, 30, 80, 90, 6); ctx.fill()
        ctx.restore()
        label(ctx, 540, 930, 'УНИВЕРСИТЕТ РЕДИНГА, АНГЛИЯ', hexc('#2E4A6B'), T('англии,') - 0.1, t, 38)
    if t > T('жвачку.') - 0.15:
        gum_pack(ctx, 540, 1170, 1.1, popin(t, T('жвачку.') - 0.15))
    elif t > T('проверили') - 0.1:
        label(ctx, 540, 1170, '?', RED, T('проверили') - 0.1, t, 90)

# ---------- s6: the experiment — chewers recall songs less ----------
def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    setc(ctx, hexc('#1B1724')); ctx.rectangle(537, 380, 6, 1050); ctx.fill()
    s = 0.6; fy = 1360
    m = chewing(t, t0)
    person(ctx, 270, fy, s, HERO, dict(mouth=m, look=(0.3, -0.3), la=(25, 15), ra=(25, 15)))
    person(ctx, 810, fy, s, HERO2, dict(mouth=0.1, look=(-0.3, -0.5), brow=0.6, la=(150, 40), ra=(150, 40)))
    lx, ly = head_c(270, fy, s); rx, ry = head_c(810, fy, s)
    gum_bubble(ctx, lx + 70, ly + 60, 18 + 10*abs(math.sin((t - t0)*2)))
    label(ctx, 270, 470, 'ЖУЁТ', GREEN, t0 + 0.1, t, 52)
    label(ctx, 810, 470, 'НЕ ЖУЁТ', RED, t0 + 0.25, t, 52)
    if t > T('хиты,') - 0.2:
        a = smooth((t - T('хиты,') + 0.2)/0.3)
        orbit_notes(ctx, rx, ry - 40, 200, t, n=6, a=a, speed=2.6, s=0.55)
        orbit_notes(ctx, lx, ly - 40, 200, t, n=6 if t < T('реже.') - 0.1 else 2, a=a, speed=1.6, s=0.55)
    if t > T('реже.') - 0.1:
        check(ctx, 270, 640, 0.8, popin(t, T('реже.') - 0.1))
        label(ctx, 540, 260, 'ЖВАЧКА = РЕЖЕ', hexc('#2E4A6B'), T('реже.') - 0.1, t, 60)

# ---------- s7: inner voice sings along, jaw jams it ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    s = 0.95; fy = 1430
    chew_on = t > T('жующая') - 0.1
    hx, hy = head_c(540, fy, s)
    person(ctx, 540, fy, s, HERO, dict(mouth=chewing(t, T('жующая') - 0.1) if chew_on else 0.0, look=(0, -0.5),
                                          smile=0.0 if chew_on else 0.0, la=(20, 15), ra=(20, 15)))
    # thought cloud with the tiny inner singer
    cx, cy = 540, 300
    if t > T('подпеваем') - 0.4:
        k = popin(t, T('подпеваем') - 0.4)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(0.85*k, 0.85*k)
        setc(ctx, (0, 0, 0, 0.25))
        for dx, dy, rr in ((-150, 10, 120), (0, -40, 150), (150, 10, 120), (0, 60, 130)):
            circle(ctx, dx + 8, dy + 12, rr); ctx.fill()
        setc(ctx, WHITE)
        for dx, dy, rr in ((-150, 10, 120), (0, -40, 150), (150, 10, 120), (0, 60, 130)):
            circle(ctx, dx, dy, rr); ctx.fill()
        circle(ctx, 0, 225, 26); ctx.fill()
        # inner mini-me singing
        jam = smooth((t - T('сбивает.') + 0.1)/0.3) if t > T('сбивает.') - 0.1 else 0.0
        person(ctx, -40, 130, 0.27, HERO, dict(mouth=0.0 if jam else 0.6 + 0.4*math.sin(t*10), smile=0.0,
                                                   look=(0.5, -0.4), brow=0.7*jam, sweat=jam > 0.5))
        for i in range(3):
            ph = (t*0.9 + i/3) % 1.0
            xx = 30 + ph*160; yy = -20 - ph*80 + 15*math.sin(t*5 + i)
            if jam > 0:
                xx += 18*math.sin(t*40 + i)*jam
            note(ctx, xx, yy, 0.45, (YELLOW, ORANGE, GUM)[i], (1 - ph)*(1 - 0.7*jam))
        if jam > 0:
            xcross(ctx, 90, -40, 0.9, jam)
        ctx.restore()
    if t > T('внутренним') - 0.1:
        label(ctx, 540, 590, 'ВНУТРЕННИЙ ГОЛОС', hexc('#2E4A6B'), T('внутренним') - 0.1, t, 48)
    if chew_on:
        # jaw motion lines around the mouth
        a = 0.6 + 0.4*math.sin(t*22)
        my = hy + 70*s
        setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sd in (-1, 1):
            ctx.move_to(hx + sd*165, my - 30); ctx.line_to(hx + sd*205, my - 40); ctx.stroke()
            ctx.move_to(hx + sd*168, my + 10); ctx.line_to(hx + sd*212, my + 12); ctx.stroke()
        gum_bubble(ctx, hx + 100, my + 30, 0)

# ---------- s8: tapping a finger worked worse ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    label(ctx, 540, 260, 'ЧТО ГЛУШИТ ПЕСНЮ?', hexc('#2E4A6B'), t0 + 0.05, t, 54)
    # row 1: finger tap
    for row, (y, lbl, val, col, tw) in enumerate(((620, 'ПАЛЕЦ В ТАКТ', 0.35, ORANGE, T('стучать') - 0.1),
                                                   (960, 'ЖВАЧКА', 0.85, GREEN, T('помогало') - 0.1))):
        if t < tw: continue
        k = popin(t, tw)
        ctx.save(); ctx.translate(200, y); ctx.scale(k, k)
        setc(ctx, WHITE); circle(ctx, 0, 0, 110); ctx.fill()
        if row == 0:
            tap = abs(math.sin(t*7))
            setc(ctx, hexc('#6B4429')); rrect(ctx, -80, 50, 160, 22, 8); ctx.fill()
            setc(ctx, SKIN); rrect(ctx, -60, -20, 90, 60, 26); ctx.fill()
            ctx.save(); ctx.translate(20, -10); ctx.rotate(-0.4 + 0.4*tap)
            rrect(ctx, 0, -14, 70, 28, 14); ctx.fill(); ctx.restore()
        else:
            gum_pack(ctx, 0, 0, 0.55)
        ctx.restore()
        mtext(ctx, lbl, 360, y - 50, 44, WHITE, center=False)
        grow = smooth((t - tw - 0.2)/0.6)
        setc(ctx, (1, 1, 1, 0.15)); rrect(ctx, 360, y - 10, 600, 60, 30); ctx.fill()
        setc(ctx, col); rrect(ctx, 360, y - 10, max(60, 600*val*grow), 60, 30); ctx.fill()
    if t > T('хуже.') - 0.1:
        label(ctx, 640, 760, 'ХУЖЕ', RED, T('хуже.') - 0.1, t, 52)
        check(ctx, 880, 1180, 0.8, popin(t, T('хуже.') + 0.05))

# ---------- s9: so — chew ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    room(ctx)
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, FLOOR_Y, 2900, 1200); ctx.fill()
    s = 0.78
    chew = t > T('жуй.') - 0.15
    person(ctx, 540, FLOOR_Y, s, HERO, dict(mouth=chewing(t, T('жуй.') - 0.15) if chew else 0.3, smile=0.0,
                                             look=(0.6, -0.3), brow=0.0 if chew else 0.6, la=(25, 15), ra=(25, 15)))
    hx, hy = head_c(540, FLOOR_Y, s)
    if not chew:
        orbit_notes(ctx, hx, hy - 200, 240, t, n=6, s=0.7)
    else:
        d = t - T('жуй.') + 0.15
        gum_bubble(ctx, hx, hy + 140*s + 20, min(110, 20 + 160*d))
        # the worm crawls away, notes fade
        k = smooth(d/1.0)
        worm(ctx, hx + 330 + 300*k, hy - 120 + 40*k, 1.0, t, a=1 - smooth((d - 0.9)/0.4), happy=False)
        orbit_notes(ctx, hx, hy - 200, 240 + 200*k, t, n=6, a=1 - k, s=0.7)
    if chew:
        burst(ctx, 540, 330, 1.05, T('жуй.') - 0.15, t, 'ЖУЙ!', GUM, dur=5, size=110)
    else:
        label(ctx, 540, 330, 'ЗАСТРЯЛА ПЕСНЯ?', hexc('#2E4A6B'), t0 + 0.05, t, 56)

# ---------- s10: CTA ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    worm(ctx, 700, 700, 2.6, t)
    orbit_notes(ctx, 540, 640, 330, t, n=5, s=0.7)
    label(ctx, 540, 300, 'А У ТЕБЯ КАКАЯ?', RED, t0 + 0.05, t, 66)
    for j, (txt, xx, yy, col) in enumerate((('ПИШИ', 300, 1050, hexc('#2E4A6B')), ('В КОММЕНТАХ', 700, 1180, hexc('#2E4A6B')))):
        if t > T('пиши') - 0.2 + 0.15*j:
            label(ctx, xx, yy, txt, col, T('пиши') - 0.2 + 0.15*j, t, 48)

SC = [0.0, T('он') - 0.12, T('мозг') - 0.12, T('запустить') - 0.12, T('теперь') - 0.2, T('людям') - 0.12,
      T('почему?') - 0.12, T('даже') - 0.12, T('так', 1) - 0.12, T('какая') - 0.15]
