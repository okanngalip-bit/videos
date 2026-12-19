# ================= «Почему комары кусают именно тебя» — scenes =================
KEYS = {'ТОЛЬКО', 'ТЕБЯ?', 'СЛУЧАЙНОСТЬ!', 'КРОВЬ,', 'ЯЙЦА,', 'ДЫХАНИЮ', 'ЗАПАХУ.', 'НЬЮ-ЙОРКЕ', 'ЧУЛКИ,', 'ВКУСНЕЕ.', 'ПОВОРОТ.', 'СТО', 'РАЗ',
        'СЛАДКОЙ', 'ЖИРНЫХ', 'КИСЛОТАХ', 'МАГНИТОМ', 'ГОДАМИ.', 'ИДЕАЛЬНЫЙ', 'ТВОИ.', 'КОГО', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
FR1 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
FR2 = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#C98A3A'))
MB = hexc('#6A5A78'); MB2 = hexc('#4A3E58'); NYL = hexc('#8A5A48'); NYL2 = hexc('#6B4234'); OIL = hexc('#F7CF52')

def mosq(ctx, x, y, s, t, flip=1, ph=0.0, lady=False, full=0.0, look=(-0.6, 0.2), happy=True, rot=0.0):
    """flat mosquito facing left (flip=-1: right)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); ctx.rotate(rot)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, MB2); ctx.set_line_width(8)
    for i, (x0, kx, ky, fx, fy) in enumerate(((-22, -62, 74, -78, 150), (2, 14, 88, -4, 168), (24, 84, 70, 96, 158))):
        sw = 5*math.sin(t*5 + i + ph); ctx.move_to(x0, 24); ctx.line_to(kx + sw, ky); ctx.line_to(fx + sw*2, fy); ctx.stroke()
    fl = math.sin(t*38 + ph)
    ctx.save(); ctx.translate(108, 44); ctx.rotate(0.36)        # abdomen
    ellipse(ctx, 0, 0, 100, 34 + 16*full); ctx.save(); ctx.clip()
    setc(ctx, MB); ctx.paint()
    if full > 0: setc(ctx, hexc('#C8382E')[:3] + (full,)); ctx.paint()
    setc(ctx, MB2[:3] + (0.75,))
    for k in range(-2, 4): ctx.rectangle(k*34 - 8, -60, 14, 120); ctx.fill()
    ctx.restore(); ctx.new_path(); ctx.restore()
    setc(ctx, MB2); ellipse(ctx, 4, -2, 50, 42); ctx.fill()
    for a0, al in ((-0.95, 0.5), (-0.6, 0.72)):                 # wings
        ctx.save(); ctx.translate(14, -30); ctx.rotate(a0 + 0.28*fl); setc(ctx, (0.88, 0.95, 1, al)); ellipse(ctx, 88, 0, 92, 27); ctx.fill(); ctx.restore()
    setc(ctx, MB2); ctx.set_line_width(11); ctx.move_to(-92, 6); ctx.line_to(-172, 54); ctx.stroke()
    ctx.set_line_width(6); ctx.move_to(-78, -38); ctx.curve_to(-92, -70, -112, -78, -134, -74); ctx.stroke(); ctx.move_to(-58, -42); ctx.curve_to(-62, -78, -80, -94, -100, -96); ctx.stroke()
    setc(ctx, MB); circle(ctx, -66, -8, 42); ctx.fill()
    for ex in (-86, -48):
        setc(ctx, WHITE); circle(ctx, ex, -16, 20); ctx.fill(); setc(ctx, DARK); circle(ctx, ex + look[0]*8, -16 + look[1]*8, 7); ctx.fill()
        if lady:
            setc(ctx, DARK); ctx.set_line_width(5)
            for q in (-0.5, 0, 0.5): ctx.move_to(ex + math.sin(q)*20, -16 - math.cos(q)*20); ctx.line_to(ex + math.sin(q)*32, -16 - math.cos(q)*32); ctx.stroke()
    if happy: setc(ctx, hexc('#5a1a1a')); ctx.move_to(-66, 10); ctx.curve_to(-60, 26, -44, 26, -38, 8); ctx.close_path(); ctx.fill()
    if lady:
        setc(ctx, RED)
        for sd in (-1, 1): ctx.move_to(-28, -52); ctx.line_to(-28 + sd*34, -74); ctx.line_to(-28 + sd*34, -32); ctx.close_path(); ctx.fill()
        circle(ctx, -28, -52, 10); ctx.fill()
    ctx.restore()

def swarm(ctx, pts, cx, s, t):
    """mosquitoes hovering around fixed points (no overlaps, faces stay visible)"""
    for i, (x, y) in enumerate(pts):
        mosq(ctx, x + 16*math.sin(t*2.6 + i*1.9), y + 14*math.sin(t*6 + i*2.3), s*(0.92 + 0.16*((i*37 % 10)/10)), t, 1 if x > cx else -1, i*1.3)

def bites(ctx, x, y, s, k=1.0):
    """red bumps on the face of person() with feet at (x, y)"""
    for dx, dy, r in ((-84, 42, 15), (78, 56, 17), (4, -34, 12), (-58, 82, 11), (98, 8, 12)):
        setc(ctx, hexc('#E0705A')); circle(ctx, x + dx*s, y + (-680 + dy)*s, r*s*k); ctx.fill()
        setc(ctx, RED); circle(ctx, x + dx*s, y + (-680 + dy)*s, r*0.45*s*k); ctx.fill()

def fire(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6B4630'))
    for r in (-0.25, 0.25): ctx.save(); ctx.rotate(r); rrect(ctx, -110, -18, 220, 36, 16); ctx.fill(); ctx.restore()
    for col, k in (('#E8633A', 1.0), ('#F4A03C', 0.7), ('#FBE08A', 0.4)):
        h = 190*k*(1 + 0.08*math.sin(t*13 + k*5)); w = 80*k; sw = 14*math.sin(t*9 + k)
        setc(ctx, hexc(col)); ctx.move_to(0, -20 - h); ctx.curve_to(20 + sw, -20 - h*0.6, w + 10, -h*0.5, w, -20); ctx.curve_to(w*0.7, 14, -w*0.7, 14, -w, -20); ctx.curve_to(-w - 10, -h*0.5, -20 + sw, -20 - h*0.6, 0, -20 - h); ctx.fill()
    ctx.restore()

def tent(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#E8833A')); ctx.move_to(0, -330); ctx.line_to(270, 0); ctx.line_to(-270, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B85F26')); ctx.move_to(0, -330); ctx.line_to(90, 0); ctx.line_to(-90, 0); ctx.close_path(); ctx.fill(); ctx.restore()

def pines(ctx, y, cols=('#2F6B4F', '#3E8A58')):
    for i in range(-1, 9):
        x = i*150 + (i % 2)*30; h = 330 + (i*71 % 130); setc(ctx, hexc(cols[i % 2]))
        for k in range(3): ctx.move_to(x, y - h + k*80); ctx.line_to(x + 60 + k*26, y - h + 170 + k*90); ctx.line_to(x - 60 - k*26, y - h + 170 + k*90); ctx.close_path(); ctx.fill()

def stocking_arm(ctx, x, y, s, side, ang):
    """nylon over the forearm of person() drawn with the same arm angles"""
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = side*108 + math.sin(a1)*140, -520 + math.cos(a1)*140; hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    P = lambda u: (x + lerp(ex, hx, u)*s, y + lerp(ey, hy, u)*s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, SKIN); ctx.set_line_width(58*s); ctx.move_to(*P(0.1)); ctx.line_to(*P(1.0)); ctx.stroke(); circle(ctx, hx*s + x, hy*s + y, 32*s); ctx.fill()
    setc(ctx, NYL); ctx.set_line_width(70*s); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.move_to(*P(0.0)); ctx.line_to(*P(0.78)); ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    nx, ny = math.cos(a2), -math.sin(a2); setc(ctx, NYL2); ctx.set_line_width(7*s)
    for k in range(5):
        px, py = P(0.2 + k*0.13); ctx.move_to(px - nx*30*s, py - ny*30*s); ctx.line_to(px + nx*30*s, py + ny*30*s); ctx.stroke()
    ctx.set_line_width(26*s); px, py = P(0.04); ctx.move_to(px - nx*32*s, py - ny*32*s); ctx.line_to(px + nx*32*s, py + ny*32*s); ctx.stroke()

def sock(ctx, x, y, s, col=NYL, col2=NYL2):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(64); ctx.move_to(-10, -70); ctx.line_to(-10, 50); ctx.line_to(60, 62); ctx.stroke()
    setc(ctx, col2); rrect(ctx, -48, -112, 76, 36, 10); ctx.fill(); ctx.restore()

def heart(ctx, x, y, s, a=1.0):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED[:3] + (a,))
    ctx.move_to(0, 34); ctx.curve_to(-70, -10, -36, -56, 0, -22); ctx.curve_to(36, -56, 70, -10, 0, 34); ctx.fill(); ctx.restore()

def drop(ctx, x, y, r, col):
    setc(ctx, col); ctx.move_to(x, y - r*1.9); ctx.curve_to(x + r*0.35, y - r*1.1, x + r, y - r*0.6, x + r, y); ctx.new_path()
    ctx.move_to(x, y - r*1.9); ctx.curve_to(x + r*0.3, y - r*1.2, x + r, y - r*0.6, x + r, y); ctx.arc(x, y, r, 0, math.pi); ctx.curve_to(x - r, y - r*0.6, x - r*0.3, y - r*1.2, x, y - r*1.9); ctx.fill()
    setc(ctx, (1, 1, 1, 0.45)); ellipse(ctx, x - r*0.42, y - r*0.05, r*0.15, r*0.3); ctx.fill()

# s1: evening by the fire, only one is bitten
def s1(ctx, t):
    cam(ctx, 1.03 + 0.012*t, 540, 960, t)
    sky(ctx, '#2F4A78', '#F0A060', -400, 1500); pines(ctx, 1330, ('#23405A', '#2B4C63'))
    setc(ctx, hexc('#FBE9B0')); circle(ctx, 860, 430, 62); ctx.fill()
    setc(ctx, hexc('#35604A')); ctx.rectangle(-900, 1270, 2900, 1200); ctx.fill()
    person(ctx, 200, 1390, 0.80, FR1, dict(smile=0.8, look=(0.8, 0), la=(12, 8), ra=(18, -8)))
    person(ctx, 880, 1390, 0.80, FR2, dict(smile=0.8, look=(-0.8, 0), la=(18, -8), ra=(12, 8)))
    w = 14*math.sin(t*14)
    person(ctx, 540, 1405, 0.92, HERO, dict(flat=True, brow=0.9, look=(0.9*math.sin(t*6), -0.5), la=(140 + w, 30), ra=(140 - w, 30), sweat=True))
    bites(ctx, 540, 1405, 0.92)
    fire(ctx, 365, 1410, 0.55, t); fire(ctx, 715, 1410, 0.55, t + 3)
    swarm(ctx, ((300, 640), (430, 520), (585, 600), (770, 520), (800, 660), (470, 1010), (625, 1080)), 540, 0.42, t)
    if t < T('это') - 0.1: label(ctx, 540, 300, 'ПОЧЕМУ ТОЛЬКО Я?!', RED, 0.15, t, 72)
    else: label(ctx, 540, 300, 'НЕ СЛУЧАЙНОСТЬ!', RED, T('не') - 0.1, t, 72)

# s2: she needs blood for the eggs
def s2(ctx, t):
    t0 = SC[1]; u = t - t0; ty = T('чтобы') - 0.05
    cam(ctx, 1.0 + 0.02*u, 540, 900, t); bg_lab(ctx, '#3E7F86', '#23474F')
    kf = smooth((t - T('кровь') + 0.2)/0.5)
    mosq(ctx, 560, 800 + 14*math.sin(t*4), 2.25, t, 1, 0, lady=True, full=kf, look=(-0.4, 0.5))
    k = popin(t, T('кровь') - 0.1)
    if k > 0: drop(ctx, 170, 1090, 62*k, hexc('#D8352B'))
    if t > ty:                       # raft of eggs on water
        q = smooth((t - ty)/0.35); setc(ctx, hexc('#5FB8D8')); ctx.rectangle(-900, lerp(1900, 1310, q), 2900, 900); ctx.fill()
        setc(ctx, hexc('#8ED3EA')); rrect(ctx, 120, lerp(1940, 1390, q), 240, 14, 7); ctx.fill(); rrect(ctx, 760, lerp(1940, 1420, q), 200, 14, 7); ctx.fill()
        for i in range(9):
            kk = popin(t, T('отложить') - 0.1 + i*0.05)
            if kk > 0: setc(ctx, WHITE if i % 2 == 0 else hexc('#E6DCC4')); ellipse(ctx, 380 + i*41, 1300 - 10*(i % 2), 21*kk, 42*kk); ctx.fill()
    label(ctx, 540, 300, 'КРОВЬ НУЖНА САМКЕ', RED, T('нужна') - 0.1, t, 62) if t < T('отложить') - 0.15 else label(ctx, 540, 300, 'ДЛЯ ЯИЦ', NAVY, T('отложить') - 0.15, t, 72)

# s3: breath and smell
def s3(ctx, t):
    t0 = SC[2]; u = t - t0
    cam(ctx, 1.0 + 0.02*u, 540, 900, t); sky(ctx, '#4A3F78', '#C9788A', -400, 2100)
    setc(ctx, hexc('#3A3158')); ctx.rectangle(-900, 1340, 2900, 1100); ctx.fill()
    x, y, s = 300, 1400, 1.05; tb = T('дыханию') - 0.15; tz = T('запаху') - 0.15
    if t > tz:
        for k in range(3):
            for yy, xx in ((960, 470), (1130, 470)):
                a = ((t*0.9 + k/3) % 1); setc(ctx, OIL[:3] + (0.9*(1 - a),)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.new_path()
                for j in range(13): ctx.line_to(xx + a*330 + j*9, yy + 22*math.sin(j*0.7 + t*5))
                ctx.stroke()
    person(ctx, x, y, s, HERO, dict(look=(1, -0.2), brow=0.5, mouth=0.35 + 0.3*math.sin(t*8)**2))
    if t > tb:
        for k in range(5):
            a = ((t - tb)*0.8 + k/5) % 1.0
            if (t - tb)*0.8 + 0.2 < a: continue
            setc(ctx, (1, 1, 1, 0.75*(1 - a))); circle(ctx, 400 + a*360, 765 + 18*math.sin(k*2 + t*3) - a*40, 22 + 48*a); ctx.fill()
    mosq(ctx, 850 - 45*smooth(u/2), 800 + 24*math.sin(t*5), 1.2, t, 1, 0, lady=True, look=(-0.9, 0.1))
    label(ctx, 690, 560, 'ДЫХАНИЕ', NAVY, tb, t, 60); label(ctx, 730, 1270, 'ЗАПАХ', hexc('#B8860B'), tz, t, 60)
    label(ctx, 540, 300, 'КАК ОНА ИЩЕТ?', RED, t0 + 0.05, t, 66)

# s4: New York, nylon stockings on the arms
def s4(ctx, t):
    t0 = SC[3]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t); sky(ctx, '#7FB8DE', '#FBE3B8', -400, 1500)
    for i in range(-1, 9):
        h = 420 + (i*197 % 430); setc(ctx, hexc('#5E7F9C' if i % 2 else '#4C6A88')); ctx.rectangle(i*140 - 20, 1380 - h, 128, h); ctx.fill()
        setc(ctx, hexc('#F4D98A'))
        for r in range(int(h/90)):
            for c in (0, 1): ctx.rectangle(i*140 + 8 + c*46, 1400 - h + 20 + r*86, 26, 38); ctx.fill()
    setc(ctx, hexc('#8B97A3')); ctx.rectangle(-900, 1330, 2900, 1100); ctx.fill()
    x, y, s = 540, 1400, 1.10; ang = (72 + 3*math.sin(t*4), 88)
    person(ctx, x, y, s, FR1, dict(look=(0.9*math.sin(t*3), 0.2), brow=0.6, smile=0.5, la=ang, ra=ang))
    if t > T('носили') - 0.1:
        for sd in (-1, 1): stocking_arm(ctx, x, y, s, sd, ang)
    label(ctx, 540, 290, 'НЬЮ-ЙОРК, 2022', NAVY, t0 + 0.1, t, 62) if t < T('руках') - 0.1 else label(ctx, 540, 290, 'ЧУЛКИ НА РУКАХ', RED, T('руках') - 0.1, t, 66)

# s5: two-tube chamber
def s5(ctx, t):
    t0 = SC[4]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650')
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    def Y(w, col):
        ctx.push_group(); ctx.set_operator(cairo.OPERATOR_SOURCE); setc(ctx, col[:3] + (1,)); ctx.set_line_width(w)
        ctx.move_to(270, 560); ctx.line_to(540, 1060); ctx.line_to(810, 560); ctx.stroke(); ctx.move_to(540, 1010); ctx.line_to(540, 1420); ctx.stroke()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(col[3])
    Y(236, hexc('#CFE9F4')); Y(206, hexc('#8FC4DC'))
    for cx in (250, 830):
        setc(ctx, hexc('#CFE9F4')); rrect(ctx, cx - 165, 420, 330, 270, 34); ctx.fill(); setc(ctx, hexc('#F7FBFD')); rrect(ctx, cx - 148, 437, 296, 236, 24); ctx.fill()
    sock(ctx, 245, 560, 0.95, hexc('#7A8FA6'), hexc('#54687E')); sock(ctx, 825, 560, 0.95)
    for i in range(11):
        right = i != 4; v = min(u*0.62 + 0.38 - i*0.06, 0.97 - 0.052*(i - (i > 4))*right); ox = 46*(1 if i % 2 else -1)*right; oy = 0
        if v < 0.02: continue
        if v < 0.45: px, py = 540, lerp(1430, 1030, v/0.45)
        else: q = (v - 0.45)/0.55; px, py = lerp(540, 800 if right else 280, q), lerp(1030, 590, q)
        mosq(ctx, px + ox, py + oy + 8*math.sin(t*9 + i), 0.36, t, -1 if right else 1, i)
    if t > T('вкуснее') - 0.1:
        for i in range(3): heart(ctx, 720 + i*105, 395 - 12*math.sin(t*6 + i), 0.75*popin(t, T('вкуснее') - 0.1 + i*0.07))
    label(ctx, 540, 280, 'ЧЕЙ ЗАПАХ ВКУСНЕЕ?', RED, T('чей') - 0.1, t, 62) if t > T('чей') - 0.1 else label(ctx, 540, 280, 'КОМАРЫ ВЫБИРАЮТ', NAVY, t0 + 0.1, t, 62)

# s6: twist
def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300)
    burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

# s7: 100 times
def s7(ctx, t):
    t0 = SC[6]; u = t - t0
    cam(ctx, 1.0 + 0.012*u, 540, 900, t)
    setc(ctx, hexc('#E8A05A')); ctx.rectangle(-900, -400, 1440, 2900); ctx.fill(); setc(ctx, hexc('#5FA0B8')); ctx.rectangle(540, -400, 1500, 2900); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(534, -400, 12, 2900); ctx.fill()
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 270, 1400, 170, 26); ctx.fill(); ellipse(ctx, 810, 1400, 170, 26); ctx.fill()
    w = 12*math.sin(t*15)
    person(ctx, 270, 1400, 0.85, HERO, dict(flat=True, brow=0.9, look=(0.8*math.sin(t*7), -0.6), la=(20 + w, 10), ra=(20 - w, 10), sweat=True)); bites(ctx, 270, 1400, 0.85)
    person(ctx, 810, 1400, 0.85, FR2, dict(smile=0.9, look=(-0.9, 0.0)))
    ctx.save(); ctx.rectangle(-900, -400, 1434, 2900); ctx.clip(); n = int(clamp(4 + (t - t0)*8, 4, 10)); swarm(ctx, ((90, 640), (250, 600), (345, 1010), (185, 1090), (95, 820), (445, 790), (90, 480), (250, 450), (450, 960), (330, 1160)), 270, 0.35, t); ctx.restore()
    mosq(ctx, 930 + 10*math.sin(t*2), 640 + 20*math.sin(t*3), 0.36, t, 1, 0)
    if t > T('сто') - 0.12: burst(ctx, 540, 470, 1.25, T('сто') - 0.12, t, '×100', YELLOW, dur=9, size=120)

# s8: not sweet blood - fatty acids on the skin
def s8(ctx, t):
    t0 = SC[7]; u = t - t0; ts = T('а', 2) - 0.08
    cam(ctx, 1.0 + 0.012*u, 540, 900, t)
    if t < ts:
        bg_lab(ctx, '#7A3B52', '#3C1E30')
        drop(ctx, 540, 930, 210, hexc('#D8352B'))
        for ex in (-62, 62): setc(ctx, WHITE); circle(ctx, 540 + ex, 900, 42); ctx.fill(); setc(ctx, DARK); circle(ctx, 540 + ex, 905, 13); ctx.fill()
        for i, (x, y, r) in enumerate(((205, 1180, 0.2), (330, 1250, -0.15), (770, 1245, 0.12), (890, 1170, -0.25))):
            ctx.save(); ctx.translate(x, y); ctx.rotate(r); setc(ctx, hexc('#E3DCCB')); rrect(ctx, -52, -44, 104, 104, 14); ctx.fill(); setc(ctx, hexc('#FFFFFF')); rrect(ctx, -52, -56, 104, 96, 14); ctx.fill(); ctx.restore()
        k = popin(t, T('сладкой') - 0.05); xcross(ctx, 540, 890, 3.75, k, DARK); xcross(ctx, 540, 890, 3.5, k, YELLOW); label(ctx, 540, 300, 'СЛАДКАЯ КРОВЬ?', RED, T('дело') - 0.1, t, 66)
    else:
        sky(ctx, '#7FC0D8', '#D8EEF2', -400, 1100)
        setc(ctx, hexc('#F0C3A0')); ctx.rectangle(-900, 1080, 2900, 1400); ctx.fill(); setc(ctx, hexc('#E09E80')); ctx.rectangle(-900, 1290, 2900, 1200); ctx.fill()
        for i in range(5):                        # pores with oily drops
            px = 110 + i*215; setc(ctx, hexc('#B9705A')); ctx.move_to(px - 34, 1078); ctx.curve_to(px - 14, 1140, px - 22, 1200, px - 40, 1240); ctx.curve_to(px - 30, 1290, px + 30, 1290, px + 40, 1240); ctx.curve_to(px + 22, 1200, px + 14, 1140, px + 34, 1078); ctx.fill()
            setc(ctx, OIL); circle(ctx, px, 1238, 24); ctx.fill()
            k = popin(t, T('жирных') - 0.15 + i*0.06)
            if k > 0: setc(ctx, OIL); ellipse(ctx, px, 1068, 62*k, 34*k); ctx.fill(); setc(ctx, (1, 1, 1, 0.6)); ellipse(ctx, px - 22, 1054, 14*k, 7*k); ctx.fill()
            for j in range(2):
                a = (t*0.7 + j/2 + i*0.17) % 1; setc(ctx, OIL[:3] + (0.9*(1 - a)*k,)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
                for q in range(11): ctx.line_to(px + 14*math.sin(q*0.8 + t*5), 1010 - a*240 - q*8)
                ctx.stroke()
        mosq(ctx, 590, 640 + 18*math.sin(t*5), 1.25, t, 1, 0, lady=True, look=(-0.2, 0.9))
        for i in range(2): heart(ctx, 290 - i*80, 560 - i*70 + 10*math.sin(t*6 + i), 0.8*popin(t, T('кислотах') + i*0.1))
        label(ctx, 540, 300, 'ЖИРНЫЕ КИСЛОТЫ', hexc('#B8860B'), T('жирных') - 0.1, t, 66)

# s9: a magnet for years
def s9(ctx, t):
    t0 = SC[8]; u = t - t0; tm = T('комариным') - 0.1
    cam(ctx, 1.0 + 0.012*u, 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470')
    x, y, s = 540, 1400, 0.88
    person(ctx, x, y, s, HERO, dict(flat=True, brow=-0.6, look=(0, -0.9 if t > tm else 0.3), lid=0.3, la=(14, 8), ra=(14, 8))); bites(ctx, x, y, s)
    k = popin(t, tm)
    if k > 0:
        for i in range(10):
            sd = -1 if i % 2 else 1; ph = (t*0.75 + i*0.137) % 1; r = lerp(620, 235, ph); yy = 560 + (i//2)*110 + 12*math.sin(t*8 + i)
            mosq(ctx, 540 + sd*r, lerp(yy, 700, ph*0.5), 0.36, t, sd, i)
        ctx.save(); ctx.translate(540, 600); ctx.scale(k, k)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT); setc(ctx, RED); ctx.set_line_width(64); ctx.new_path(); ctx.move_to(-95, -110); ctx.line_to(-95, -40); ctx.arc_negative(0, -40, 95, math.pi, 0); ctx.line_to(95, -110); ctx.stroke()
        setc(ctx, hexc('#E8EAEE')); ctx.rectangle(-127, -150, 64, 52); ctx.fill(); ctx.rectangle(63, -150, 64, 52); ctx.fill(); ctx.restore()
    ty = T('остаёшься') - 0.1
    if t < ty: label(ctx, 540, 300, 'МАГНИТ ДЛЯ КОМАРОВ', RED, tm + 0.1, t, 62)
    else:
        n = min(3, 1 + int((t - ty)/0.3)); label(ctx, 540, 300, ('ГОД…', 'ДВА ГОДА…', 'ГОДАМИ!')[n - 1], RED, ty, t, 72)

# s10: the ideal hiking friend
def s10(ctx, t):
    t0 = SC[9]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    sky(ctx, '#5FB4E0', '#D8F0F4', -400, 1500); cloud(ctx, 40, 470, 0.8); cloud(ctx, 830, 520, 0.7); pines(ctx, 1200)
    setc(ctx, hexc('#6BB36A')); ctx.rectangle(-900, 1180, 2900, 1300); ctx.fill(); tent(ctx, 820, 1260, 1.05)
    person(ctx, 190, 1390, 0.80, FR1, dict(smile=0.9, look=(0.9, -0.1), la=(12, 8), ra=(150 + 6*math.sin(t*8), 8)))
    person(ctx, 890, 1390, 0.80, FR2, dict(smile=0.9, look=(-0.9, -0.1), ra=(12, 8), la=(150 + 6*math.sin(t*8 + 1), 8)))
    person(ctx, 540, 1405, 0.88, HERO, dict(flat=True, brow=-0.5, look=(0, 0), lid=0.4, la=(12, 6), ra=(12, 6))); bites(ctx, 540, 1405, 0.88)
    tv = T('все') - 0.1; swarm(ctx, ((390, 600), (560, 560), (700, 630), (470, 990), (620, 1060), (250, 530), (840, 530), (560, 430), (460, 1150), (385, 450), (720, 440))[:11 if t > tv else 6], 540, 0.38, t)
    label(ctx, 540, 290, 'ИДЕАЛЬНЫЙ ДРУГ', GREEN, T('идеальный') - 0.1, t, 66) if t < tv else label(ctx, 540, 290, 'ВСЕ КОМАРЫ ТВОИ', RED, tv, t, 66)

# s11: CTA
def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); f = 5*math.sin(t*7)
    person(ctx, 205, 1400, 0.80, FR1, dict(look=(0.9, -0.5), brow=0.5, mouth=0.4, ra=(48 + f, 45), la=(12, 8)))
    person(ctx, 875, 1400, 0.80, HERO, dict(look=(-0.9, -0.5), smile=0.7, la=(48 - f, 45), ra=(12, 8)))
    mosq(ctx, 530 + 25*math.sin(t*1.6), 690 + 14*math.sin(t*5), 0.95, t, 1, 0, lady=True, look=(math.sin(t*3), 0.5))
    label(ctx, 540, 300, 'КОГО КУСАЮТ У ВАС?', RED, t0 + 0.05, t, 64); label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0, T('комарихе') - 0.06, T('и') - 0.08, T('в') - 0.06, T('а', 1) - 0.08, T('и', 2) - 0.06, T('один') - 0.06, T('похоже') - 0.08,
      T('и', 3) - 0.06, T('зато') - 0.1, T('а', 3) - 0.1]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]
CUTS = [b for (a, b, f) in SCENES[:-1]]

