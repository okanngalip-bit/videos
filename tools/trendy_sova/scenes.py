# ================= «Как сова поворачивает голову» — scenes =================
KEYS = {'270', 'ГРАДУСОВ.', 'СОСУДЫ', 'ХОТЬ', 'ЧТО.', 'КАК?', 'ЗАЧЕМ?', 'ШАРИКИ,', 'ТРУБКИ,', 'ЧЕРЕПЕ.', 'ГОЛОВОЙ.',
        '2013', 'ДЖОНСА', 'ХОПКИНСА', 'ДЮЖИНУ', 'СЕКРЕТЫ.', 'ЧЕТЫРНАДЦАТЬ', 'СЕМЬ.', 'АРТЕРИЯ', 'ДЕСЯТЬ', 'ШИРЕ',
        'ГНУТЬСЯ,', 'БАКИ', 'КРОВЬЮ.', 'МОЗГ', 'СТРАХОВКОЙ.', 'КОММЕНТАРИЯХ.'}
OWL = hexc('#9A7352'); OWL2 = hexc('#7A563A'); OWL3 = hexc('#5E412B'); BELLY = hexc('#E3CFA8'); DISC = hexc('#EADBC0')
BEAK = hexc('#E8A23C'); IRIS = hexc('#F4BE3C'); BLOOD = hexc('#D9483B'); BLOOD2 = hexc('#A8352B')
NIGHT1 = hexc('#2B2E55'); NIGHT2 = hexc('#4A3B5E'); TRUNK = hexc('#3A2C33'); LEAF = hexc('#2F4A3F')

def popin(t, t0): return max(1e-3, back_out((t - t0)/0.3)) if t >= t0 else 0.0
def lerpc(a, b, u): u = clamp(u); return tuple(a[i] + (b[i] - a[i])*u for i in range(3)) + (1,)

def forest(ctx, t, branch_y=1420):
    flat_bg(ctx, NIGHT1, NIGHT2)
    setc(ctx, hexc('#F4E6B8')); circle(ctx, 820, 330, 110); ctx.fill()
    setc(ctx, hexc('#F4E6B8', 0.12)); circle(ctx, 820, 330, 170); ctx.fill()
    rnd = random.Random(3)
    for i in range(26):
        x = rnd.uniform(0, 1080); y = rnd.uniform(60, 900); r = rnd.uniform(2, 5)
        setc(ctx, (1, 1, 1, 0.4 + 0.3*math.sin(t*2 + i))); circle(ctx, x, y, r); ctx.fill()
    for x, w, c in ((-40, 150, '#241F33'), (950, 170, '#241F33'), (130, 90, '#302742'), (780, 80, '#302742')):
        setc(ctx, hexc(c)); ctx.rectangle(x, -400, w, 2800); ctx.fill()
    setc(ctx, LEAF)
    for x, y, r in ((40, 120, 220), (1030, 80, 240), (200, 0, 160), (880, -20, 170)):
        circle(ctx, x, y, r); ctx.fill()
    # branch
    setc(ctx, TRUNK); ctx.move_to(-100, branch_y - 20); ctx.curve_to(300, branch_y - 50, 700, branch_y + 10, 1200, branch_y - 40)
    ctx.line_to(1200, branch_y + 30); ctx.curve_to(700, branch_y + 70, 300, branch_y + 20, -100, branch_y + 45); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2026')); ctx.move_to(-100, 2400); ctx.line_to(1200, 2400); ctx.line_to(1200, branch_y + 400); ctx.curve_to(600, branch_y + 330, 300, branch_y + 450, -100, branch_y + 380); ctx.fill()

def owl_eye(ctx, x, y, r, look, blink=0.0):
    setc(ctx, IRIS); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#FFFFFF')); circle(ctx, x, y, r*0.72); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, x + look[0]*r*0.3, y + look[1]*r*0.3, r*0.26); ctx.fill()
    if blink > 0:
        setc(ctx, OWL2); ctx.rectangle(x - r - 2, y - r - 2, 2*r + 4, (2*r + 4)*blink); ctx.fill()

def owl_head(ctx, hx, hy, R, yaw, t, look=(0, 0.1), blink=0.0, tilt=0.0):
    """round owl head, yaw in radians: 0 = facing viewer, pi = back to viewer"""
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt)
    sy, cy = math.sin(yaw), math.cos(yaw)
    # ear tufts (drawn first, behind the head)
    for sd in (-1, 1):
        ex = math.sin(yaw + sd*0.65)*R*0.72; vis = math.cos(yaw + sd*0.65)
        w = 0.55 + 0.45*abs(vis)
        setc(ctx, OWL2 if vis > 0 else OWL3)
        ctx.move_to(ex - 46*w, -R*0.62); ctx.line_to(ex + sd*20*w, -R*1.22); ctx.line_to(ex + 46*w, -R*0.55); ctx.close_path(); ctx.fill()
    setc(ctx, OWL); circle(ctx, 0, 0, R); ctx.fill()
    if cy > -0.3:
        fx = sy*R*0.42; wf = 0.38 + 0.62*max(0.0, cy)
        ctx.save(); ctx.translate(fx, 0); ctx.scale(wf, 1)
        setc(ctx, DISC)
        for sd in (-1, 1): circle(ctx, sd*R*0.4, R*0.02, R*0.46); ctx.fill()
        for sd in (-1, 1):
            if cy > 0.15 or sd*sy < 0 or True:
                owl_eye(ctx, sd*R*0.4, R*0.02, R*0.3, look, blink)
        setc(ctx, BEAK); ctx.move_to(-R*0.12, R*0.22); ctx.line_to(R*0.12, R*0.22); ctx.line_to(0, R*0.5); ctx.close_path(); ctx.fill()
        ctx.restore()
    else:
        # back of the head: feather chevrons
        setc(ctx, OWL2); ctx.set_line_width(R*0.06); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        bx = -sy*R*0.3
        for i in range(3):
            yy = -R*0.35 + i*R*0.3
            ctx.move_to(bx - R*0.25, yy); ctx.line_to(bx, yy + R*0.12); ctx.line_to(bx + R*0.25, yy); ctx.stroke()
    ctx.restore()

def owl(ctx, x, y, s, t, yaw=0.0, look=(0, 0.1), blink=0.0, wing=0.0):
    """flat owl perched with feet at (x,y)"""
    ctx.save(); ctx.translate(x, y + 3*math.sin(t*2)*s); ctx.scale(s, s)
    setc(ctx, OWL2)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd*150, -260); ctx.rotate(sd*(0.12 + 0.5*wing))
        ellipse(ctx, 0, 0, 70, 190); ctx.fill(); ctx.restore()
    setc(ctx, OWL); ellipse(ctx, 0, -250, 175, 240); ctx.fill()
    setc(ctx, BELLY); ellipse(ctx, 0, -210, 115, 175); ctx.fill()
    setc(ctx, OWL2); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r_, yy in enumerate((-300, -230, -160, -90)):
        for xx in ((-40, 40) if r_ % 2 else (-70, 0, 70)):
            ctx.move_to(xx - 18, yy); ctx.line_to(xx, yy + 12); ctx.line_to(xx + 18, yy); ctx.stroke()
    setc(ctx, BEAK)
    for sd in (-1, 1):
        for k in (-1, 0, 1): ellipse(ctx, sd*60 + k*22, -4, 14, 22); ctx.fill()
    owl_head(ctx, 0, -520, 175, yaw, t, look, blink)
    ctx.restore()

def owl_face_icon(ctx, x, y, r, t=0, a=1.0):
    owl_head(ctx, x, y, r, 0.0, t, (0, 0.2))

def human_head(ctx, x, y, r):
    setc(ctx, SKIN); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, HAIR); ctx.move_to(x - r, y - r*0.1); ctx.curve_to(x - r, y - r*1.3, x + r, y - r*1.3, x + r, y - r*0.1); ctx.line_to(x + r*0.7, y - r*0.5); ctx.line_to(x - r*0.7, y - r*0.5); ctx.close_path(); ctx.fill()
    for ex in (-0.38, 0.38):
        setc(ctx, hexc('#FFFFFF')); circle(ctx, x + ex*r, y + r*0.05, r*0.22); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, x + ex*r, y + r*0.08, r*0.08); ctx.fill()

def vertebra(ctx, x, y, w, h, col=BONE):
    setc(ctx, col); rrect(ctx, x - w/2, y - h/2, w, h, h*0.35); ctx.fill()
    setc(ctx, BONE2); rrect(ctx, x - w*0.62, y - h*0.18, w*1.24, h*0.36, h*0.18); ctx.fill()

def tank(ctx, x, y, r, t, fill=1.0):
    k = 1 + 0.05*math.sin(t*5)
    setc(ctx, BLOOD2); circle(ctx, x, y, r*k); ctx.fill()
    setc(ctx, BLOOD); circle(ctx, x - r*0.08, y - r*0.08, r*k*0.86); ctx.fill()
    setc(ctx, (1, 1, 1, 0.45)); ellipse(ctx, x - r*0.35, y - r*0.35, r*0.18, r*0.12); ctx.fill()

def flow_dots(ctx, x0, y0, x1, y1, t, col, n=5, a=1.0, r=14, arc=60):
    for i in range(n):
        u = (t*0.9 + i/n) % 1
        setc(ctx, col[:3] + (a*min(1, 4*u, 4*(1 - u)),))
        circle(ctx, lerp(x0, x1, u) + arc*math.sin(math.pi*u), lerp(y0, y1, u), r); ctx.fill()

def dial(ctx, cx, cy, R, ang, a=1.0):
    """ring with yellow sweep of ang radians, starting at the top, going counter-clockwise"""
    setc(ctx, (1, 1, 1, 0.18*a)); ctx.set_line_width(26); circle(ctx, cx, cy, R); ctx.stroke()
    if ang > 0.01:
        setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
        ctx.arc_negative(cx, cy, R, -math.pi/2, -math.pi/2 - ang); ctx.stroke()
        ex = cx + R*math.cos(-math.pi/2 - ang); ey = cy + R*math.sin(-math.pi/2 - ang)
        circle(ctx, ex, ey, 26); ctx.fill()

def shield(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.25)); ctx.move_to(10, -150); ctx.line_to(140, -100); ctx.curve_to(140, 40, 80, 120, 10, 170); ctx.curve_to(-60, 120, -120, 40, -120, -100); ctx.close_path(); ctx.fill()
    setc(ctx, GREEN); ctx.move_to(0, -160); ctx.line_to(130, -110); ctx.curve_to(130, 30, 70, 110, 0, 160); ctx.curve_to(-70, 110, -130, 30, -130, -110); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-50, 0); ctx.line_to(-12, 40); ctx.line_to(55, -40); ctx.stroke()
    ctx.restore()

# ---------- 1: hook — 270 degrees ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.01*t, 540, 960, t)
    forest(ctx, t)
    u = smooth((t - 1.6)/1.4)
    ang = 1.5*math.pi*u
    owl(ctx, 540, 1430, 1.15, t, yaw=-ang, look=(0, 0.1))
    dial(ctx, 540, 830, 300, ang, smooth((t - 0.2)/0.4))
    deg = int(round(270*u))
    pop_card(ctx, 540, 260, 560, 170, 0.25, t, f'{deg}°', YELLOW, size1=110, bg=hexc('#2F3A4F'))

# ---------- 2: human — risky, owl — fine ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0, 540, 960, t)
    forest(ctx, t, branch_y=1500)
    person(ctx, 290, 1560, 0.95, dict(HERO, top=hexc('#5FA8D3'), zip=hexc('#4A8DB8')), dict(look=(0.6, 0), sweat=True, brow=0.6))
    hx, hy = head_c(290, 1560, 0.95)
    # neck vessels glowing red
    a = smooth((t - T('сосуды') + 0.1)/0.3)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((22, (1, 1, 1, a)), (12, BLOOD[:3] + (a,))):
        setc(ctx, col); ctx.set_line_width(lw)
        for dx in (-30, 30):
            ctx.move_to(hx + dx, hy + 100); ctx.curve_to(hx + dx + 25, hy + 150, hx + dx - 25, hy + 190, hx + dx, hy + 240); ctx.stroke()
    xcross(ctx, 290, 460, 0.9, popin(t, T('порвать') - 0.1))
    label(ctx, 290, 330, 'ЧЕЛОВЕК', RED, t0 + 0.1, t, 50)
    tw = T('сове') - 0.1
    yaw = 1.2*math.sin(max(0, t - tw)*3.0) if t > tw else 0.0
    owl(ctx, 790, 1500, 0.72, t, yaw=yaw)
    label(ctx, 790, 330, 'СОВА', OWL2, tw, t, 50)
    check(ctx, 790, 470, 0.9, popin(t, T('хоть') - 0.1))
    burst(ctx, 540, 800, 0.95, T('как') - 0.1, t, 'КАК?', YELLOW, 1.2, 110)

# ---------- 3: eyes are tubes ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, NIGHT1, NIGHT2)
    if t < T('двигать') - 0.1: pop_card(ctx, 540, 230, 640, 140, t0 + 0.1, t, 'ЗАЧЕМ?', YELLOW, size1=80, bg=hexc('#2F3A4F'))
    tk = T('крутит') - 0.15
    if t < tk:
        # ball vs tube
        kb = popin(t, T('шарики') - 0.15)
        if kb > 0:
            ctx.save(); ctx.translate(290, 620); ctx.scale(kb, kb)
            setc(ctx, WHITE); circle(ctx, 0, 0, 130); ctx.fill()
            setc(ctx, IRIS); circle(ctx, 0, 0, 60); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, 0, 0, 24); ctx.fill()
            ctx.restore()
            label(ctx, 290, 830, 'ШАРИК', GREY, T('шарики') - 0.1, t, 46)
            xcross(ctx, 290, 620, 1.4, popin(t, T('а', 1) - 0.1))
        kt = popin(t, T('трубки') - 0.15)
        if kt > 0:
            ctx.save(); ctx.translate(780, 620); ctx.scale(kt, kt)
            setc(ctx, WHITE); rrect(ctx, -95, -150, 190, 300, 60); ctx.fill()
            setc(ctx, hexc('#E5DCCB')); ellipse(ctx, 0, 140, 95, 26); ctx.fill()
            setc(ctx, IRIS); ellipse(ctx, 0, -150, 95, 30); ctx.fill(); setc(ctx, hexc('#141414')); ellipse(ctx, 0, -150, 36, 12); ctx.fill()
            ctx.restore()
            label(ctx, 780, 830, 'ТРУБКА', YELLOW, T('трубки') - 0.1, t, 46)
        # skull with tube eyes
        kc = popin(t, T('черепе') - 0.3)
        if kc > 0:
            ctx.save(); ctx.translate(540, 1180); ctx.scale(kc, kc)
            setc(ctx, BONE); ellipse(ctx, 0, 0, 330, 270); ctx.fill()
            setc(ctx, BONE2); ellipse(ctx, 0, 60, 230, 150); ctx.fill()
            for sd in (-1, 1):
                ctx.save(); ctx.translate(sd*140, -10); ctx.rotate(sd*0.12)
                setc(ctx, WHITE); rrect(ctx, -80, -110, 160, 230, 50); ctx.fill()
                setc(ctx, IRIS); ellipse(ctx, 0, -110, 80, 26); ctx.fill(); setc(ctx, hexc('#141414')); ellipse(ctx, 0, -110, 30, 10); ctx.fill()
                ctx.restore()
            setc(ctx, BEAK); ctx.move_to(-40, 140); ctx.line_to(40, 140); ctx.line_to(0, 230); ctx.close_path(); ctx.fill()
            ctx.restore()
        if t > T('двигать') - 0.1:
            pop_card(ctx, 540, 230, 860, 140, T('двигать') - 0.1, t, 'ГЛАЗА НЕ ДВИГАЮТСЯ', RED, size1=60)
    else:
        forest(ctx, t)
        yaw = 1.3*math.sin((t - tk)*2.6)
        owl(ctx, 540, 1430, 1.15, t, yaw=yaw)
        pop_card(ctx, 540, 260, 820, 150, tk, t, 'КРУТИТ ГОЛОВОЙ', YELLOW, size1=64, bg=hexc('#2F3A4F'))

# ---------- 4: Johns Hopkins, a dozen owls ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    pop_card(ctx, 540, 270, 900, 220, t0 + 0.1, t, '2013', YELLOW, 'УНИВЕРСИТЕТ ДЖОНСА ХОПКИНСА', WHITE, size1=84, size2=44, bg=hexc('#2F3A4F'))
    person(ctx, 230, 1560, 0.85, SCI, dict(look=(0.7, 0.2), smile=0.5))
    td = T('дюжину') - 0.15
    for i in range(12):
        r, c = divmod(i, 3)
        k = popin(t, td + i*0.06)
        if k > 0:
            ctx.save(); ctx.translate(530 + c*190, 640 + r*200); ctx.scale(k, k)
            owl_head(ctx, 0, 0, 72, 0.0, t, (-0.3, 0.2))
            ctx.restore()
    burst(ctx, 720, 940, 0.8, T('секреты') - 0.1, t, 'СЕКРЕТЫ!', YELLOW, 1.0, 90)

# ---------- 5: 14 vs 7 vertebrae ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    t14 = T('четырнадцать') - 0.35; t7 = T('семь') - 0.25
    # owl neck: 14 vertebrae
    owl_head(ctx, 320, 380, 120, 0.0, t, (0.3, 0.3))
    for i in range(14):
        k = popin(t, t14 + i*0.04)
        if k > 0:
            vertebra(ctx, 320 + 18*math.sin(i*0.5), 560 + i*62, 120*k, 46*k)
    if t > t14 + 0.5:
        label(ctx, 140, 950, '14', YELLOW, t14 + 0.5, t, 80)
    # human neck: 7 vertebrae
    human_head(ctx, 770, 400, 120)
    for i in range(7):
        k = popin(t, t7 + i*0.04)
        if k > 0:
            vertebra(ctx, 770, 580 + i*70, 130*k, 50*k)
    if t > t7 + 0.3:
        label(ctx, 940, 800, '7', GREY, t7 + 0.3, t, 80)

# ---------- 6: artery in a wide hole ----------
def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    if t < T('гнуться') - 0.3: pop_card(ctx, 540, 240, 760, 140, t0 + 0.1, t, 'ГЛАВНАЯ АРТЕРИЯ', BLOOD, size1=60)
    else: pop_card(ctx, 540, 240, 860, 140, T('гнуться') - 0.3, t, 'ЕСТЬ КУДА ГНУТЬСЯ', GREEN, size1=60)
    for yy in (650, 1050):
        setc(ctx, BONE); rrect(ctx, 140, yy - 120, 800, 240, 80); ctx.fill()
        setc(ctx, BONE2); rrect(ctx, 140, yy + 60, 800, 40, 20); ctx.fill()
        setc(ctx, hexc('#2A2438')); ellipse(ctx, 540, yy, 230, 95); ctx.fill()
    tg = T('гнуться') - 0.3
    bend = 0.25 + 0.75*smooth((t - tg)/0.4)
    sw = math.sin(t*3.2)*130*bend
    setc(ctx, BLOOD); ctx.set_line_width(40); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(540, 380); ctx.curve_to(540 + sw, 650, 540 - sw, 1050, 540, 1400); ctx.stroke()
    flow_dots(ctx, 540, 1400, 540, 380, t, hexc('#F08A80'), 5, 1.0, 9, 0)
    td = T('десять') - 0.1
    if t > td:
        a = smooth((t - td)/0.3)
        arrow(ctx, 540, 1250, 330, 1250, YELLOW, 14, a); arrow(ctx, 540, 1250, 750, 1250, YELLOW, 14, a)
        burst(ctx, 860, 1310, 0.7, td, t, '×10', YELLOW, 30, 120)

# ---------- 7: blood tanks under the jaw ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0, 540, 960, t)
    forest(ctx, t)
    owl(ctx, 540, 1500, 1.25, t, yaw=0.0, look=(0, -0.2))
    tb = T('раздуваются') - 0.15
    r = 85*smooth((t - tb)/0.9)
    hy = 1500 - 520*1.25
    if r > 2:
        for sd in (-1, 1): tank(ctx, 540 + sd*120, hy + 210, r, t)
    if t < T('запасные') - 0.1: pop_card(ctx, 540, 230, 760, 130, t0 + 0.1, t, 'ПОД ЧЕЛЮСТЬЮ', YELLOW, size1=60, bg=hexc('#2F3A4F'))
    else: pop_card(ctx, 540, 230, 760, 130, T('запасные') - 0.1, t, 'ЗАПАСНЫЕ БАКИ', BLOOD, size1=60)
    tm = T('мозг') - 0.15
    if t > tm and r > 2:
        a = smooth((t - tm)/0.3)
        for sd in (-1, 1):
            flow_dots(ctx, 540 + sd*120, hy + 150, 540 + sd*110, hy + 95, t + sd*0.3, BLOOD, 3, a, 12, 0)
            flow_dots(ctx, 540 + sd*190, hy + 170, 540 + sd*215, hy - 150, t + 0.5 + sd*0.3, BLOOD, 4, a, 14, 60*sd)
        label(ctx, 540, 420, 'МОЗГ И ГЛАЗА', BLOOD, tm, t, 50)

# ---------- 8: built-in insurance + CTA ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    forest(ctx, t)
    yaw = -1.5*math.pi*smooth((t - t0 - 0.3)/1.6) if t < T('пиши') - 0.2 else -1.5*math.pi*(1 - smooth((t - T('пиши') + 0.2)/0.8))
    owl(ctx, 600, 1430, 1.1, t, yaw=yaw)
    shield(ctx, 220, 1080, 1.0, popin(t, T('страховкой') - 0.2))
    if t < T('пиши') - 0.1:
        pop_card(ctx, 540, 260, 880, 200, t0 + 0.1, t, 'ВСТРОЕННАЯ', YELLOW, 'СТРАХОВКА', GREEN, size1=62, size2=62, bg=hexc('#2F3A4F'))
    else:
        k = popin(t, T('пиши') - 0.1)
        ctx.save(); ctx.translate(540, 330); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -250 + 10, -110 + 14, 500, 200, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -250, -110, 500, 200, 50); ctx.fill()
        ctx.move_to(-120, 80); ctx.line_to(-170, 160); ctx.line_to(-40, 80); ctx.close_path(); ctx.fill()
        for i in range(3):
            setc(ctx, (YELLOW, OWL, GREEN)[i]); circle(ctx, -110 + i*110, -10, 34 + 6*math.sin(t*6 + i)); ctx.fill()
        ctx.restore()

SC = [0.0] + [w - 0.07 for w in (T('человек'), T('сначала'), PREV('2013'), PREV('шее', 1), T('главная'), PREV('под'), T('выходит'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8))]
