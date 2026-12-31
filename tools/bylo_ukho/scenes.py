exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def jenkins(ctx, x, y, s, pose, hat=True, noear=False, flip=1):
    p = dict(pose); p['flip'] = flip
    if noear: p['noear'] = 1
    person(ctx, x, y, s, JENK, p)
    if hat: tricorne(ctx, x, y, s, flip=flip)

def fandino(ctx, x, y, s, pose, flip=1):
    p = dict(pose); p['flip'] = flip
    person(ctx, x, y, s, FAND, p); stache(ctx, x, y, s)
    tricorne(ctx, x, y, s, cockade=hexc('#B8282E'), flip=flip)

def spaniard(ctx, x, y, s, o, pose, flip=1):
    p = dict(pose); p['flip'] = flip
    person(ctx, x, y, s, o, p); tricorne(ctx, x, y, s, col=hexc('#2A2A30'), trim=hexc('#F1ECE0'), cockade=hexc('#B8282E'), flip=flip)

def king(ctx, x, y, s, pose):
    person(ctx, x, y, s, KING, pose); wig(ctx, x, y, s, long=True); crown(ctx, x, y, s)

def s1(ctx, t):  # hook: England started a war because of one ear 0-3.22
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.22)), 540, 1000, t, 1 + 9*bump(t, 2.8))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    flag_pole(ctx, 'uk', 800, 600, 150, t, pole=300)
    k = back_out((t - 2.8)/.4) if t > 2.8 else 0
    if k > 0:
        setc(ctx, (1, .9, .4, .3)); circle(ctx, 540, 860, 260*k); ctx.fill()
        ear(ctx, 540, 860, 2.0*k, 0.1*math.sin(t*3))
    for i, (sx, o, fl) in enumerate(((240, MP1, 1), (840, MP2, -1))):
        sh = (math.sin(t*9 + i) if t > 2.05 else 0)
        person(ctx, sx, 1560, .62, o, dict(flip=fl, look=(.6*fl, -.3), la=(25, 15), ra=(165, 30 + 20*sh) if t > 2.05 else (25, 15), brow=.9, mouth=mtalk(t, 1.3, 2.8)*.8))
        tricorne(ctx, sx, 1560, .62, flip=fl)
    if t > 1.36: big_card(ctx, 540, 230, 'ВОЙНА', 2.05, t, bg=RED, fg=WHITE, size=110, rot=-.03) if t > 2.05 else big_card(ctx, 540, 230, 'АНГЛИЯ', 1.36, t, bg=WHITE, size=100, rot=-.03)
    if t > 2.8: big_card(ctx, 540, 430, 'ИЗ-ЗА УХА?!', 2.8, t, bg=YELLOW, size=84, rot=.03)

def s2(ctx, t):  # Нет? Тогда слушайте 3.22-4.42
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.22)/1.2)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2F5A3A'), col=(1, .85, .45))
    lis = t > 3.67
    pose = dict(look=(-.6, -.2) if lis else (0, 0), la=(25, 15), ra=(165, 150) if lis else (110, 40), brow=.7, smile=.6 if lis else 0, mouth=0 if lis else .3)
    person(ctx, 540, 1480, .8, NARR, pose)
    big_card(ctx, 540, 260, 'НЕТ?', 3.25, t, bg=WHITE, size=110, rot=-.03) if t > 3.25 else None
    if lis: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 3.67, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # 1731, near Cuba 4.42-7.27
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.42)/2.85)), 540, 1000, t, 1)
    sky(ctx, hexc('#7CC0D8'), hexc('#F4E3B8'))
    setc(ctx, hexc('#FFE08A')); circle(ctx, 840, 420, 90); ctx.fill()
    clouds(ctx, t)
    sea(ctx, 1000, t)
    setc(ctx, hexc('#E3CF9A')); ellipse(ctx, 120, 1010, 520, 70); ctx.fill()
    setc(ctx, hexc('#6F9A55')); ellipse(ctx, 60, 990, 420, 80); ctx.fill()
    for (px, h, sc) in ((-60, 380, 1.0), (140, 300, .85), (330, 340, .9)):
        palm(ctx, px, 1000, h, t, sc)
    ship(ctx, lerp(820, 700, smooth((t - 4.42)/2.85)), 1330, .65, t, kind='uk', masts=2, flip=-1)
    tag_card(ctx, 110, 160, 860, '1731 ГОД', 'У БЕРЕГОВ КУБЫ', hexc('#2F4A6B'), 4.5, t, icon='⚓' if False else 'К')

def s4(ctx, t):  # Spanish patrol stops English ship "Rebecca" 7.27-10.44
    cam(ctx, lerp(1.0, 1.06, smooth((t - 7.27)/3.17)), 540, 1000, t, 1 + 7*bump(t, 8.07))
    sky(ctx, hexc('#7CC0D8'), hexc('#F4E3B8')); clouds(ctx, t)
    sea(ctx, 900, t)
    u = smooth((t - 7.27)/1.0)
    ship(ctx, 760, 1250, .6, t, kind='uk', masts=2, flip=-1, name='REBECCA' if t > 9.39 else None)
    ship(ctx, lerp(-300, 250, u), 1180, .52, t, kind='es', masts=2, ph=1.3)
    if t > 7.27: big_card(ctx, 540, 230, 'ИСПАНСКИЙ ПАТРУЛЬ', 7.3, t, bg=hexc('#B8282E'), fg=WHITE, size=56, rot=-.03)
    if t > 8.07: bubble(ctx, 280, 640, 'СТОЯТЬ!', 8.07, t, size=72, tail=(1, 1))
    if t > 9.39: big_card(ctx, 680, 410, '«РЕБЕККА»', 9.39, t, bg=YELLOW, size=80, rot=.03)

def s5(ctx, t):  # captain Robert Jenkins 10.44-11.45
    cam(ctx, lerp(1.04, 1.1, smooth((t - 10.44)/1.0)), 540, 1000, t, 1)
    deck(ctx, t)
    jenkins(ctx, 540, 1640, .78, dict(look=(.3, -.1), la=(25, 15), ra=(150, 40), smile=.6, brow=.2))
    tag_card(ctx, 110, 160, 860, 'КАПИТАН', 'РОБЕРТ ДЖЕНКИНС', hexc('#2F4A7A'), 10.5, t, icon='Д')

def s6(ctx, t):  # searching for contraband 11.45-12.46
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.45)/1.0)), 540, 1000, t, 1 + 4*bump(t, 11.8))
    deck(ctx, t)
    barrel(ctx, 140, 1380, .9, open_=True); crate(ctx, 950, 1380, .9, lid=.5*smooth((t - 11.6)/.3))
    dig = math.sin(t*12)
    spaniard(ctx, 360, 1640, .55, SPAN1, dict(look=(-.8, .5), la=(95, 30 + 15*dig), ra=(8, 5), brow=.8, mouth=.3), flip=1)
    spaniard(ctx, 730, 1640, .55, SPAN2, dict(look=(-.8, .5), la=(95, 30 - 15*dig), ra=(8, 5), brow=.8, mouth=.3), flip=-1)
    qmark(ctx, 540, 700, 200, t, 11.9)
    big_card(ctx, 540, 260, 'КОНТРАБАНДА?', 11.74, t, bg=WHITE, fg=RED, size=80, rot=-.02) if t > 11.74 else None

def s7(ctx, t):  # Fandiño cuts off Jenkins' ear 12.46-15.54
    cut = t > 15.05
    cam(ctx, lerp(1.0, 1.1, smooth((t - 12.46)/3.08)), 540, 1050, t, 1 + 14*bump(t, 15.05))
    deck(ctx, t)
    # Jenkins on the right, facing left
    jpose = dict(look=(.8, 0) if not cut else (-.3, -.4), la=(25, 15), ra=(25, 15) if not cut else (165, 150), brow=.5 if not cut else 1,
                 mouth=.2 if not cut else .9, sweat=t > 14.05)
    jenkins(ctx, 790, 1640, .66, jpose, flip=-1, noear=cut)
    # Fandiño on the left, facing right, sword raised then slashing
    if t < 14.05: sa = 0.3
    elif t < 15.05: sa = lerp(0.3, -0.9, smooth((t - 14.05)/0.6))
    else: sa = lerp(-0.9, 1.6, smooth((t - 15.05)/0.15))
    ra = (175, 10) if t < 15.05 else (90, 0)
    fandino(ctx, 300, 1640, .66, dict(look=(.8, -.1), la=(25, 15), ra=ra, brow=1, mouth=mtalk(t, 13.5, 14.5)*.4, smile=.4 if cut else 0))
    hx, hy = hand(1, ra, 300, 1640, .66)
    cutlass(ctx, hx, hy, .9, sa)
    if cut:
        u = clamp((t - 15.05)/.45)
        ear(ctx, lerp(720, 420, u), lerp(1150, 760, u) + 400*(u - .5)**2 - 100, .7, u*8)
        if t < 15.25:
            setc(ctx, (1, 1, 1, .9*(1 - (t - 15.05)/.2))); ctx.set_line_width(30); ctx.move_to(520, 900); ctx.line_to(860, 1250); ctx.stroke()
    if t > 13.53: tag_card(ctx, 110, 160, 860, 'КОМАНДИР', 'ФАНДИНЬО', hexc('#B8282E'), 13.53, t, icon='Ф')
    if cut: big_card(ctx, 540, 470, 'ЧИК!', 15.05, t, bg=YELLOW, size=100, rot=-.05)

def s8(ctx, t):  # "Tell your king the same will happen to him!" 15.54-17.66
    cam(ctx, lerp(1.04, 1.1, smooth((t - 15.54)/2.12)), 540, 1000, t, 1 + 6*bump(t, 16.55))
    deck(ctx, t)
    ra = (128, 5)
    fandino(ctx, 330, 1660, .72, dict(look=(.5, -.2), la=(110, 40), ra=ra, brow=1, mouth=mtalk(t, 15.54, 17.62)*.9))
    hx, hy = hand(1, ra, 330, 1660, .72)
    ear(ctx, hx + 30, hy - 50, .8, 0.2)
    bubble(ctx, 680, 300, 'ПЕРЕДАЙ\nКОРОЛЮ!', 15.6, t, size=70, tail=(-1, 1))
    if t > 16.55:
        k = back_out((t - 16.55)/.35)
        ctx.save(); ctx.translate(780, 740); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, .25)); circle(ctx, 8, 12, 220); ctx.fill()
        setc(ctx, hexc('#F3E6C4')); circle(ctx, 0, 0, 220); ctx.fill()
        ctx.save(); circle(ctx, 0, 0, 210); ctx.clip()
        king(ctx, 0, 560, .62, dict(look=(-.3, -.3), la=(165, 150), ra=(165, 150), brow=1, mouth=.8, sweat=True))
        ctx.restore(); ctx.restore()
        tag = 'КОРОЛЬ ГЕОРГ II'
        big_card(ctx, 870, 1010, tag, 16.6, t, bg=WHITE, size=40)

def s9(ctx, t):  # seven years passed 17.66-18.7
    cam(ctx, lerp(1.04, 1.1, smooth((t - 17.66)/1.04)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#4A3A5A'), col=(1, .85, .45))
    yr = 1731 + min(7, int(max(0, t - 17.9)/0.08))
    calendar(ctx, 540, 900, 1.0, str(yr))
    if t > 18.02: big_card(ctx, 540, 280, 'ПРОШЛО 7 ЛЕТ', 18.02, t, bg=YELLOW, size=80, rot=-.02)

def s10(ctx, t):  # parliament argues: war with Spain? 18.7-20.52
    cam(ctx, lerp(1.0, 1.06, smooth((t - 18.7)/1.82)), 540, 1000, t, 1 + 5*bump(t, 19.21))
    commons(ctx, t)
    for i, (mx, o) in enumerate(((140, MP1), (400, MP2), (680, MP3), (940, MP4))):
        up = t > 19.21 and i % 2 == (int(t*2.5) % 2)
        fl = 1 if mx < 540 else -1
        mp(ctx, mx, 1500 - (60 if up else 0), .5, o, dict(flip=fl, look=(.7*fl, -.2), la=(25, 15), ra=(160, 40) if up else (40, 60), brow=1 if up else .4, mouth=mtalk(t, 19.2, 20.5) if up else .05))
    bench(ctx, 1300)
    tag_card(ctx, 110, 160, 860, 'ЛОНДОН', 'ПАРЛАМЕНТ', hexc('#2F5A3E'), 18.75, t, icon='П')
    if t > 19.52:
        k = back_out((t - 19.52)/.35)
        ctx.save(); ctx.translate(540, 640); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, .25)); rrect(ctx, -250, -150, 510, 330, 30); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -260, -160, 510, 330, 30); ctx.fill()
        ctext(ctx, -5, -80, 'ВОЕВАТЬ С', 58, INK)
        setc(ctx, (0, 0, 0, .15)); ctx.rectangle(-157, -27, 230, 138); ctx.fill()
        spain_flag(ctx, -160, -30, 230, 138)
        ctext(ctx, 160, 85, '?', 140, RED)
        ctx.restore()

def s11(ctx, t):  # who do they bring in? Jenkins! 20.52-22.32
    cam(ctx, lerp(1.0, 1.08, smooth((t - 20.52)/1.8)), 540, 1000, t, 1 + 6*bump(t, 21.73))
    commons(ctx, t)
    k = smooth((t - 20.9)/0.6)
    door(ctx, 340, 640, 400, 760, k)
    if t < 21.73:
        setc(ctx, (0.1, 0.08, 0.07, 0.9*k)); circle(ctx, 540, 900, 110); ctx.fill(); rrect(ctx, 430, 1000, 220, 400, 60); ctx.fill()
        qmark(ctx, 540, 600, 220, t, 20.87)
    else:
        jenkins(ctx, 540, 1640, .7, dict(look=(0, -.1), la=(25, 15), ra=(25, 15), brow=.6, mouth=.1), noear=True)
        big_card(ctx, 540, 280, 'ДЖЕНКИНС!', 21.73, t, bg=YELLOW, size=96, rot=-.03)
    for i, (mx, o) in enumerate(((60, MP1), (1020, MP3))):
        fl = 1 if mx < 540 else -1
        mp(ctx, mx, 1560, .5, o, dict(flip=fl, look=(.8*fl, 0), la=(25, 15), ra=(40, 60), brow=.8, mouth=.5 if t > 21.73 else 0))
    bench(ctx, 1380, x0=-300, x1=260); bench(ctx, 1380, x0=820, x1=1400)

def s12(ctx, t):  # legend: with the ear in a jar 22.32-23.65
    cam(ctx, lerp(1.04, 1.12, smooth((t - 22.32)/1.33)), 540, 1000, t, 1 + 6*bump(t, 23.26))
    rays(ctx, t, base=hexc('#5A3A22'), col=(1, .85, .45))
    ra = (125, 10)
    jenkins(ctx, 330, 1700, .74, dict(look=(.8, -.3), la=(25, 15), ra=ra, smile=.5, brow=.4), noear=True)
    hx, hy = hand(1, ra, 330, 1700, .74)
    lift = smooth((t - 22.5)/.5)
    jar(ctx, hx + 90, hy + 60 - 60*lift, 1.0, t, glow=1.0 if t > 23.26 else 0.0)
    big_card(ctx, 540, 250, 'ПО ЛЕГЕНДЕ', 22.35, t, bg=WHITE, size=72, rot=-.02)
    if t > 23.26: big_card(ctx, 540, 430, 'УХО В БАНКЕ!', 23.26, t, bg=YELLOW, size=80, rot=.03)

def s13(ctx, t):  # MPs in fury 23.65-24.5
    cam(ctx, lerp(1.06, 1.12, smooth((t - 23.65)/.85)), 540, 1000, t, 4 + 6*bump(t, 24.08))
    commons(ctx, t)
    setc(ctx, (0.85, 0.2, 0.15, 0.18)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    for i, (mx, o) in enumerate(((140, MP1), (400, MP2), (680, MP3), (940, MP4))):
        jump = abs(math.sin(t*10 + i))*40
        fl = 1 if mx < 540 else -1
        mp(ctx, mx, 1500 - jump, .5, o, dict(flip=fl, look=(0, -.3), la=(170, 20 + 30*math.sin(t*12 + i)), ra=(170, 20 + 30*math.sin(t*12 + i + 1)), brow=1, mouth=.9, skin=hexc('#E88A6F')))
    bench(ctx, 1300)
    if t > 24.08: big_card(ctx, 540, 300, 'ЯРОСТЬ!', 24.08, t, bg=RED, fg=WHITE, size=100, rot=-.03)

def s14(ctx, t):  # 1739: war begins 24.5-26.93
    cam(ctx, lerp(1.0, 1.06, smooth((t - 24.5)/2.43)), 540, 1000, t, 1 + 10*bump(t, 26.15) + 5*bump(t, 25.3))
    sky(ctx, hexc('#9AA6B6'), hexc('#E9D2B0')); clouds(ctx, t)
    sea(ctx, 950, t)
    ship(ctx, 200, 1230, .55, t, kind='uk', masts=3, fire=(t - 25.3) % 1.4 if t > 25.3 else -1)
    ship(ctx, 880, 1180, .5, t, kind='es', masts=3, flip=-1, ph=2, fire=(t - 25.9) % 1.4 if t > 25.9 else -1)
    for (bx, tt) in ((560, 26.15), (420, 25.6), (700, 26.5)):
        if t > tt: boom_fx(ctx, bx, 1050, ((t - tt) % 1.2)/1.0, r=90)
    if t > 24.6: big_card(ctx, 540, 250, '1739', 24.6, t, bg=WHITE, size=110, rot=-.03)
    if t > 26.15: big_card(ctx, 540, 450, 'ВОЙНА!', 26.15, t, bg=RED, fg=WHITE, size=100, rot=.03)

def s15(ctx, t):  # its name: War of Jenkins' Ear 26.93-29.42
    cam(ctx, lerp(1.0, 1.08, smooth((t - 26.93)/2.49)), 540, 960, t, 1 + 8*bump(t, 28.6))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .85, .45))
    k = back_out((t - 27.1)/.4)
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-.04); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, .3)); rrect(ctx, -380, -520, 780, 1040, 24); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -390, -530, 780, 1040, 24); ctx.fill()
    ctext(ctx, 0, -400, 'ВОЙНА', 120, RED)
    ctext(ctx, 0, -270, 'ЗА УХО', 110, INK)
    ear(ctx, 0, -20, 1.6*(1 + .25*bump(t, 28.6, .3)), 0.1*math.sin(t*4))
    ctext(ctx, 0, 330, 'ДЖЕНКИНСА', 96, RED)
    setc(ctx, INK); ctx.rectangle(-330, 370, 660, 8); ctx.fill()
    ctext(ctx, 0, 450, '1739 – 1748', 60, INK)
    ctx.restore()

def s16(ctx, t):  # 9 years and it ended with nothing 29.42-32.68
    cam(ctx, lerp(1.0, 1.06, smooth((t - 29.42)/3.26)), 540, 1000, t, 1 + 6*bump(t, 31.02))
    rays(ctx, t, base=hexc('#3E5A6E'), col=(1, .85, .45))
    flag_pole(ctx, 'uk', 150, 620, 200, t, pole=420)
    flag_pole(ctx, 'es', 740, 620, 200, t, pole=420, ph=1)
    shrug = t > 31.02
    pose = dict(look=(0, -.2), la=(70, -100) if shrug else (25, 15), ra=(70, -100) if shrug else (25, 15), brow=.8 if shrug else .5, mouth=.4 if shrug else .1)
    person(ctx, 280, 1620, .62, MP2, pose); tricorne(ctx, 280, 1620, .62)
    spaniard(ctx, 800, 1620, .62, SPAN1, pose, flip=-1)
    if t < 31.02:
        yr = 1739 + min(9, int(max(0, t - 29.6)/0.09))
        big_card(ctx, 540, 260, str(yr), 29.5, t, bg=WHITE, size=110)
        if t > 29.89: big_card(ctx, 540, 450, '9 ЛЕТ', 29.89, t, bg=YELLOW, size=90, rot=.03)
    else:
        big_card(ctx, 540, 260, 'ИТОГ: НИЧЕГО', 31.02, t, bg=RED, fg=WHITE, size=80, rot=-.02)
        if t > 31.51: big_card(ctx, 540, 450, 'ВСЁ КАК БЫЛО', 31.51, t, bg=YELLOW, size=74, rot=.02)

def s17(ctx, t):  # except Jenkins: still without an ear 32.68-34.62
    cam(ctx, lerp(1.04, 1.12, smooth((t - 32.68)/1.94)), 540, 1050, t, 1)
    deck(ctx, t, sky_top=hexc('#E59A6A'), sky_bot=hexc('#F4D9A8'))
    jenkins(ctx, 540, 1660, .8, dict(look=(-.4, .2), la=(25, 15), ra=(165, 150) if t > 33.53 else (25, 15), brow=1, mouth=.4, sweat=True), noear=True)
    if t > 33.6: qmark(ctx, 820, 760, 160, t, 33.6)
    big_card(ctx, 540, 250, 'А ДЖЕНКИНС...', 32.7, t, bg=WHITE, size=72, rot=-.02)
    if t > 34.32: big_card(ctx, 540, 430, 'БЕЗ УХА', 34.32, t, bg=YELLOW, size=88, rot=.03)

def s18(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.05, smooth((t - 34.62)/1.8)), 540, 1000, t, 1)
    sky(ctx, hexc('#7CC0D8'), hexc('#F4E3B8')); clouds(ctx, t)
    sea(ctx, 1000, t)
    ship(ctx, 860, 1230, .45, t, kind='uk', masts=2, flip=-1)
    ra = (125, 10)
    jenkins(ctx, 300, 1700, .72, dict(look=(.5, -.2), la=(70, -100), ra=ra, smile=.7, brow=.3), noear=True)
    hx, hy = hand(1, ra, 300, 1700, .72)
    jar(ctx, hx + 90, hy + 60, .85, t)
    big_card(ctx, 540, 260, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.65, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.22), (s2, 4.42), (s3, 7.27), (s4, 10.44), (s5, 11.45), (s6, 12.46), (s7, 15.54), (s8, 17.66), (s9, 18.7),
      (s10, 20.52), (s11, 22.32), (s12, 23.65), (s13, 24.5), (s14, 26.93), (s15, 29.42), (s16, 32.68), (s17, 34.62), (s18, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
