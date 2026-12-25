# ================= «Почему снег скрипит на морозе» — scenes =================
KEYS = {'МОРОЗ', 'СКРИПИТ?', 'ХРУСТИТ,', 'МИНУС', 'ДЕСЯТИ', 'ПИЩИТ,', 'ПЕНОПЛАСТ.', 'МИЛЛИОНЫ', 'КРИСТАЛЛОВ.', 'СЕКРЕТ:',
        'СКОЛЬЗКОЙ', 'ПЛЁНКОЙ.', 'ФАРАДЕЙ', 'СМАЗКА.', 'СКОЛЬЗЯТ', 'ХОЛОД', 'ЛОМАЮТСЯ,', 'МОСТИКИ', 'ЛОПАЮТСЯ.',
        'ЩЕЛЧКОВ', 'СКРИП.', 'ГРАДУСНИК:', 'КРЕПКИЙ.', 'КОММЕНТАРИЯХ.'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#3D8A57'),
            gloves=hexc('#D9483B'))
SCIF = dict(top=hexc('#3A3A48'), pants=hexc('#2C2C34'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=hexc('#2A2A2A'), hair=hexc('#8A847A'))
FILM = hexc('#7FD6FF'); CRY = hexc('#E6F4FB'); CRY2 = hexc('#B9DCEB'); CRACK = hexc('#2E4A6B')

def hexagon(ctx, x, y, r, rot=0.0):
    ctx.new_path()
    for i in range(6):
        a = rot + i*math.pi/3
        ctx.line_to(x + r*math.cos(a), y + r*math.sin(a))
    ctx.close_path()

def crystal(ctx, x, y, r, rot=0.0, film=0.0, a=1.0, face=False, scared=False, crack=0.0, t=0.0):
    """ice grain: hexagon with facet shading; film = glowing liquid-like layer; crack = break lines"""
    if film > 0:
        setc(ctx, FILM[:3] + (0.55*film*a,)); hexagon(ctx, x, y, r*1.16, rot); ctx.fill()
    setc(ctx, (0, 0, 0, 0.18*a)); hexagon(ctx, x + 6, y + 9, r, rot); ctx.fill()
    setc(ctx, CRY[:3] + (a,)); hexagon(ctx, x, y, r, rot); ctx.fill()
    setc(ctx, CRY2[:3] + (a,)); ctx.new_path(); ctx.move_to(x, y)
    for i in (0, 1):
        ang = rot + i*math.pi/3; ctx.line_to(x + r*math.cos(ang), y + r*math.sin(ang))
    ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8*a)); hexagon(ctx, x - r*0.12, y - r*0.12, r*0.38, rot); ctx.fill()
    if crack > 0:
        setc(ctx, CRACK[:3] + (a,)); ctx.set_line_width(max(3, r*0.07)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x - r*0.7, y - r*0.5); ctx.line_to(x - r*0.7 + r*0.6*crack, y - r*0.5 + r*0.3*crack)
        ctx.line_to(x - r*0.1 + r*0.2*crack, y + r*0.6*crack); ctx.stroke()
    if face:
        for ex in (-0.28, 0.28):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + ex*r, y + r*0.1, r*0.17, r*0.2); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, x + ex*r, y + r*0.13, r*0.07); ctx.fill()
        setc(ctx, hexc('#5a1a1a'))
        if scared: ellipse(ctx, x, y + r*0.5, r*0.12, r*0.14); ctx.fill()
        else:
            ctx.move_to(x - r*0.2, y + r*0.42); ctx.curve_to(x - r*0.1, y + r*0.58, x + r*0.1, y + r*0.58, x + r*0.2, y + r*0.42); ctx.close_path(); ctx.fill()

def boot(ctx, x, y, s):
    """big winter boot seen from the side, sole bottom at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -200 + 10, -80 + 12, 420, 90, 30); ctx.fill()
    setc(ctx, hexc('#5A3A2A')); rrect(ctx, -120, -460, 220, 420, 50); ctx.fill()
    rrect(ctx, -200, -170, 400, 150, 70); ctx.fill()
    setc(ctx, hexc('#E9E1D6')); rrect(ctx, -140, -500, 260, 80, 36); ctx.fill()
    setc(ctx, hexc('#2A2020')); rrect(ctx, -205, -40, 410, 50, 22); ctx.fill()
    setc(ctx, hexc('#7A5640')); rrect(ctx, -90, -400, 30, 300, 14); ctx.fill()
    ctx.restore()

def foam(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25*a)); rrect(ctx, -150 + 10, -90 + 12, 300, 180, 20); ctx.fill()
    setc(ctx, (0.97, 0.97, 0.95, a)); rrect(ctx, -150, -90, 300, 180, 20); ctx.fill()
    setc(ctx, (0.85, 0.85, 0.82, a))
    for i in range(14):
        circle(ctx, -120 + (i % 5)*60 + (i // 5 % 2)*30, -55 + (i // 5)*55, 14); ctx.fill()
    ctx.restore()

def scale_therm(ctx, x, y, s, val, col, txt, t_in, t):
    k = popin(t, t_in)
    if k <= 0.01: return
    thermo(ctx, x, y, s*k, val, col)
    if k > 0.6: label(ctx, x, y + 170*s, txt, col, t_in + 0.1, t, 54)

def snowbank(ctx, y=1300):
    setc(ctx, hexc('#EEF3F7')); ctx.new_path(); ctx.move_to(-200, y)
    for i in range(9): ctx.curve_to(-200 + i*170 + 60, y - 60, -200 + i*170 + 110, y - 60, -200 + (i + 1)*170, y)
    ctx.line_to(1300, 2400); ctx.line_to(-200, 2400); ctx.close_path(); ctx.fill()

def footprints(ctx, xs, y):
    setc(ctx, hexc('#C9D6E3'))
    for i, x in enumerate(xs): ellipse(ctx, x, y + (i % 2)*24, 44, 16); ctx.fill()

def spark(ctx, x, y, r, a=1.0, col=YELLOW):
    if a <= 0: return
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    for i in range(16):
        rr = r if i % 2 == 0 else r*0.4; ang = i*math.pi/8
        ctx.line_to(x + rr*math.cos(ang), y + rr*math.sin(ang))
    ctx.close_path(); ctx.fill()

def sound_waves(ctx, x, y, t, a=1.0, col=YELLOW, n=3, r0=60, side=1):
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ph = (t*1.5 + i/n) % 1
        setc(ctx, col[:3] + (a*(1 - ph),))
        ctx.new_path(); ctx.arc(x, y, r0 + ph*180, -0.6 + (0 if side > 0 else math.pi), 0.6 + (0 if side > 0 else math.pi)); ctx.stroke()

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: walking on frosty street, every step squeaks
    cam(ctx, 1.06 - 0.01*t, 540, 980, t)
    street(ctx, t)
    ph = t*2.4
    x = lerp(220, 620, smooth(t/2.8)); bob = 12*abs(math.sin(ph*math.pi))
    footprints(ctx, [x - 120 - i*90 for i in range(5)], 1590)
    pose = dict(la=(20 + 18*math.sin(ph*math.pi), 10), ra=(20 - 18*math.sin(ph*math.pi), 10), hat='ushanka',
                look=(0.5, 0.4), brow=0.6 if t > T('скрипит') else 0.1, mouth=0.4 if t > T('скрипит') else 0.0)
    person(ctx, x, 1580 - bob, 0.82, HERO, pose)
    hx, hy = head_c(x, 1580 - bob, 0.82)
    breath(ctx, hx + 90, hy + 70, 0.8, t, 0.7)
    for i, tb in enumerate((0.55, 1.35, 2.15)):
        burst(ctx, lerp(220, 620, smooth(tb/2.8)) + 230, 1330, 0.42, tb, t, 'СКРИП!', YELLOW, 0.7, 90)
    label(ctx, 540, 230, 'МОРОЗ −20°', CRACK, 0.3, t, 56)
    if t > T('снег') - 0.1: label(ctx, 540, 380, 'ПОЧЕМУ СНЕГ СКРИПИТ?', RED, T('снег') - 0.1, t, 50)

def s2(ctx, t):  # soft crunch vs squeak below -10
    t0 = SC[1]; tn = T('ниже'); tp = T('пенопласт')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#5B4E7A'))
    snowfall(ctx, t, 26, 0.6, 3)
    setc(ctx, (1, 1, 1, 0.12)); ctx.rectangle(535, 300, 10, 1080); ctx.fill()
    scale_therm(ctx, 280, 760, 1.0, 0.55, ORANGE, '−3°', t0 + 0.05, t)
    if t > T('хрустит') - 0.05: pop_card(ctx, 280, 1240, 400, 120, T('хрустит') - 0.05, t, 'ХРУСТ', ORANGE, size1=64)
    scale_therm(ctx, 800, 760, 1.0, 0.18, BLUE, '−15°', tn - 0.05, t)
    if t > T('пищит') - 0.05:
        pop_card(ctx, 800, 1240, 400, 120, T('пищит') - 0.05, t, 'ПИ-И-ИСК', BLUE, size1=60)
        sound_waves(ctx, 870, 560, t, 0.9, YELLOW, 3, 40)
    if t > tp - 0.1:
        k = popin(t, tp - 0.1)
        foam(ctx, 800, 330, 0.8*k)
    label(ctx, 280, 230, 'ЛЁГКИЙ МОРОЗ', ORANGE, t0 + 0.05, t, 46)

def s3(ctx, t):  # snow = millions of tiny crystals (magnifier)
    t0 = SC[2]; tm = T('миллионы')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FB8D8'), hexc('#5B6E9A'))
    snowbank(ctx, 1250)
    snowfall(ctx, t, 24, 0.8, 5)
    k = smooth((t - t0 - 0.1)/0.6)
    cx, cy, R = 540, 820, 380*k + 1
    if k > 0.02:
        ctx.save(); circle(ctx, cx, cy, R); ctx.clip()
        setc(ctx, hexc('#DDEFFA')); circle(ctx, cx, cy, R); ctx.fill()
        rnd = random.Random(3)
        n = int(clamp((t - tm + 0.2)/1.2)*40) + 6
        for i in range(n):
            px = cx + rnd.uniform(-1, 1)*R*0.9; py = cy + rnd.uniform(-1, 1)*R*0.9
            snowflake(ctx, px, py, rnd.uniform(26, 50), hexc('#6FA6CC'), rnd.uniform(0, 1) + 0.2*t)
        ctx.restore()
        setc(ctx, hexc('#3A3A48')); ctx.set_line_width(36); circle(ctx, cx, cy, R); ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(60)
        ctx.move_to(cx + R*0.72, cy + R*0.72); ctx.line_to(cx + R*0.72 + 220*k, cy + R*0.72 + 220*k); ctx.stroke()
    label(ctx, 540, 230, 'СНЕГ ПОД ЛУПОЙ', CRACK, t0 + 0.05, t, 54)
    if t > tm - 0.1: pop_card(ctx, 540, 380, 760, 130, tm - 0.1, t, 'МИЛЛИОНЫ КРИСТАЛЛОВ', CRACK, size1=56)

def s4(ctx, t):  # ice secret: slippery film on the surface
    t0 = SC[3]; tf = T('тончайшей')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#1E1A30'))
    k = popin(t, t0 + 0.05)
    film = smooth((t - tf)/0.8)
    pulse = 1 + 0.03*math.sin(t*4)*film
    crystal(ctx, 540, 860, 300*k*pulse, 0.0, film=film, face=k > 0.9, t=t)
    if film > 0.1:
        for i in range(10):
            ang = i*2*math.pi/10 + t*0.6
            spark(ctx, 540 + math.cos(ang)*400, 860 + math.sin(ang)*400, 20, 0.8*film, FILM)
    label(ctx, 540, 230, 'СЕКРЕТ ЛЬДА', CRACK, t0 + 0.05, t, 60)
    if t > T('скользкой') - 0.1:
        label(ctx, 540, 1290, 'СКОЛЬЗКАЯ ПЛЁНКА', BLUE, T('скользкой') - 0.1, t, 54, 760, 1080)

def s5(ctx, t):  # Faraday guessed it 150+ years ago
    t0 = SC[4]; tl = T('больше')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#4A3A3A'), hexc('#2A2020'))
    # desk + candle
    setc(ctx, hexc('#6B4F3A')); rrect(ctx, 80, 1160, 920, 60, 18); ctx.fill(); ctx.rectangle(130, 1220, 40, 300); ctx.fill(); ctx.rectangle(910, 1220, 40, 300); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, 780, 1020, 50, 140, 10); ctx.fill()
    fl = 1 + 0.12*math.sin(t*11)
    setc(ctx, YELLOW); ellipse(ctx, 805, 990, 18, 34*fl); ctx.fill()
    g = cairo.RadialGradient(805, 990, 0, 805, 990, 260); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
    ctx.set_source(g); circle(ctx, 805, 990, 260); ctx.fill()
    crystal(ctx, 640, 1100, 55, 0.3, film=0.8)
    person(ctx, 360, 1560, 0.78, SCIF, dict(la=(25, 10), ra=(110, 70), look=(0.6, -0.2), smile=0.5, brow=0.3))
    hx, hy = head_c(360, 1560, 0.78)
    # sideburns
    setc(ctx, SCIF['hair'])
    for sd in (-1, 1): rrect(ctx, hx + sd*92 - 14, hy - 10, 28, 90, 12); ctx.fill()
    # idea lightbulb
    kb = popin(t, t0 + 0.2)
    if kb > 0:
        ctx.save(); ctx.translate(hx + 40, hy - 250); ctx.scale(kb, kb)
        setc(ctx, YELLOW); circle(ctx, 0, 0, 70); ctx.fill(); setc(ctx, GREY); rrect(ctx, -30, 60, 60, 50, 10); ctx.fill()
        for i in range(8):
            ang = i*math.pi/4
            setc(ctx, YELLOW); ctx.set_line_width(10); ctx.move_to(math.cos(ang)*95, math.sin(ang)*95); ctx.line_to(math.cos(ang)*125, math.sin(ang)*125); ctx.stroke()
        ctx.restore()
    if t > T('майкл') - 0.1: pop_card(ctx, 640, 260, 720, 130, T('майкл') - 0.1, t, 'МАЙКЛ ФАРАДЕЙ', CRACK, size1=62)
    if t > tl - 0.1: pop_card(ctx, 760, 760, 420, 120, tl - 0.1, t, '1850-е', RED, size1=66)

def press_scene(ctx, t, t0, cold):
    """cut-away: boot presses on a layer of crystals"""
    flat_bg(ctx, hexc('#8FB8D8') if not cold else hexc('#5F7FA8'), hexc('#5B6E9A') if not cold else hexc('#2E3C66'))
    press = smooth((t - t0 - 0.3)/1.4)
    boot(ctx, 560, 560 + 215*press, 1.0)
    rnd = random.Random(8)
    grains = []
    for row in range(3):
        for c in range(5):
            gx = 140 + c*200 + (row % 2)*100; gy = 860 + row*170
            grains.append((gx, gy, rnd.uniform(0, 1)))
    return press, grains

def s6(ctx, t):  # weak frost: film = lubricant, crystals slide quietly
    t0 = SC[5]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    press, grains = press_scene(ctx, t, t0, False)
    for i, (gx, gy, r0) in enumerate(grains):
        dx = (1 if gx > 560 else -1)*70*press*(1.2 - abs(gx - 560)/800)
        crystal(ctx, gx + dx, gy + 20*press*(gy < 900), 78, r0, film=1.0, face=(i == 7), t=t)
    scale_therm(ctx, 150, 420, 0.55, 0.55, ORANGE, '−3°', t0 + 0.05, t)
    label(ctx, 600, 230, 'СЛАБЫЙ МОРОЗ', ORANGE, t0 + 0.05, t, 54)
    if t > T('смазка') - 0.1: pop_card(ctx, 760, 400, 420, 110, T('смазка') - 0.1, t, 'СМАЗКА', BLUE, size1=60)
    if t > T('тихо') - 0.1: pop_card(ctx, 540, 1350, 640, 120, T('тихо') - 0.1, t, 'ТИХО СКОЛЬЗЯТ', GREEN, size1=58)

def s7(ctx, t):  # strong cold: no film, crystals grind, bridges snap
    t0 = SC[6]; tl = T('ломаются'); tb = T('мостики'); tp = T('лопаются')
    sh = 6 if t > tl else 0
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t, shake=sh)
    press, grains = press_scene(ctx, t, t0, True)
    film = 1 - smooth((t - T('смазки'))/0.8)
    # ice bridges between neighbours
    if t > tb - 0.3:
        br = smooth((t - tb + 0.3)/0.4)
        setc(ctx, CRY2); ctx.set_line_width(22*br); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(len(grains) - 1):
            if i % 5 == 4: continue
            (ax, ay, _), (bx, by, _) = grains[i], grains[i + 1]
            snapped = t > tp + (i % 4)*0.12
            if not snapped:
                ctx.move_to(ax + 60, ay); ctx.line_to(bx - 60, by); ctx.stroke()
            else:
                ctx.move_to(ax + 60, ay); ctx.line_to(ax + 85, ay - 8); ctx.stroke()
                ctx.move_to(bx - 60, by); ctx.line_to(bx - 85, by + 8); ctx.stroke()
                spark(ctx, (ax + bx)/2, (ay + by)/2, 34, 1 - smooth((t - tp - (i % 4)*0.12)/0.5))
    crk = smooth((t - tl)/0.4)
    for i, (gx, gy, r0) in enumerate(grains):
        j = 6*math.sin(t*40 + i)*(t > T('трутся'))
        crystal(ctx, gx + j, gy, 78, r0, film=film, face=(i == 7), scared=True, crack=crk if i % 3 == 0 else 0.0, t=t)
    scale_therm(ctx, 150, 420, 0.55, 0.12, BLUE, '−20°', t0 + 0.05, t)
    label(ctx, 600, 230, 'СИЛЬНЫЙ ХОЛОД', BLUE, t0 + 0.05, t, 54)
    if t > T('смазки') + 0.2: pop_card(ctx, 760, 400, 460, 110, T('смазки') + 0.2, t, 'СМАЗКИ НЕТ', RED, size1=56)
    if t > tl: burst(ctx, 300, 1360, 0.45, tl, t, 'КРАК!', YELLOW, 0.8, 90)
    if t > tp: burst(ctx, 780, 1360, 0.45, tp, t, 'ЩЁЛК!', YELLOW, 0.9, 90)

def s8(ctx, t):  # many clicks merge into one loud squeak
    t0 = SC[7]; ts = T('скрип')
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    rnd = random.Random(12)
    merge = smooth((t - T('сливается') + 0.1)/(ts - T('сливается') + 0.1))
    n = int(clamp((t - t0)/1.0)*36)
    for i in range(36):
        sx, sy = rnd.uniform(100, 980), rnd.uniform(330, 1300); ph = rnd.uniform(0, 1)
        if i >= n: continue
        x = lerp(sx, 540, merge); y = lerp(sy, 820, merge)
        a = (0.5 + 0.5*abs(math.sin(t*6 + ph*6)))*(1 - smooth((t - ts)/0.2))
        spark(ctx, x, y, 26, a)
        if i % 6 == 0 and merge < 0.5: mtext(ctx, 'щёлк', x, y - 40, 34, WHITE[:3] + (a*(1 - 2*merge),))
    if t > ts - 0.05:
        burst(ctx, 540, 820, 1.25, ts - 0.05, t, 'СКРИП!', YELLOW, 5, 110)
        sound_waves(ctx, 540, 820, t, 0.9, YELLOW, 3, 300, 1); sound_waves(ctx, 540, 820, t, 0.9, YELLOW, 3, 300, -1)
    label(ctx, 540, 230, 'МНОЖЕСТВО ЩЕЛЧКОВ', CRACK, t0 + 0.05, t, 52)

def s9(ctx, t):  # snow is a thermometer
    t0 = SC[8]; tg = T('градусник'); tk = T('крепкий')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    person(ctx, 330, 1580, 0.82, HERO, dict(hat='ushanka', la=(25, 10), ra=(130, 50), smile=0.6, look=(0.6, -0.2)))
    hx, hy = head_c(330, 1580, 0.82); breath(ctx, hx + 90, hy + 70, 0.8, t, 0.6)
    k = popin(t, tg - 0.1)
    if k > 0.01:
        thermo(ctx, 790, 1030, 1.1*k, lerp(0.6, 0.12, smooth((t - T('громко'))/1.2)), BLUE)
        snowflake(ctx, 790, 1065, 40, WHITE, t)
    if k > 0.6:
        label(ctx, 790, 520, 'ХРУСТ: 0…−10°', ORANGE, tg, t, 42)
    if t > T('громко') - 0.05: label(ctx, 790, 620, 'СКРИП: НИЖЕ −10°', BLUE, T('громко') - 0.05, t, 42)
    label(ctx, 540, 230, 'СНЕГ = ГРАДУСНИК', CRACK, t0 + 0.05, t, 56)
    if t > tk - 0.1: pop_card(ctx, 540, 380, 720, 120, tk - 0.1, t, 'МОРОЗ КРЕПКИЙ!', RED, size1=60)

def s10(ctx, t):  # CTA
    t0 = SC[9]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    ph = (t - t0)*2.4; bob = 10*abs(math.sin(ph*math.pi))
    person(ctx, 540, 1580 - bob, 0.85, HERO, dict(hat='ushanka', la=(150, 40), ra=(25, 10), smile=0.8, look=(0, 0.2)))
    hx, hy = head_c(540, 1580 - bob, 0.85); breath(ctx, hx + 90, hy + 70, 0.8, t, 0.6)
    burst(ctx, 820, 1380, 0.4, t0 + 0.3, t, 'СКРИП!', YELLOW, 0.8, 90)
    label(ctx, 540, 230, 'А У ТЕБЯ СКРИПИТ?', CRACK, t0 + 0.05, t, 56)
    if t > tp - 0.1: label(ctx, 540, 380, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (PREV('лёгкий'), T('всё'), T('и'), T('догадался'), T('пока'), PREV('сильный', 1, 2),
                                  T('множество'), T('выходит'), PREV('тебя', 0, 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
