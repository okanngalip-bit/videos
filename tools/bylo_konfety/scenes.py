exec(open('props.py').read())
exec(open('kprops.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def _h(i, k): return (math.sin(i*12.9898 + k*78.233)*43758.5453) % 1

def drops(ctx, t, t0, n, seed=1, s=.7, x0=-60, x1=1140, y0=-200, speed=160, ystop=None, loop=False):
    for i in range(n):
        x = x0 + (x1 - x0)*_h(i, seed); ph = _h(i, seed + 17)
        if loop:
            y = -150 + ((t - t0)*speed + ph*1700) % 1700
        else:
            dt = t - t0 - ph*1.4
            if dt < 0: continue
            y = y0 + dt*speed
        parachute(ctx, x, y, s*(0.8 + 0.4*_h(i, seed + 3)), t, i)

def s1(ctx, t):  # hook: American pilot bombed Berlin... with candy
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.55)), 540, 1000, t, 1 + 8*bump(t, 3.82))
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    ruins(ctx, 1500)
    plane_side(ctx, lerp(-300, 760, t/4.55), 640, .95, t)
    if t > 3.82: drops(ctx, t, 3.82, 7, seed=2, s=.75, x0=150, x1=900, y0=560, speed=260)
    big_card(ctx, 540, 260, 'БЕРЛИН', 2.7, t, bg=WHITE, size=100, rot=-.03)
    if t > 3.82: big_card(ctx, 540, 440, 'КОНФЕТАМИ?!', 3.82, t, bg=YELLOW, size=78, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.55)/1.6)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3E5A4A'), col=(1, .85, .45))
    ear = t > 5.3
    person(ctx, 540, 1700, .85, KIDS[0], dict(hair=None, look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40),
                                              brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3))
    big_card(ctx, 540, 260, 'НЕТ?', 4.72, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 5.3, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # 1948
    cam(ctx, lerp(1.0, 1.07, smooth((t - 6.2)/2.3)), 540, 1000, t, 1)
    sky(ctx, hexc('#A9B8C4'), hexc('#E6DCC4'))
    ruins(ctx, 1450)
    for i, x in enumerate((240, 540, 840)):
        person(ctx, x, 1880, .55, (MAN1, LADY2, MAN3)[i], dict(look=(0, -.3), brow=-.4, la=(15, 10), ra=(15, -10), blink=(t*2 + i) % 3 < .08))
    big_card(ctx, 540, 300, '1948 ГОД', 6.34, t, bg=WHITE, size=110, rot=-.03)
    big_card(ctx, 540, 490, 'ЗАПАДНЫЙ БЕРЛИН', 7.1, t, bg=hexc('#26262C'), fg=WHITE, size=60, rot=.02)

def s4(ctx, t):  # Soviets block all roads into West Berlin
    cam(ctx, lerp(1.0, 1.08, smooth((t - 8.5)/2.4)), 540, 1050, t, 1 + 10*bump(t, 8.9))
    road_scene(ctx, t)
    k = smooth((t - 8.75)/.3)
    for x in (190, 890): sovsoldier(ctx, x, 1880, .6, dict(look=(0, .1), ra=(15, -10), la=(15, 10)))
    barrier(ctx, 300, 1450, 560, k)
    for i, (x, t0) in enumerate(((540, 9.0), (330, 9.2), (750, 9.4))):
        if t > t0: no_sign(ctx, x, 1150 - i % 2*40, 70, back_out((t - t0)/.3))
    big_card(ctx, 540, 260, 'БЛОКАДА', 8.9, t, bg=RED, fg=WHITE, size=110, rot=-.03)
    if t > 9.86: big_card(ctx, 540, 450, 'ВСЕ ДОРОГИ ЗАКРЫТЫ', 9.86, t, bg=WHITE, size=56, rot=.02)

def s5(ctx, t):  # food only by plane
    cam(ctx, lerp(1.0, 1.07, smooth((t - 10.85)/2.15)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    ruins(ctx, 1650)
    k = (t - 10.85)/2.15
    for i, (y, s, d) in enumerate(((620, .7, 0), (900, .55, 260), (1140, .45, 520))):
        x = lerp(-450 - d, 1500 - d, k*0.6 + 0.2)
        plane_side(ctx, x, y, s, t + i)
        crate(ctx, x - 40*s, y + 140*s, .6*s)
    big_card(ctx, 540, 260, 'ЕДА', 11.02, t, bg=WHITE, size=100, rot=-.03)
    if t > 12.18: big_card(ctx, 540, 440, 'ТОЛЬКО САМОЛЁТАМИ', 12.18, t, bg=YELLOW, size=60, rot=.02)

def s6(ctx, t):  # pilot Gail Halvorsen
    cam(ctx, lerp(1.05, 1.12, smooth((t - 13.0)/1.4)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#3A5A7A'), col=(1, .9, .6))
    pilot(ctx, 540, 1880, .9, dict(look=(.2, -.1), mouth=mtalk(t, 99, 99), ra=(150, 150), smile=.6))
    tag_card(ctx, 90, 300, 900, 'ПИЛОТ США', 'ГЕЙЛ ХАЛВОРСЕН', NAVY, 13.4, t, col2=RED)
    if t > 13.4:
        k = back_out((t - 13.4)/0.35); ctx.save(); ctx.identity_matrix(); ctx.translate(540, 390); ctx.scale(k, k); ctx.translate(-540, -390)
        star(ctx, 175, 390, 38, WHITE); ctx.restore()

def s7(ctx, t):  # sees 30 kids at the airfield fence and gives them all he has
    cam(ctx, lerp(1.0, 1.07, smooth((t - 14.4)/3.8)), 540, 1050, t, 1)
    airfield(ctx, t, ground=1150)
    plane_side(ctx, 760, 1080, .55, 0)
    for i in range(6):
        x = 120 + i*168; jump = abs(math.sin(t*6 + i))*12 if t > 15.88 else 0
        kid(ctx, x, 1560 - (i % 2)*30 - jump, .4, i, dict(look=(0, -.3), smile=.5 if t > 15.88 else 0, mouth=.3, la=(15, 10),
                                                         ra=(160, 20) if t > 15.88 and i % 2 else (15, -10), flip=1 if i < 3 else -1))
    fence(ctx, 1080, 1560, t)
    if t > 16.8:
        pilot(ctx, 150, 2000, .72, dict(look=(.7, -.3), ra=(100, 10), la=(15, 10), smile=.6))
        gum(ctx, hand(1, (100, 10), 150, 2000, .72)[0], hand(1, (100, 10), 150, 2000, .72)[1] - 10, .35, -.2)
    big_card(ctx, 540, 260, 'ЗАБОР АЭРОДРОМА', 14.84, t, bg=WHITE, size=64, rot=-.03)
    if t > 15.88: big_card(ctx, 540, 440, '30 ДЕТЕЙ', 15.88, t, bg=YELLOW, size=90, rot=.02)

def s8(ctx, t):  # two sticks of gum; kids split them into tiny pieces
    cam(ctx, lerp(1.05, 1.12, smooth((t - 18.15)/3.0)), 540, 1000, t, 1 + 6*bump(t, 18.34))
    rays(ctx, t, base=hexc('#5A3A30'), col=(1, .85, .5))
    if t < 19.3:
        k = back_out((t - 18.34)/.35) if t > 18.34 else 0
        if k > 0:
            ctx.save(); ctx.translate(540, 900); ctx.scale(k, k)
            setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 260); ctx.fill()
            gum(ctx, 0, -50, 1.5, -.1); gum(ctx, 0, 70, 1.5, .08)
            ctx.restore()
        big_card(ctx, 540, 300, '2 ЖВАЧКИ', 18.34, t, bg=YELLOW, size=100, rot=-.03)
    else:
        for i, x in enumerate((230, 540, 850)):
            kid(ctx, x, 1880, .62, i + 1, dict(look=(.5 if i == 0 else -.5 if i == 2 else 0, .4), smile=.6, la=(60, 80), ra=(60, 80)))
            for j in range(3):
                gum(ctx, x - 40 + j*40 + math.sin(t*5 + j + i)*4, 1690 + (j % 2)*16, .32, j*.4)
        big_card(ctx, 540, 300, 'КРОШЕЧНЫЕ', 20.1, t, bg=WHITE, size=96, rot=-.03)
        if t > 20.5: big_card(ctx, 540, 480, 'КУСОЧКИ', 20.5, t, bg=YELLOW, size=90, rot=.02)

def s9(ctx, t):  # promise: tomorrow I'll drop more
    cam(ctx, lerp(1.0, 1.07, smooth((t - 21.2)/2.4)), 540, 1050, t, 1)
    airfield(ctx, t, ground=1150)
    pilot(ctx, 540, 1880, .78, dict(look=(0, -.2), mouth=mtalk(t, 21.3, 23.4), ra=(150, 60) if t > 22.22 else (15, -10), smile=0, brow=.3))
    big_card(ctx, 540, 260, 'ОБЕЩАНИЕ', 21.5, t, bg=WHITE, size=96, rot=-.03)
    bubble(ctx, 540, 560, 'ЗАВТРА СБРОШУ ЕЩЁ!', 22.22, t, size=58, col=RED, tail=(1, 1))

def s10(ctx, t):  # how to know my plane? I'll wiggle my wings
    wig = t > 24.96
    cam(ctx, lerp(1.0, 1.06, smooth((t - 23.6)/2.5)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    ruins(ctx, 1700)
    roll = math.sin((t - 24.96)*7)*0.32 if wig else 0
    plane_front(ctx, 540, 820 + math.sin(t*2)*10, .8, t, roll)
    for i, x in enumerate((150, 930)):
        kid(ctx, x, 1880, .5, i + 3, dict(look=(.6 if i == 0 else -.6, -.7), flip=1 if i == 0 else -1, smile=.7 if wig else 0, mouth=0 if wig else .4,
                                          la=(15, 10), ra=(165 + math.sin(t*10)*15, 10) if wig else (15, -10)))
    bubble(ctx, 540, 280, 'КАК УЗНАТЬ САМОЛЁТ?', 23.64, t, size=54, tail=(-1, 1))
    if wig: big_card(ctx, 540, 470, 'ПОКАЧАЮ КРЫЛЬЯМИ!', 25.08, t, bg=YELLOW, size=62, rot=.02)

def s11(ctx, t):  # tied sweets to handkerchiefs: parachutes
    cam(ctx, lerp(1.04, 1.1, smooth((t - 26.0)/3.1)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3A5A7A'), col=(1, .9, .6))
    if t < 28.12:
        k = smooth((t - 26.3)/.8)
        setc(ctx, hexc('#FBF8F0')); ctx.save(); ctx.translate(540, 900); ctx.rotate(.1)
        rrect(ctx, -230, -230, 460, 460, 20); ctx.fill()
        setc(ctx, (0.85, 0.3, 0.25, 0.55)); ctx.set_line_width(14); rrect(ctx, -200, -200, 400, 400, 14); ctx.stroke()
        ctx.restore()
        candy(ctx, 540, lerp(500, 900, k), 2.2, .1)
        big_card(ctx, 540, 260, 'СЛАДОСТИ', 26.6, t, bg=YELLOW, size=90, rot=-.03)
        if t > 27.5: big_card(ctx, 540, 1350, 'НОСОВЫЕ ПЛАТКИ', 27.5, t, bg=WHITE, size=64, rot=.02)
    else:
        k = back_out((t - 28.12)/.4)
        ctx.save(); ctx.translate(540, 760); ctx.scale(k, k); parachute(ctx, 0, 0, 3.0, t); ctx.restore()
        drops(ctx, t, 28.5, 5, seed=5, s=.6, x0=80, x1=1000, y0=200, speed=200)
        big_card(ctx, 540, 260, 'ПАРАШЮТИКИ!', 28.54, t, bg=GREEN, fg=WHITE, size=86, rot=-.03)

def s12(ctx, t):  # pilot was afraid he'd be punished
    cam(ctx, lerp(1.08, 1.0, smooth((t - 29.1)/1.6)), 540, 1000, t, 1 + 3*bump(t, 30.22))
    rays(ctx, t, base=hexc('#4A3A50'), col=(.8, .7, 1))
    pilot(ctx, 540, 1880, .9, dict(look=(-.6, .2), brow=-.9, sweat=True, smile=0, mouth=.4, la=(150, 150), ra=(150, 150)))
    qmark(ctx, 220, 900, 170, t, 29.5, col=RED); qmark(ctx, 860, 860, 170, t, 29.8, col=RED)
    big_card(ctx, 540, 260, 'НАКАЖУТ?', 30.22, t, bg=WHITE, size=110, rot=-.03)

def s13(ctx, t):  # but the command said: do more!
    cam(ctx, lerp(1.0, 1.07, smooth((t - 30.7)/2.2)), 540, 1050, t, 1 + 10*bump(t, 32.1))
    office(ctx)
    yes = t > 32.1
    general(ctx, 330, 1840, .7, dict(look=(.7, 0), mouth=mtalk(t, 31.7, 32.9), ra=(150, 20) if yes else (15, -10), smile=.5 if yes else 0))
    pilot(ctx, 790, 1840, .62, dict(flip=-1, look=(-.6, 0), brow=-.5 if not yes else .4, sweat=not yes, smile=.7 if yes else 0, mouth=0 if yes else .3))
    big_card(ctx, 540, 260, 'КОМАНДОВАНИЕ', 30.92, t, bg=WHITE, size=80, rot=-.03)
    if yes: grawlix(ctx, 540, 560, .85, t, 32.1, txt='ДЕЛАЙ БОЛЬШЕ!', tail=(-1, 1), col=GREEN, rot=-.03)

def s14(ctx, t):  # during the blockade: 23 tons of sweets
    cam(ctx, lerp(1.0, 1.08, smooth((t - 32.85)/3.5)), 540, 1000, t, 1 + 6*bump(t, 34.64))
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    ruins(ctx, 1650)
    k = (t - 32.85)/3.5
    for i, (y, s, d) in enumerate(((560, .6, 0), (820, .5, 420), (1040, .42, 800))):
        plane_side(ctx, lerp(-350 - d, 1500 - d, k*0.7 + 0.25), y, s, t + i)
    drops(ctx, t, 33.0, 12, seed=3, s=.55, y0=600, speed=180)
    big_card(ctx, 540, 260, 'БЛОКАДА', 33.32, t, bg=hexc('#26262C'), fg=WHITE, size=86, rot=-.03)
    if t > 34.64: big_card(ctx, 540, 440, '23 ТОННЫ СЛАДОСТЕЙ', 34.64, t, bg=YELLOW, size=58, rot=.02)

def s15(ctx, t):  # and 250 000 parachutes
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.3)/2.0)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    ruins(ctx, 1500)
    drops(ctx, t, 34.0, 22, seed=7, s=.5, speed=140, loop=True)
    for i, x in enumerate((180, 420, 660, 900)):
        jump = abs(math.sin(t*6 + i*1.3))*30
        kid(ctx, x, 1880 - jump, .42, i, dict(look=(0, -.8), smile=.7, la=(165, 10), ra=(165, 10)))
    big_card(ctx, 540, 260, '250 000', 36.46, t, bg=WHITE, size=110, rot=-.03)
    if t > 37.66: big_card(ctx, 540, 450, 'ПАРАШЮТИКОВ', 37.66, t, bg=GREEN, fg=WHITE, size=72, rot=.02)

def s16(ctx, t):  # kids named him Uncle Wiggly Wings
    cam(ctx, lerp(1.0, 1.06, smooth((t - 38.3)/2.4)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    ruins(ctx, 1700)
    plane_front(ctx, 540, 900, .7, t, math.sin(t*7)*0.3)
    for i, x in enumerate((160, 920)):
        kid(ctx, x, 1880, .5, i + 1, dict(look=(.6 if i == 0 else -.6, -.7), flip=1 if i == 0 else -1, smile=.7, la=(15, 10), ra=(165 + math.sin(t*10 + i)*15, 10)))
    big_card(ctx, 540, 260, 'ДЯДЯ', 39.44, t, bg=WHITE, size=100, rot=-.03)
    if t > 39.76: big_card(ctx, 540, 450, 'КАЧАЙ-КРЫЛОМ', 39.76, t, bg=YELLOW, size=80, rot=.02)

def s17(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 40.65)/2.0)), 540, 1000, t, 1)
    airfield(ctx, t, ground=1150)
    drops(ctx, t, 39.0, 9, seed=9, s=.45, speed=120, loop=True)
    pilot(ctx, 540, 1880, .62, dict(look=(0, -.1), smile=.7, ra=(150, 30), la=(15, 10)))
    for i, x in enumerate((180, 900)):
        kid(ctx, x, 1880, .42, i + 4, dict(look=(.6 if i == 0 else -.6, -.2), flip=1 if i == 0 else -1, smile=.7, la=(15, 10), ra=(150, 30)))
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 40.76, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.55), (s2, 6.2), (s3, 8.5), (s4, 10.85), (s5, 13.0), (s6, 14.4), (s7, 18.2), (s8, 21.2), (s9, 23.55), (s10, 26.0),
      (s11, 29.1), (s12, 30.7), (s13, 32.85), (s14, 36.3), (s15, 38.3), (s16, 40.65), (s17, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
