exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)
SHAKE = lambda t: (70 + 8*math.sin(t*11), 20)

def s1(ctx, t):  # hook: enemies celebrate Christmas together
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.0)), 540, 1000, t, 1 + 8*bump(t, 3.18))
    night_sky(ctx, t); snow_ground(ctx, 1180)
    stake_wire(ctx, -100, 1180, 1190, 90)
    candle_tree(ctx, 540, 1230, 1.15, t)
    tommy(ctx, 290, 1470, .7, dict(look=(.8, 0), la=(15, 10), ra=SHAKE(t), smile=.7, brow=.2))
    fritz(ctx, 807, 1470, .7, dict(look=(.8, 0), la=(15, 10), ra=SHAKE(t), smile=.7, brow=.2), flip=-1)
    snowfall(ctx, t)
    big_card(ctx, 540, 260, 'ВРАГИ', 2.1, t, bg=WHITE, size=100, rot=-.03)
    if t > 3.18: big_card(ctx, 540, 450, 'РОЖДЕСТВО ВМЕСТЕ?!', 3.18, t, bg=YELLOW, size=66, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.0)/1.55)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    ear = t > 4.7
    pose = dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3)
    tommy(ctx, 540, 1500, .8, pose, outfit=BRIT2)
    big_card(ctx, 540, 260, 'НЕТ?', 4.12, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.7, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # December 1914, WWI battlefield
    u = smooth((t - 5.55)/3.65)
    cam(ctx, lerp(1.0, 1.1, u), lerp(470, 610, u), 1000, t, 1)
    day_sky(ctx)
    setc(ctx, hexc('#B7BEC6')); ctx.move_to(-800, 1000); ctx.curve_to(100, 930, 600, 990, 1900, 940); ctx.line_to(1900, 1100); ctx.line_to(-800, 1100); ctx.close_path(); ctx.fill()
    for (tx, h) in ((150, 260), (760, 300), (980, 200)):  # shattered trees
        setc(ctx, hexc('#4A3A2E')); ctx.rectangle(tx - 12, 1050 - h, 24, h); ctx.fill()
        ctx.save(); ctx.translate(tx, 1050 - h*0.7); ctx.rotate(.7); ctx.rectangle(-6, -80, 12, 80); ctx.fill(); ctx.restore()
    snow_ground(ctx, 1050)
    crater(ctx, 300, 1230, 180); crater(ctx, 820, 1380, 240); crater(ctx, 120, 1520, 150)
    stake_wire(ctx, -150, 1250, 1150, 100)
    smoke(ctx, 860, 1060, t, 1.1); smoke(ctx, 200, 1040, t + 1.3, .8)
    snowfall(ctx, t, 50, .7)
    big_card(ctx, 540, 270, 'ДЕКАБРЬ 1914', 5.72, t, bg=WHITE, size=92, rot=-.03)
    if t > 8.16: big_card(ctx, 540, 460, 'ПЕРВАЯ МИРОВАЯ', 8.16, t, bg=RED, fg=WHITE, size=76, rot=.03)

def s4(ctx, t):  # trenches very close
    cam(ctx, lerp(1.0, 1.05, smooth((t - 9.2)/2.4)), 540, 1000, t, 1)
    day_sky(ctx)
    setc(ctx, MUD2); ctx.rectangle(-800, 1000, 2700, 1500); ctx.fill()
    snow_ground(ctx, 1000)
    setc(ctx, MUD); ctx.rectangle(-800, 1060, 2700, 1500); ctx.fill()  # earth cut
    setc(ctx, MUD2)
    for k in range(20): ellipse(ctx, (k*277) % 1300 - 100, 1150 + (k*97) % 450, 40, 10); ctx.fill()
    setc(ctx, SNOW); ctx.rectangle(-800, 1000, 2700, 60); ctx.fill()
    trench_xsec(ctx, 190, 1000, 280, 320); trench_xsec(ctx, 890, 1000, 280, 320)
    tommy(ctx, 170, 1310, .45, dict(look=(1, -.2), la=(15, 10), ra=(150, 30), brow=.5))
    rifle(ctx, 250, 1240, .6, rot=.2)
    fritz(ctx, 910, 1310, .45, dict(look=(1, -.2), la=(15, 10), ra=(150, 30), brow=.5), flip=-1)
    rifle(ctx, 830, 1240, .6, rot=-.2)
    stake_wire(ctx, 380, 700, 1000, 80)
    if t > 9.76: big_card(ctx, 270, 700, 'БРИТАНЦЫ', 9.76, t, bg=hexc('#D9B44A'), size=52, rot=-.03)
    if t > 10.4: big_card(ctx, 830, 700, 'НЕМЦЫ', 10.4, t, bg=hexc('#C9CCC4'), size=56, rot=.03)
    if t > 11.08:
        k = back_out((t - 11.08)/.3); ctx.save(); ctx.translate(540, 880); ctx.scale(k, k)
        setc(ctx, RED); ctx.set_line_width(16); ctx.move_to(-230, 0); ctx.line_to(230, 0); ctx.stroke()
        for d in (-1, 1):
            ctx.move_to(d*260, 0); ctx.line_to(d*210, -36); ctx.line_to(d*210, 36); ctx.close_path(); ctx.fill()
        ctx.restore()
        big_card(ctx, 540, 300, 'СОВСЕМ РЯДОМ', 11.08, t, bg=YELLOW, size=80, rot=-.02)

def german_parapet(ctx, t, singing=False, t_trees=None, t_lit=None, n=2):
    night_sky(ctx, t)
    setc(ctx, hexc('#1E2B44')); ctx.rectangle(-800, 1100, 2700, 1300); ctx.fill()
    xs = (300, 780) if n == 2 else (190, 540, 890)
    outfits = (GER, GER2, GER3)
    for i, x in enumerate(xs):
        m = mtalk(t, 15.3, 16.35, 9 + i) if singing else 0
        fritz(ctx, x, 1440 if singing else 1560, .6, dict(look=(0, -.3) if singing else ((-.5, -.2) if i == 0 else (.5, -.2)), la=(15, 10), ra=(15, -10),
             mouth=.4 + m if singing else 0, brow=-.2 if singing else .3, lid=.3 if singing else 0), outfit=outfits[i % 3], stache=(i == 1))
    sandbags(ctx, -60, 1140, 1180, rows=5)
    setc(ctx, MUD2); ctx.rectangle(-800, 1468, 2700, 1200); ctx.fill()
    if t_trees is not None:
        for k, tx in enumerate((150, 540, 930) if n == 2 else (365, 715, 1060)):
            tk = t_trees + k*0.15
            if t >= tk:
                sc = back_out((t - tk)/.3)
                lit = 0 if t_lit is None else clamp((t - t_lit - k*0.1)/.25)
                ctx.save(); ctx.translate(tx, 1190); ctx.scale(sc, sc); ctx.translate(-tx, -1190)
                candle_tree(ctx, tx, 1190, .62, t, lit=lit); ctx.restore()

def s5(ctx, t):  # Christmas Eve: trees with candles on the German parapet
    cam(ctx, lerp(1.0, 1.08, smooth((t - 11.6)/3.35)), 540, 1050, t, 1)
    german_parapet(ctx, t, t_trees=13.45, t_lit=14.1)
    snowfall(ctx, t, 45, .7)
    big_card(ctx, 540, 260, 'СОЧЕЛЬНИК', 11.78, t, bg=WHITE, size=96, rot=-.03)
    if t > 13.6: big_card(ctx, 540, 450, 'ЁЛОЧКИ СО СВЕЧАМИ', 13.6, t, bg=YELLOW, size=66, rot=.02)

def s6(ctx, t):  # Germans sing Stille Nacht
    cam(ctx, lerp(1.08, 1.14, smooth((t - 14.95)/1.4)), 540, 1060, t, 1)
    german_parapet(ctx, t, singing=True, t_trees=0, t_lit=0, n=3)
    for k in range(4): note_float(ctx, 200 + k*230, 900, t, 15.1, k, col=WHITE)
    snowfall(ctx, t, 45, .7)
    if t > 15.42: big_card(ctx, 540, 300, '«ТИХАЯ НОЧЬ»', 15.42, t, bg=WHITE, size=90, rot=-.03)

def s7(ctx, t):  # British answer with their own song
    cam(ctx, lerp(1.06, 1.12, smooth((t - 16.35)/1.8)), 540, 1060, t, 1)
    night_sky(ctx, t, moon=False)
    setc(ctx, hexc('#1E2B44')); ctx.rectangle(-800, 1100, 2700, 1300); ctx.fill()
    for i, (x, o) in enumerate(((190, BRIT), (540, BRIT2), (890, BRIT3))):
        tommy(ctx, x, 1440, .6, dict(look=(0, -.3), la=(15, 10), ra=(15, -10), mouth=.4 + mtalk(t, 16.5, 18.2, 9 + i), lid=.3, brow=-.2), outfit=o)
    sandbags(ctx, -60, 1140, 1180, rows=5, col=hexc('#A8956A'), col2=hexc('#8E7C56'))
    setc(ctx, MUD2); ctx.rectangle(-800, 1468, 2700, 1200); ctx.fill()
    for k in range(4): note_float(ctx, 180 + k*240, 900, t, 16.5, k, col=YELLOW)
    snowfall(ctx, t, 45, .7)
    big_card(ctx, 540, 300, 'БРИТАНЦЫ ОТВЕЧАЮТ', 16.42, t, bg=YELLOW, size=68, rot=.02)

def s8(ctx, t):  # someone climbs out, without a rifle
    cam(ctx, lerp(1.0, 1.08, smooth((t - 18.15)/2.8)), 540, 1050, t, 1 + 6*bump(t, 20.04))
    night_sky(ctx, t)
    setc(ctx, hexc('#C9D3DE')); ctx.rectangle(-800, 1160, 2700, 1300); ctx.fill()
    stake_wire(ctx, -150, 1250, 1170, 80)
    rise = smooth((t - 18.4)/1.0)
    up = t > 19.3
    fritz(ctx, 540, lerp(1900, 1520, rise), .72, dict(look=(0, 0), la=(165, 20) if up else (40, 60), ra=(165, 20) if up else (40, 60),
          brow=.6, mouth=.2, smile=.5 if up else 0), outfit=GER2, stache=True)
    sandbags(ctx, -60, 1140, 1330, rows=4)
    setc(ctx, MUD2); ctx.rectangle(-800, 1560, 2700, 1200); ctx.fill()
    rifle(ctx, 880, 1320, .8, rot=1.45)
    candle_tree(ctx, 170, 1340, .55, t)
    snowfall(ctx, t, 45, .7)
    big_card(ctx, 540, 270, 'КТО-ТО ВЫЛЕЗАЕТ...', 18.6, t, bg=WHITE, size=70, rot=-.03)
    if t > 20.04: big_card(ctx, 540, 450, 'БЕЗ ВИНТОВКИ', 20.04, t, bg=YELLOW, size=80, rot=.02)

def s9(ctx, t):  # meeting in no man's land, handshake
    cam(ctx, lerp(1.0, 1.06, smooth((t - 20.95)/3.15)), 540, 1050, t, 1)
    day_sky(ctx); snow_ground(ctx, 1080)
    stake_wire(ctx, -150, 1250, 1090, 70)
    for (x, o, f) in ((120, BRIT3, 1), (980, GER3, -1)):  # background crowd
        (tommy if o is BRIT3 else fritz)(ctx, x, 1250, .38, dict(look=(f*.8, 0), la=(15, 10), ra=(150, 20), smile=.6), outfit=o, flip=f)
    for (x, o, f) in ((330, BRIT2, 1), (760, GER, -1)):
        (tommy if o is BRIT2 else fritz)(ctx, x, 1180, .3, dict(look=(f*.8, 0), la=(15, 10), ra=(15, -10), smile=.6), outfit=o, flip=f)
    u = smooth((t - 21.0)/2.2); walking = t < 23.2
    sh = t > 23.32
    lx = lerp(-60, 290, u); rx = lerp(1150, 807, u)
    ra = SHAKE(t) if sh else (20 + 20*math.sin(t*8), 10)
    tommy(ctx, lx, 1470, .7, dict(look=(.8, 0), la=(15 - 20*math.sin(t*8), 10), ra=ra, smile=.7 if sh else .2, run=t*8 if walking else 0))
    fritz(ctx, rx, 1470, .7, dict(look=(.8, 0), la=(15 - 20*math.sin(t*8), 10), ra=ra, smile=.7 if sh else .2, run=t*8 if walking else 0), flip=-1)
    big_card(ctx, 540, 270, 'НЕЙТРАЛЬНАЯ ПОЛОСА', 22.14, t, bg=WHITE, size=64, rot=-.02)
    if sh: big_card(ctx, 540, 450, 'ЖМУТ РУКИ!', 23.32, t, bg=YELLOW, size=80, rot=.03)

def s10(ctx, t):  # swapping cigarettes, chocolate, schnapps
    cam(ctx, lerp(1.0, 1.05, smooth((t - 24.1)/2.85)), 540, 1050, t, 1)
    day_sky(ctx); snow_ground(ctx, 1150)
    stake_wire(ctx, -150, 1250, 1160, 70)
    tommy(ctx, 230, 1560, .78, dict(look=(.8, -.4), la=(15, 10), ra=(110, 40), smile=.8, brow=.3), outfit=BRIT2)
    fritz(ctx, 850, 1560, .78, dict(look=(.8, -.4), la=(15, 10), ra=(110, 40), smile=.8, brow=.3), flip=-1, stache=True, outfit=GER2)
    for (tin, fn, x, y, r) in ((24.68, cigarettes, 300, 760, -.15), (25.5, chocolate, 560, 640, .1), (26.28, bottle, 800, 770, .15)):
        if t >= tin:
            k = back_out((t - tin)/.3); fn(ctx, x, y - 20*math.sin(t*3 + x), .9*k, r)
    snowfall(ctx, t, 30, .6)
    big_card(ctx, 540, 280, 'ОБМЕН!', 24.2, t, bg=WHITE, size=96, rot=-.03)

def s11(ctx, t):  # burying the fallen together
    cam(ctx, lerp(1.0, 1.05, smooth((t - 26.95)/1.45)), 540, 1050, t, 1)
    sky(ctx, hexc('#8E99A6'), hexc('#D6D6D2')); snow_ground(ctx, 1080)
    for (x, s) in ((260, .9), (540, 1.0), (820, .9)): wcross(ctx, x, 1250, s)
    bow = dict(look=(0, .8), lid=.5, la=(30, 60), ra=(30, 60), brow=-.3)
    tommy(ctx, 150, 1560, .62, bow, cap=False)
    tommy(ctx, 400, 1600, .62, bow, outfit=BRIT3, cap=False)
    fritz(ctx, 680, 1600, .62, bow, helmet=False, flip=-1)
    fritz(ctx, 930, 1560, .62, bow, outfit=GER3, helmet=False, flip=-1)
    snowfall(ctx, t, 40, .6)
    big_card(ctx, 540, 280, 'ВМЕСТЕ', 27.0, t, bg=WHITE, size=96, rot=-.02)

def s12(ctx, t):  # football, "3:2"
    cam(ctx, lerp(1.0, 1.06, smooth((t - 28.4)/3.95)), 540, 1050, t, 1 + 6*bump(t, 31.54))
    day_sky(ctx); snow_ground(ctx, 1050)
    kick = 29.2
    k = t > kick
    fritz(ctx, 760, 1540, .72, dict(look=(-.9, .4), la=(60, 30), ra=(40, 20), run=1.2 if k else -.6, smile=.6, brow=.4), flip=-1, outfit=GER3)
    tommy(ctx, 250, 1540, .66, dict(look=(.9, -.2), la=(70, 40), ra=(70, 40), mouth=.7 if t > 30.5 else .2, brow=.8), outfit=BRIT)
    if t < kick: bx, by = 620, 1510
    else:
        u = clamp((t - kick)/1.1); bx = lerp(620, 120, u); by = 1510 - 420*math.sin(math.pi*u) + 0*u
    ball(ctx, bx, by, 46, t*6 if t > kick else 0)
    if t > 31.54:
        for i, x in enumerate((900, 1010)):
            fritz(ctx, x, 1300, .42, dict(look=(-.5, -.3), la=(165, 20), ra=(165, 20), smile=.9), outfit=(GER, GER2)[i], flip=-1)
    snowfall(ctx, t, 30, .6)
    big_card(ctx, 540, 250, 'ФУТБОЛ!', 29.66, t, bg=WHITE, size=96, rot=-.03)
    scoreboard(ctx, 540, 610, 1.0, t, 31.54)

def s13(ctx, t):  # generals furious
    cam(ctx, lerp(1.06, 1.12, smooth((t - 32.35)/1.6)), 540, 1000, t, 3 + 10*bump(t, 33.34))
    hq(ctx)
    angry = t > 33.0
    pose = dict(look=(0, 0), la=(150, 40) if angry else (20, 10), ra=(150, 40) if angry else (20, 10), brow=-.9, mouth=.8 if angry else .3)
    person(ctx, 300, 1560, .74, GEN, pose); mous(ctx, 300, 1560, .74, hexc('#D8D2C8')); gen_cap(ctx, 300, 1560, .74)
    person(ctx, 790, 1560, .74, GENG, dict(pose, flip=-1)); mous(ctx, 790, 1560, .74, hexc('#D8D2C8'), up=1); pickel(ctx, 790, 1560, .74, -1, col=hexc('#2A2A2A'))
    if angry:
        steam(ctx, 300, 1560 - 680*.74 - 190, t, .6); steam(ctx, 790, 1560 - 680*.74 - 230, t, .6)
    big_card(ctx, 540, 250, 'ГЕНЕРАЛЫ', 32.5, t, bg=WHITE, size=90, rot=-.03)
    if t > 33.34: big_card(ctx, 540, 1240, 'В ЯРОСТИ!', 33.34, t, bg=RED, fg=WHITE, size=86, rot=.03)

def s14(ctx, t):  # next Christmas: forbidden
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.95)/2.35)), 540, 1000, t, 1 + 10*bump(t, 35.68))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    order_paper(ctx, 540, 1020, 1.05, -.03, t, 35.68)
    big_card(ctx, 540, 250, 'РОЖДЕСТВО 1915', 34.54, t, bg=YELLOW, size=80, rot=-.02)

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.3)/2.6)), 540, 1050, t, 1)
    night_sky(ctx, t); snow_ground(ctx, 1180)
    candle_tree(ctx, 540, 1260, 1.25, t)
    tommy(ctx, 230, 1480, .6, dict(look=(.6, -.3), la=(15, 10), ra=(15, -10), smile=.7))
    fritz(ctx, 850, 1480, .6, dict(look=(.6, -.3), la=(15, 10), ra=(15, -10), smile=.7), flip=-1)
    snowfall(ctx, t)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.38, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.0), (s2, 5.55), (s3, 9.2), (s4, 11.6), (s5, 14.95), (s6, 16.35), (s7, 18.15), (s8, 20.95), (s9, 24.1), (s10, 26.95), (s11, 28.4), (s12, 32.35), (s13, 33.95), (s14, 36.3), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
