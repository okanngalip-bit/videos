exec(open('props.py').read())
exec(open('ng_props.py').read())
exec(open('elka_props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: in the USSR the New Year tree was banned for six years
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.85)), 540, 1000, t, 1 + 9*bump(t, 2.36))
    room(ctx, t)
    big_tree(ctx, 330, 1380, .78, t, lit=0 if t > 2.36 else 1, top='red' if False else None)
    scared = t > 2.36
    person(ctx, 800, 1560, .55, KID1, dict(look=(-.7, -.3), la=(25, 15), ra=(150, 40) if not scared else (165, 150), smile=0 if scared else .8, mouth=.8 if scared else 0, brow=1 if scared else .3, sweat=scared))
    big_card(ctx, 540, 250, 'СССР', 1.13, t, bg=RED, fg=WHITE, size=110, rot=-.03) if t > 1.13 else None
    stamp(ctx, 360, 820, (t - 2.36)/.25, 'ЗАПРЕЩЕНО', rot=-.2, size=92) if t > 2.36 else None
    if t > 3.35: big_card(ctx, 540, 450, '6 ЛЕТ!', 3.35, t, bg=YELLOW, size=90, rot=.03)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.85)/1.25)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2F5A3A'), col=(1, .85, .45))
    ear = t > 4.34
    pose = dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3)
    person(ctx, 540, 1480, .8, COAT1, pose); ushanka(ctx, 540, 1480, .8)
    big_card(ctx, 540, 260, 'НЕТ?', 3.9, t, bg=WHITE, size=110, rot=-.03) if t > 3.9 else None
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.34, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # the tree declared a "priests' custom": agitator with a poster
    cam(ctx, lerp(1.0, 1.07, smooth((t - 5.1)/1.85)), 540, 1000, t, 1 + 6*bump(t, 5.89))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    poster(ctx, 720, 760, 1.05, (t - 5.25)/.35, t)
    person(ctx, 290, 1520, .72, COAT1, dict(look=(.7, -.2), la=(25, 15), ra=(120, 20), mouth=mtalk(t, 5.2, 6.9)*.8, brow=.9))
    kepi(ctx, 290, 1520, .72, band=hexc('#5E6646'))
    if t > 5.89: big_card(ctx, 540, 250, 'ПОПОВСКИЙ ОБЫЧАЙ', 5.89, t, bg=WHITE, fg=RED, size=66, rot=-.02)

def s4(ctx, t):  # 1929, Leningrad: banned to cut and sell trees
    cam(ctx, lerp(1.0, 1.06, smooth((t - 6.95)/3.65)), 540, 1000, t, 1 + 8*bump(t, 8.83))
    leningrad(ctx, t)
    # tree market stall
    setc(ctx, hexc('#8A5E3A')); ctx.rectangle(560, 1060, 420, 30); ctx.fill(); ctx.rectangle(580, 1090, 20, 220); ctx.fill(); ctx.rectangle(940, 1090, 20, 220); ctx.fill()
    for k in range(4): small_fir(ctx, 620 + k*100, 1310, .75 + (k % 2)*.1)
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, 590, 900, 360, 130, 12); ctx.fill()
    ctext(ctx, 770, 950, 'ЁЛКИ', 54, hexc('#2F6B4F')); ctext(ctx, 770, 1005, 'ПРОДАЖА', 40, INK)
    if t > 9.68: stamp(ctx, 770, 1150, (t - 9.68)/.25, 'НЕЛЬЗЯ', rot=-.15, size=80)
    sad = t > 8.83
    person(ctx, 820, 1620, .5, COAT2, dict(look=(-.7, -.2), la=(25, 15), ra=(25, 15), brow=1 if sad else .2, mouth=.6 if sad else 0, smile=0 if sad else .5, flip=-1))
    militia(ctx, 280, 1600, .6, dict(look=(.7, -.1), la=(25, 15), ra=(150, 40) if sad else (25, 15), brow=.8, mouth=mtalk(t, 8.83, 10.5)*.5))
    tag_card(ctx, 110, 150, 860, '1929 ГОД', 'ЛЕНИНГРАД', hexc('#2F4A6B'), 7.15, t, icon='Л')
    if t > 8.83: big_card(ctx, 540, 450, 'ЗАПРЕТ!', 8.83, t, bg=RED, fg=WHITE, size=90, rot=.03)

def s5(ctx, t):  # fine 100 roubles
    cam(ctx, lerp(1.04, 1.12, smooth((t - 10.6)/1.38)), 540, 1000, t, 1 + 9*bump(t, 11.29))
    rays(ctx, t, base=hexc('#2E3A3A'))
    ra = (150, 60)
    militia(ctx, 330, 1500, .74, dict(look=(.7, 0), la=(25, 15), ra=ra, brow=1, mouth=mtalk(t, 10.7, 11.9)*.6))
    hx, hy = hand(1, ra, 330, 1500, .74)
    ctx.save(); ctx.translate(hx + 150, hy - 60); ctx.rotate(.08)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -150, -100, 310, 220, 12); ctx.fill()
    setc(ctx, hexc('#F6EED8')); rrect(ctx, -160, -110, 310, 220, 12); ctx.fill()
    ctext(ctx, -5, -40, 'ШТРАФ', 56, RED)
    if t > 11.29: ctext(ctx, -5, 60, '100 РУБ.', 62, INK)
    ctx.restore()
    person(ctx, 860, 1560, .5, COAT1, dict(look=(-.8, -.2), la=(150, 60), ra=(150, 60), brow=1, mouth=.8, sweat=True, flip=-1)); ushanka(ctx, 860, 1560, .5)
    if t > 11.29: big_card(ctx, 540, 260, '100 РУБЛЕЙ!', 11.29, t, bg=YELLOW, size=96, rot=-.03)

def s6(ctx, t):  # secretly chopping little trees in the forest, carrying them home in sacks
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.98)/3.39)), 540, 1000, t, 1)
    forest(ctx, t)
    if t < 14.0:
        chop = math.sin(max(0, t - 12.73)*14) if t > 12.73 else 0
        ra = (150 + 30*chop, 20)
        fell = clamp((t - 13.5)/.4)
        small_fir(ctx, 720, 1420, .95, tilt=fell*1.2)
        ushanka_man(ctx, 420, 1560, .62, COAT1, dict(look=(.7, -.1) if t > 12.6 else (-.8, 0), la=(25, 15), ra=ra, brow=.8, mouth=.2))
        hx, hy = hand(1, ra, 420, 1560, .62)
        axe(ctx, hx, hy, .9, .4 + .5*chop)
        if t > 12.34: big_card(ctx, 540, 260, 'ТАЙКОМ', 12.34, t, bg=hexc('#2F4A6B'), fg=WHITE, size=96, rot=-.03)
    else:
        u = smooth((t - 14.0)/1.37)
        x = lerp(200, 640, u)
        ushanka_man(ctx, x, 1560, .62, COAT1, dict(look=(-.8, 0) if (t*1.5) % 2 < 1 else (.8, 0), la=(150, 40), ra=(150, 40), run=t*8, brow=.6, sweat=True))
        sack(ctx, x, 960, .9, rot=.05*math.sin(t*8))
        if t > 14.73: big_card(ctx, 540, 260, 'В МЕШКЕ', 14.73, t, bg=YELLOW, size=96, rot=.02)

def s7(ctx, t):  # who brought the tree back?
    cam(ctx, lerp(1.04, 1.1, smooth((t - 15.37)/1.45)), 540, 1000, t, 1)
    night_sky(ctx)
    setc(ctx, (1, .85, .45, .12)); circle(ctx, 540, 1050, 380); ctx.fill()
    setc(ctx, hexc('#0E1428')); ctx.save(); ctx.translate(540, 1500); ctx.scale(.75, .75)
    rrect(ctx, -120, -560, 240, 320, 60); ctx.fill(); circle(ctx, 0, -680, 125); ctx.fill()
    rrect(ctx, -84, -260, 68, 260, 26); ctx.fill(); rrect(ctx, 16, -260, 68, 260, 26); ctx.fill()
    ctx.set_line_width(60); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(-108, -520); ctx.line_to(-150, -300); ctx.stroke(); ctx.move_to(108, -520); ctx.line_to(150, -300); ctx.stroke()
    ctx.restore()
    setc(ctx, hexc('#0E1428')); ellipse(ctx, 540, 1500 - 680*.75 - 120*.75, 160*.75, 50*.75); ctx.fill(); rrect(ctx, 540 - 125*.75, 1500 - 680*.75 - 125*.75, 250*.75, 60*.75, 10); ctx.fill()
    snowground(ctx, 1500, hexc('#C9D2E4'), hexc('#B4BED4'))
    qmark(ctx, 240, 760, 220, t, 15.85); qmark(ctx, 850, 700, 190, t, 16.0); qmark(ctx, 540, 520, 160, t, 16.38)
    big_card(ctx, 540, 260, 'КТО ВЕРНУЛ?', 15.85, t, bg=WHITE, size=90, rot=-.02) if t > 15.85 else None

def s8(ctx, t):  # party boss Pavel Postyshev
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.82)/2.58)), 540, 1000, t, 1 + 9*bump(t, 18.12))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .82, .4))
    postyshev(ctx, 540, 1500, .82, dict(look=(.2, -.2), la=(25, 15), ra=(120, 20) if t > 18.12 else (25, 15), smile=.7 if t > 18.12 else .2, brow=.4))
    if t > 16.87: big_card(ctx, 540, 250, 'ПАРТИЙНЫЙ НАЧАЛЬНИК', 16.87, t, bg=WHITE, size=56, rot=-.02)
    if t > 18.12: big_card(ctx, 540, 430, 'ПАВЕЛ ПОСТЫШЕВ', 18.12, t, bg=YELLOW, size=78, rot=.02)

def s9(ctx, t):  # 28 December 1935
    cam(ctx, lerp(1.0, 1.06, smooth((t - 19.4)/3.05)), 540, 1000, t, 1 + 7*bump(t, 21.05))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(.8, .9, 1))
    snow(ctx, t, n=40)
    calendar_leaf(ctx, 540, 900, 1.25, '28', 'ДЕКАБРЯ', back_out((t - 19.45)/.35), rot=-.05, col=RED)
    if t > 21.05: big_card(ctx, 540, 300, '1935 ГОД', 21.05, t, bg=YELLOW, size=110, rot=.03)

def s10(ctx, t):  # he wrote in Pravda
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.45)/2.4)), 540, 1000, t, 1 + 7*bump(t, 23.86))
    desk_scene(ctx)
    postyshev(ctx, 330, 1720, .85, dict(look=(.5, .6), la=(25, 15), ra=(25, 15), brow=.5, mouth=.1), cap=False)
    table(ctx, 1330)
    setc(ctx, hexc('#F6EED8')); rrect(ctx, 220, 1270, 330, 70, 8); ctx.fill()
    setc(ctx, hexc('#9C8A66'))
    for k in range(3): rrect(ctx, 250, 1285 + k*16, 200 - (k*40) + 30*math.sin(t*3 + k), 6, 3); ctx.fill()
    px = 400 + 60*math.sin(t*5); py = 1300 + 6*math.sin(t*14)
    setc(ctx, hexc('#6B7350')); ctx.set_line_width(52); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(390, 1240); ctx.line_to(px, py - 10); ctx.stroke()
    setc(ctx, SKIN); circle(ctx, px, py, 28); ctx.fill()
    setc(ctx, hexc('#2A2A30')); ctx.set_line_width(10); ctx.move_to(px - 10, py + 20); ctx.line_to(px + 30, py - 70); ctx.stroke()
    pravda(ctx, 760, 760, .78, back_out((t - 23.86)/.35), rot=.06, headline=False) if t > 23.86 else None
    if t > 23.34: big_card(ctx, 540, 250, 'ГАЗЕТА', 23.34, t, bg=WHITE, size=80, rot=-.02)

def s11(ctx, t):  # the quote — kids around a big tree
    cam(ctx, lerp(1.0, 1.06, smooth((t - 24.85)/4.03)), 540, 1000, t, 1 + 6*bump(t, 28.36))
    room(ctx, t)
    big_tree(ctx, 540, 1390, .9, t, lit=1 if t > 28.36 else .35, top=None)
    if t > 27.24:
        for i, (kx, o, ph) in enumerate(((180, KID1, 0), (400, KID2, 1.3), (680, KID3, 2.1), (900, KID4, 3.0))):
            k = smooth((t - 27.24 - i*.08)/.35)
            if k > 0: dancer(ctx, kx, 1660 + (1 - k)*500, .42, o, t, ph, smile=.8, mouth=0)
    pravda(ctx, 540, 640, .7, 1 - smooth((t - 26.9)/.3), rot=-.04)
    if t > 27.24: big_card(ctx, 540, 250, 'ДЕТЯМ — ЁЛКУ!', 27.24, t, bg=YELLOW, size=88, rot=-.02)

def s12(ctx, t):  # forestries told to chop trees urgently
    cam(ctx, lerp(1.0, 1.06, smooth((t - 28.88)/2.05)), 540, 1000, t, 1 + 8*bump(t, 29.77))
    forest(ctx, t, night=False)
    for i, (fx, ph) in enumerate(((230, 0), (830, 1.7))):
        chop = math.sin(t*14 + ph)
        ra = (150 + 30*chop, 20)
        small_fir(ctx, fx + (180 if i == 0 else -180), 1420, .85, tilt=(.2 if i == 0 else -.2)*abs(chop))
        d = dict(look=(.7 if i == 0 else -.7, 0), la=(25, 15), ra=ra, brow=.6, beard=90 if i == 1 else None, mouth=.3)
        ushanka_man(ctx, fx, 1560, .55, FORESTER, d, flip=1 if i == 0 else -1)
        hx, hy = hand(1, ra, fx, 1560, .55, 1 if i == 0 else -1)
        ctx.save(); ctx.translate(hx, hy); ctx.scale(1 if i == 0 else -1, 1); axe(ctx, 0, 0, .8, .4 + .5*chop); ctx.restore()
    tag_card(ctx, 110, 150, 860, 'ЛЕСХОЗАМ:', 'РУБИТЬ ЁЛКИ!', hexc('#2F6B4F'), 28.93, t, icon='Л')
    if t > 29.77: big_card(ctx, 540, 450, 'СРОЧНО!', 29.77, t, bg=RED, fg=WHITE, size=96, rot=.03)

def s13(ctx, t):  # Bethlehem star replaced by a red five-pointed star
    cam(ctx, lerp(1.0, 1.05, smooth((t - 30.93)/3.85)), 540, 900, t, 1 + 8*bump(t, 33.35))
    room(ctx, t)
    # close-up of the tree top
    ctx.save(); ctx.translate(540, 2450); ctx.scale(2.0, 2.0)
    for i, (w, y0) in enumerate(((300, -80), (250, -260), (200, -430), (150, -590), (100, -730))):
        setc(ctx, FIR if i % 2 == 0 else FIR2); ctx.move_to(-w, y0); ctx.line_to(0, y0 - 260); ctx.line_to(w, y0); ctx.close_path(); ctx.fill()
    for (bx, by, c) in ((-80, -500, RED), (70, -560, YELLOW), (-40, -680, hexc('#7FC4F0')), (40, -760, RED)):
        setc(ctx, c); circle(ctx, bx, by, 26); ctx.fill()
    ctx.restore()
    tip = (540, 2450 - 2.0*1050)  # (540, 350)
    sx, sy = tip[0], tip[1] + 40
    if t < 32.86:
        k = back_out((t - 31.43)/.35) if t > 31.43 else 0
        g = 1 + .05*math.sin(t*6)
        if k <= 0: k = 0.001
        setc(ctx, (1, .9, .4, .25*k)); circle(ctx, sx, sy + 80, 210*k); ctx.fill()
        ctx.save(); ctx.translate(sx, sy + 80); ctx.scale(k*g, k*g); star8(ctx, 0, 0, 150); ctx.restore()
    else:
        u = clamp((t - 32.86)/.5)
        # old star flies away
        ctx.save(); ctx.translate(sx + 600*u*u, sy + 80 - 300*u); ctx.rotate(u*3); ctx.scale(1 - .6*u, 1 - .6*u); star8(ctx, 0, 0, 150); ctx.restore()
        # hand places the red star
        v = smooth((t - 32.86)/.6)
        rx, ry = lerp(-150, sx, v), lerp(700, sy + 80, v)
        setc(ctx, hexc('#6B7350')); ctx.set_line_width(110); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if v < 1 or t < 33.9:
            ctx.move_to(rx - 500, ry + 320); ctx.line_to(rx - 60, ry + 110); ctx.stroke()
            setc(ctx, SKIN); circle(ctx, rx - 40, ry + 100, 58); ctx.fill()
        setc(ctx, (1, .4, .3, .25)); circle(ctx, rx, ry, 220); ctx.fill()
        red_star(ctx, rx, ry, 160)
    if t > 31.43 and t < 32.86: big_card(ctx, 540, 1180, 'ВИФЛЕЕМСКАЯ ЗВЕЗДА', 31.43, t, bg=WHITE, size=60, rot=-.02)
    if t > 33.35: big_card(ctx, 540, 1180, 'КРАСНАЯ ПЯТИКОНЕЧНАЯ', 33.35, t, bg=RED, fg=WHITE, size=56, rot=.02)

def s14(ctx, t):  # ending: the Christmas tree became the New Year tree
    cam(ctx, lerp(1.0, 1.05, smooth((t - 34.78)/4.8)), 540, 1000, t, 1 + 6*bump(t, 36.45))
    night_sky(ctx, hexc('#1A2350'), hexc('#3E3A6E'))
    for i, (bx, by, tt, c) in enumerate(((200, 520, 34.9, (1, .8, .25)), (880, 460, 35.5, (.5, .85, 1)), (180, 900, 36.5, (1, .45, .4)), (900, 860, 37.3, (.6, 1, .5)))):
        burst(ctx, bx, by, ((t - tt) % 1.6)/1.3 if t > tt else -1, r=200, col=c, n=16, seed=i)
    snowground(ctx, 1350, hexc('#C9D2E4'), hexc('#B4BED4'))
    big_tree(ctx, 540, 1530, .95, t, lit=1, top='red')
    for i, (kx, o, ph) in enumerate(((150, KID1, 0), (330, KID2, 1.3), (750, KID3, 2.1), (930, KID4, 3.0))):
        dancer(ctx, kx, 1700, .4, o, t, ph, smile=.8, mouth=0)
    if t < 37.24:
        if t > 34.84: big_card(ctx, 540, 200, 'РОЖДЕСТВЕНСКАЯ', 34.84, t, bg=WHITE, fg=INK, size=70, rot=-.02)
        if t > 36.45: big_card(ctx, 540, 330, '→ НОВОГОДНЯЯ!', 36.45, t, bg=YELLOW, size=80, rot=.02)
    else:
        big_card(ctx, 540, 230, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.24, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.85), (s2, 5.1), (s3, 6.95), (s4, 10.6), (s5, 11.98), (s6, 15.37), (s7, 16.82), (s8, 19.4), (s9, 22.45), (s10, 24.85), (s11, 28.88), (s12, 30.93), (s13, 34.78), (s14, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
