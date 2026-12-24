exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: the king suspects his coffee
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.7)), 540, 1000, t, 1 + 9*bump(t, 4.18))
    throne_room(ctx, t)
    throne(ctx, 540, 1420, .9)
    sus = t > 3.0
    king(ctx, 540, 1760, .78, dict(look=(.8, .3) if sus else (0, 0), la=(15, 10), ra=(40, 100), brow=.8 if sus else 0, mouth=.3 if sus else 0, smile=0 if sus else .5))
    hx, hy = hand(1, (40, 100), 540, 1760, .78)
    cup(ctx, hx + 10, hy + 20, .7, t=t)
    if t > 4.18:
        k = back_out((t - 4.18)/.3); ctx.save(); ctx.translate(hx + 10, hy - 200); ctx.scale(k, k); skull(ctx, 0, 0, .9); ctx.restore()
    big_card(ctx, 540, 260, 'КОФЕ — ЯД?!', 4.18 if t > 4.18 else 99, t, bg=YELLOW, size=100, rot=-.03)
    if t > 1.4: big_card(ctx, 540, 440 if t > 4.18 else 300, 'ШВЕДСКИЙ КОРОЛЬ', 1.4, t, bg=WHITE, size=64, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.7)/1.5)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#5A3A2E'), col=(1, .85, .45))
    ear = t > 5.28
    person(ctx, 540, 1560, .85, GUARD, dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3))
    big_card(ctx, 540, 260, 'НЕТ?', 4.8, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 5.4, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # Sweden, 18th century
    cam(ctx, lerp(1.0, 1.08, smooth((t - 6.2)/2.0)), 540, 1000, t, 1)
    swe_town(ctx, t)
    swe_flag(ctx, 120, 520, 1.0, t)
    for i, (x, o, ph) in enumerate(((300, GUEST2, 0), (560, MAN1, 1), (820, GUEST3, 2))):
        person(ctx, x + math.sin(t*1.5 + ph)*20, 1800, .55, o, dict(look=(.3*(1 - i), 0), smile=.5, run=t*3 + ph))
    big_card(ctx, 600, 260, 'ШВЕЦИЯ', 6.36, t, bg=YELLOW, size=100, rot=-.03)
    if t > 7.2: big_card(ctx, 600, 450, 'XVIII ВЕК', 7.2, t, bg=WHITE, size=80, rot=.02)

def s4(ctx, t):  # Gustav III hated coffee
    cam(ctx, lerp(1.0, 1.08, smooth((t - 8.2)/2.7)), 540, 1000, t, 1 + 7*bump(t, 9.92))
    throne_room(ctx, t)
    throne(ctx, 540, 1420, .9)
    angry = t > 9.62
    king(ctx, 540, 1760, .78, dict(look=(.7, .2) if angry else (0, 0), la=(15, 10), ra=(90, 20) if angry else (15, -10), brow=-.6 if angry else 0, mouth=.45 if angry else 0, smile=0 if angry else .4))
    table(ctx, 870, 1320, 300)
    cup(ctx, 870, 1320, .8, t=t)
    xmark(ctx, 870, 1250, 80, back_out((t - 9.92)/.3) if t > 9.92 else 0)
    tag_card(ctx, 40, 110, 560, 'КОРОЛЬ', 'ГУСТАВ III', hexc('#2F4A8E'), 8.62, t, icon='III')
    if t > 9.92: big_card(ctx, 760, 420, 'ТЕРПЕТЬ НЕ МОГ', 9.92, t, bg=RED, fg=WHITE, size=60, rot=.03)

def s5(ctx, t):  # legend: an experiment
    cam(ctx, lerp(1.0, 1.06, smooth((t - 10.9)/2.6)), 540, 1000, t, 1 + 8*bump(t, 12.98))
    throne_room(ctx, t)
    king(ctx, 330, 1760, .74, dict(look=(.8, -.2), la=(15, 10), ra=(160, 30) if t > 12.3 else (15, -10), smile=.7, brow=.3))
    k = smooth((t - 12.3)/.5)
    if t > 12.3: scroll(ctx, 780, 900, .8*k + .01, .05, [('ОПЫТ', RED, 90), ('КОФЕ', INK, 60), ('ИЛИ ЧАЙ?', INK, 60)])
    big_card(ctx, 540, 250, 'ПО ЛЕГЕНДЕ', 11.64, t, bg=WHITE, size=80, rot=-.03)
    qmark(ctx, 960, 560, 160, t, 12.98)

def s6(ctx, t):  # twins sentenced to death
    cam(ctx, lerp(1.08, 1.16, smooth((t - 13.5)/2.3)), 540, 1150, t, 1 + 7*bump(t, 15.26))
    dungeon(ctx)
    scared = t > 15.26
    for x in (380, 700):
        person(ctx, x, 1760, .7, PRIS1, dict(look=(.2 if x < 500 else -.2, 0), la=(15, 10), ra=(15, -10), brow=.8 if scared else .2, mouth=.45 if scared else .1, sweat=scared))
    bars(ctx, 180, 900, 560, 1500, 8)
    big_card(ctx, 540, 250, 'БЛИЗНЕЦЫ', 13.88, t, bg=YELLOW, size=96, rot=-.03)
    if t > 15.26: big_card(ctx, 540, 430, 'ПРИГОВОР: КАЗНЬ', 15.26, t, bg=RED, fg=WHITE, size=64, rot=.02)

def s7(ctx, t):  # commuted to life
    cam(ctx, lerp(1.06, 1.12, smooth((t - 15.8)/1.5)), 540, 1080, t, 1)
    dungeon(ctx)
    for x in (300, 780):
        person(ctx, x, 1760, .7, PRIS1, dict(look=(.5 if x < 500 else -.5, -.3), la=(150, 30), ra=(150, 30), smile=.8, brow=.5))
    k = smooth((t - 15.9)/.4)
    scroll(ctx, 540, 820, .75*k + .01, -.04, [('УКАЗ', RED, 80), ('ВМЕСТО КАЗНИ —', INK, 44), ('ПОЖИЗНЕННОЕ', INK, 50)])
    if t > 16.6: big_card(ctx, 540, 250, 'ПОЖИЗНЕННОЕ', 16.6, t, bg=YELLOW, size=88, rot=-.03)

def s8(ctx, t):  # twin 1: three pots of coffee a day
    cam(ctx, lerp(1.12, 1.2, smooth((t - 17.3)/3.0)), 540, 1200, t, 1 + 7*bump(t, 19.24))
    dungeon(ctx)
    drink = t > 18.18
    ra = (120, 160) if drink else (15, -10)
    person(ctx, 300, 1760, .72, PRIS1, dict(look=(.5, -.2), la=(15, 10), ra=ra, lid=.3 if drink else 0, brow=.3, smile=0 if drink else .3, mouth=.1))
    if drink:
        hx, hy = hand(1, ra, 300, 1760, .72); cup(ctx, hx + 20, hy + 30, .55)
    table(ctx, 760, 1260, 460)
    for i in range(3):
        if t > 19.24 + i*.12:
            k = back_out((t - 19.24 - i*.12)/.3); ctx.save(); ctx.translate(620 + i*140, 1260); ctx.scale(k, k); coffeepot(ctx, 0, 0, .62); ctx.restore()
    big_card(ctx, 540, 250, 'УСЛОВИЕ', 17.54, t, bg=WHITE, size=90, rot=-.03)
    if t > 19.24: big_card(ctx, 540, 440, '3 КОФЕЙНИКА В ДЕНЬ', 19.24, t, bg=hexc('#6E4428'), fg=WHITE, size=60, rot=.02)

def s9(ctx, t):  # twin 2: three pots of tea
    cam(ctx, lerp(1.12, 1.2, smooth((t - 20.35)/1.7)), 540, 1200, t, 1 + 6*bump(t, 21.02))
    dungeon(ctx)
    ra = (120, 160)
    person(ctx, 780, 1760, .72, PRIS1, dict(look=(-.5, -.2), la=(15, 10), ra=ra, flip=-1, lid=.3, smile=0, mouth=.1))
    hx, hy = hand(1, ra, 780, 1760, .72, flip=-1); cup(ctx, hx - 20, hy + 30, .55, liquid=hexc('#B8742A'))
    table(ctx, 330, 1260, 460)
    for i in range(3):
        if t > 21.02 + i*.12:
            k = back_out((t - 21.02 - i*.12)/.3); ctx.save(); ctx.translate(190 + i*140, 1260); ctx.scale(k, k); teapot(ctx, 0, 0, .55); ctx.restore()
    big_card(ctx, 540, 250, 'А ДРУГОЙ', 20.44, t, bg=WHITE, size=90, rot=-.03)
    if t > 21.02: big_card(ctx, 540, 440, '3 ЧАЙНИКА ЧАЯ', 21.02, t, bg=GREEN, fg=WHITE, size=66, rot=.02)

def s10(ctx, t):  # two doctors watching
    cam(ctx, lerp(1.12, 1.18, smooth((t - 22.05)/1.65)), 540, 1200, t, 1)
    dungeon(ctx)
    for i, (x, o) in enumerate(((290, DOCA), (790, DOCB))):
        person(ctx, x, 1760, .72, o, dict(look=(.6 if i == 0 else -.6, .2), hat='doctor', la=(15, 10), ra=(110, 60), brow=.5, mouth=mtalk(t, 22.2 + i*.4, 23.0 + i*.4)))
        hx, hy = hand(1, (110, 60), x, 1760, .72)
        ctx.save(); ctx.translate(hx, hy - 40); ctx.rotate(.15); setc(ctx, hexc('#F3E6C4')); ctx.rectangle(-50, -70, 100, 130); ctx.fill()
        setc(ctx, hexc('#8C7E66'))
        for k in range(4): ctx.rectangle(-36, -50 + k*28, 72, 8); ctx.fill()
        ctx.restore()
    big_card(ctx, 540, 250, 'СЛЕДЯТ', 22.16, t, bg=WHITE, size=90, rot=-.03)
    if t > 22.9: big_card(ctx, 540, 430, '2 ДОКТОРА', 22.9, t, bg=YELLOW, size=80, rot=.02)

def s11(ctx, t):  # who died first?
    cam(ctx, lerp(1.04, 1.12, smooth((t - 23.7)/1.3)), 540, 980, t, 1 + 8*bump(t, 24.5))
    rays(ctx, t, base=hexc('#3A2E4A'), col=(1, .85, .45))
    coffeepot(ctx, 330, 1200, 1.3); teapot(ctx, 760, 1200, 1.2)
    big_card(ctx, 540, 300, 'КТО УМЕР', 23.82, t, bg=WHITE, size=96, rot=-.03)
    if t > 24.5: big_card(ctx, 540, 500, 'ПЕРВЫМ?', 24.5, t, bg=RED, fg=WHITE, size=100, rot=.03)

def s12(ctx, t):  # first both doctors
    cam(ctx, lerp(1.0, 1.06, smooth((t - 25.0)/1.35)), 540, 1000, t, 1 + 6*bump(t, 25.66))
    sky(ctx, hexc('#8E9CB0'), hexc('#D9CDB4'))
    grass(ctx, 1300)
    for i, x in enumerate((330, 750)):
        if t > 25.1 + i*.3:
            k = back_out((t - 25.1 - i*.3)/.3); ctx.save(); ctx.translate(x, 1420); ctx.scale(k, k); gravestone(ctx, 0, 0, 1.0, 'ДОКТОР', hat='doctor'); ctx.restore()
    big_card(ctx, 540, 260, 'СНАЧАЛА', 25.02, t, bg=WHITE, size=90, rot=-.03)
    if t > 25.66: big_card(ctx, 540, 440, 'ОБА ДОКТОРА', 25.66, t, bg=YELLOW, size=80, rot=.02)

def s13(ctx, t):  # masked ball, 1792
    shot = 29.52
    cam(ctx, lerp(1.04, 1.12, smooth((t - 26.35)/4.6)), 540, 1100, t, 1 + 14*bump(t, shot, .5))
    ballroom(ctx, t)
    after = t > shot
    for i, (x, o, ph) in enumerate(((800, GUEST1, 0), (950, GUEST2, 2))):
        if after: person(ctx, x, 1700, .5, o, dict(look=(-.8, 0), la=(160, 140), ra=(160, 140), brow=.9, mouth=.6))
        else: dancer(ctx, x, 1700, .5, o, t, ph, smile=.6, mouth=0)
        masque(ctx, x, 1700, .5, (RED, hexc('#2F6BA8'))[i])
    if after: king(ctx, 620, 1760, .7, dict(look=(-.8, 0), la=(150, 130), ra=(150, 130), brow=1.0, mouth=.7, sweat=True), mask=True)
    else:
        bob = abs(math.sin(t*6.5))*20; ctx.save(); ctx.translate(0, -bob)
        king(ctx, 620, 1760, .7, dance_pose(t, 1, smile=.7, mouth=0), mask=True); ctx.restore()
    if t > 28.6:  # cloaked masked figure with a pistol
        cx = lerp(-150, 170, smooth((t - 28.6)/.6))
        person(ctx, cx, 1700, .5, CLOAK, dict(look=(1, 0), la=(15, 10), ra=(90, 0), brow=-.7))
        masque(ctx, cx, 1700, .5, RED)
        hx, hy = hand(1, (90, 0), cx, 1700, .5); pistol(ctx, hx, hy, .6)
        if after: smoke_puff(ctx, hx + 70, hy + 30, min(.7, (t - shot)*1.2))
    if not after: confetti(ctx, t)
    big_card(ctx, 540, 250, '1792 ГОД', 27.86, t, bg=WHITE, size=90, rot=-.03)
    if t > 30.14: big_card(ctx, 540, 430, 'БАЛ-МАСКАРАД', 30.14, t, bg=RED, fg=WHITE, size=72, rot=.02)

def s14(ctx, t):  # tea twin died first, at 83
    cam(ctx, lerp(1.06, 1.14, smooth((t - 31.0)/4.3)), 540, 1150, t, 1 + 7*bump(t, 32.88))
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8')); clouds(ctx, t)
    grass(ctx, 1300)
    if t > 32.88:
        k = back_out((t - 32.88)/.3); ctx.save(); ctx.translate(330, 1460); ctx.scale(k, k); gravestone(ctx, 0, 0, 1.0, 'ЧАЙ', icon='tea'); ctx.restore()
    ra = (120, 160)
    person(ctx, 770, 1760, .7, OLD1, dict(look=(-.6, -.1), la=(15, 10), ra=ra, flip=-1, lid=.35, smile=0, mouth=.1))
    hx, hy = hand(1, ra, 770, 1760, .7, flip=-1); cup(ctx, hx - 20, hy + 30, .55, t=t)
    big_card(ctx, 540, 250, 'ПЕРВЫМ УМЕР...', 31.86, t, bg=WHITE, size=72, rot=-.03)
    if t > 32.88: big_card(ctx, 540, 430, 'ЛЮБИТЕЛЬ ЧАЯ!', 32.88, t, bg=GREEN, fg=WHITE, size=76, rot=.02)
    if t > 34.04: big_card(ctx, 330, 640, 'В 83 ГОДА', 34.04, t, bg=YELLOW, size=64, rot=-.04)

def s15(ctx, t):  # Swedes today — big coffee lovers
    cam(ctx, lerp(1.06, 1.12, smooth((t - 35.3)/2.7)), 540, 1080, t, 1 + 6*bump(t, 36.96))
    cafe(ctx, t)
    for i, (x, o) in enumerate(((210, MOD1), (540, MOD2), (870, MOD3))):
        fl = 1 if i < 2 else -1
        ra = (40, 100) if (i == 1 or t > 36.96) else (15, -10)
        person(ctx, x, 1800, .66, o, dict(look=(.3 - .3*i, -.1), la=(15, 10), ra=ra, smile=.8, flip=fl))
        if ra[0] == 40:
            hx, hy = hand(1, ra, x, 1800, .66, flip=fl); cup(ctx, hx + 6*fl, hy + 18, .5, t=t + i)
    table(ctx, 540, 1560, 1000)
    for k, x in enumerate((300, 780)): cup(ctx, x, 1560, .45, t=t + k)
    bun(ctx, 440, 1550, .9); bun(ctx, 640, 1550, .9)
    big_card(ctx, 540, 600, 'ШВЕЦИЯ СЕГОДНЯ', 35.4, t, bg=WHITE, size=64, rot=-.03)
    if t > 36.96: big_card(ctx, 540, 780, 'КОФЕМАНЫ!', 36.96, t, bg=YELLOW, size=90, rot=.03)

def s16(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 38.0)/2.0)), 540, 1000, t, 1)
    throne_room(ctx, t)
    throne(ctx, 540, 1420, .9)
    king(ctx, 540, 1760, .78, dict(look=(.8, .3), la=(15, 10), ra=(40, 100), brow=-.6, mouth=.0, sweat=True))
    hx, hy = hand(1, (40, 100), 540, 1760, .78)
    cup(ctx, hx + 10, hy + 20, .7, t=t)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 38.06, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.7), (s2, 6.2), (s3, 8.2), (s4, 10.9), (s5, 13.5), (s6, 15.8), (s7, 17.3), (s8, 20.35), (s9, 22.05), (s10, 23.7), (s11, 25.0), (s12, 26.35), (s13, 31.0), (s14, 35.3), (s15, 38.0), (s16, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
