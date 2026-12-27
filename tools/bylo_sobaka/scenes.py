exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: a war because of a dog?
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.44)), 540, 1000, t, 1 + 8*bump(t, 2.9))
    mountains(ctx); clouds(ctx, t)
    dog(ctx, 540 + math.sin(t*2)*20, 1640, 1.15, t, sit=True, look=0.3)
    big_card(ctx, 540, 260, 'ИЗ-ЗА СОБАКИ', 1.7, t, bg=WHITE, size=84, rot=-.03)
    if t > 2.9: big_card(ctx, 540, 450, 'ВОЙНА?!', 2.9, t, bg=RED, fg=WHITE, size=96, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.44)/1.26)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3E5A4A'), col=(1, .85, .45))
    person(ctx, 540, 1800, .85, GREEK, dict(look=(-.6, -.2), la=(25, 15), ra=(165, 150) if t > 4.1 else (110, 40), brow=.7, smile=.6))
    cap(ctx, 540, 1800, .85)
    big_card(ctx, 540, 260, 'НЕТ?', 3.5, t, bg=WHITE, size=110, rot=-.03)
    if t > 4.1: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.1, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # October 1925, border of Greece and Bulgaria
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.7)/4.1)), 540, 1000, t, 1)
    mountains(ctx); clouds(ctx, t)
    border_line(ctx, 540, 1250, 2200)
    if t > 7.54: signpost(ctx, 470, 1420, 'ГРЕЦИЯ', hexc('#2F5A8E'), flip=-1, s=1.1)
    if t > 8.1: signpost(ctx, 610, 1420, 'БОЛГАРИЯ', GREEN, flip=1, s=1.1)
    big_card(ctx, 540, 260, 'ОКТЯБРЬ', 4.75, t, bg=WHITE, size=100, rot=-.03)
    if t > 5.6: big_card(ctx, 540, 450, '1925 ГОД', 5.6, t, bg=YELLOW, size=90, rot=.02)

def s4(ctx, t):  # legend: Greek soldier's dog runs off
    cam(ctx, lerp(1.0, 1.06, smooth((t - 8.82)/3.0)), 540, 1050, t, 1)
    mountains(ctx); clouds(ctx, t)
    border_line(ctx, 900, 1250, 2200)
    sentry_box(ctx, 140, 1560, .8, stripe=hexc('#2F5A8E'))
    run = t > 11.3
    person(ctx, 380, 1860, .72, GREEK, dict(look=(.8, 0), brow=.8 if run else 0, mouth=.6 if run else .05, la=(15, 10), ra=(70, 60) if run else (15, -10), sweat=run))
    cap(ctx, 380, 1860, .72)
    rifle(ctx, 290, 1520, .9, -.15)
    dx = 0 if not run else (t - 11.3)*900
    dog(ctx, 640 + dx, 1905, .6, t, run=1.0 if run else 0, look=0.5)
    big_card(ctx, 540, 260, 'ЛЕГЕНДА', 9.5, t, bg=WHITE, size=100, rot=-.03)
    if run: big_card(ctx, 540, 450, 'ПЁС СБЕЖАЛ!', 11.34, t, bg=YELLOW, size=80, rot=.02)

def s5(ctx, t):  # soldier runs after the dog across the border
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.8)/2.7)), 540, 1000, t, 1 + 6*bump(t, 13.9))
    mountains(ctx); clouds(ctx, t)
    k = (t - 11.8)/2.72
    bx = 640 - k*500
    border_line(ctx, bx, 1250, 2200)
    signpost(ctx, bx - 70, 1420, 'ГРЕЦИЯ', hexc('#2F5A8E'), flip=-1, s=.9)
    signpost(ctx, bx + 70, 1420, 'БОЛГАРИЯ', GREEN, flip=1, s=.9)
    dog(ctx, 820, 1905 - abs(math.sin(t*14))*10, .58, t, run=1.0, look=-0.5)
    y = 1860 - abs(math.sin(t*10))*16
    person(ctx, 360, y, .66, GREEK, dict(run=t*10, look=(.7, 0), brow=.6, mouth=.7, la=(60, 30), ra=(150, 20)))
    cap(ctx, 360, y, .66)
    if t > 13.9: big_card(ctx, 540, 260, 'ЧЕРЕЗ ГРАНИЦУ!', 13.9, t, bg=WHITE, size=80, rot=-.03)

def s6(ctx, t):  # Bulgarian sentry fires
    cam(ctx, lerp(1.04, 1.1, smooth((t - 14.52)/1.64)), 540, 1050, t, 1 + 14*bump(t, 15.44))
    mountains(ctx, top=hexc('#B8A27A'), bot=hexc('#F1D8A8'))
    sentry_box(ctx, 900, 1560, .85, stripe=GREEN)
    shot = t > 15.44
    person(ctx, 500, 1860, .8, BULG, dict(look=(.8, 0), brow=.8, mouth=.5 if shot else .05, flip=-1, la=(80, 40), ra=(60, 60)))
    cap(ctx, 500, 1860, .8, col=hexc('#4C5A50'), band=RED, flip=-1)
    rifle(ctx, 420, 1440, 1.0, -1.45)
    flash(ctx, 50, 1395, 140, clamp(1 - (t - 15.44)/0.3) if shot else 0)
    tag_card(ctx, 60, 280, 680, 'БОЛГАРСКИЙ', 'ЧАСОВОЙ', GREEN, 14.6, t, icon='Б')
    if shot: big_card(ctx, 600, 640, 'БАХ!', 15.44, t, bg=RED, fg=WHITE, size=110, rot=.03)

def s7(ctx, t):  # Greece is furious: ultimatum
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.16)/4.4)), 540, 1050, t, 1 + 8*bump(t, 16.2))
    hq(ctx)
    person(ctx, 300, 1880, .78, GENERAL, dict(look=(.6, -.2), brow=1.0, mouth=mtalk(t, 16.2, 20.4), la=(15, 10), ra=(150, 40) if (t % 1.2) < .6 else (120, 60), stache=True))
    cap(ctx, 300, 1880, .78, col=hexc('#5E5A30'), band=RED)
    k = back_out((t - 17.3)/.4) if t > 17.3 else 0
    scroll(ctx, 770, 1250, .7, 'УЛЬТИМАТУМ', ['ИЗВИНЕНИЯ' if t > 18.2 else '', 'ДЕНЬГИ' if t > 18.8 else ''], rot=.06, k=k)
    big_card(ctx, 540, 260, 'ЯРОСТЬ!', 16.2, t, bg=RED, fg=WHITE, size=100, rot=-.03)
    if t > 19.36:
        kk = back_out((t - 19.36)/.35); ctx.save(); ctx.translate(810, 560); ctx.scale(kk, kk)
        clock(ctx, 0, 0, 150, t); ctx.restore()
        big_card(ctx, 760, 790, '48 ЧАСОВ', 19.36, t, bg=YELLOW, size=64, rot=.03)

def s8(ctx, t):  # Greek troops enter Bulgaria, march on Petrich
    cam(ctx, lerp(1.0, 1.07, smooth((t - 20.56)/3.9)), 540, 1000, t, 1 + 3*abs(math.sin(t*6)))
    mountains(ctx); clouds(ctx, t)
    setc(ctx, hexc('#E9D9B0'))
    for i, (hx, hh) in enumerate(((760, 120), (870, 160), (980, 110))):
        ctx.rectangle(hx, 1180 - hh, 100, hh); ctx.fill()
    setc(ctx, hexc('#8E3B36'))
    for (hx, hh) in ((760, 120), (870, 160), (980, 110)):
        ctx.move_to(hx - 10, 1180 - hh); ctx.line_to(hx + 50, 1180 - hh - 50); ctx.line_to(hx + 110, 1180 - hh); ctx.close_path(); ctx.fill()
    march = (t - 20.56)*120
    for row, (y, s) in enumerate(((1560, .42), (1720, .52), (1900, .62))):
        for i in range(4):
            x = -120 + i*300*s/.52 + march*(1 + row*.2) - row*80
            if x > 1200: continue
            yy = y - abs(math.sin(t*8 + i + row))*10
            out = GREEK if (i + row) % 2 else GREEK2
            person(ctx, x, yy, s, out, dict(run=t*8 + i + row, look=(.6, 0), la=(30, 20), ra=(170, 10)))
            cap(ctx, x, yy, s)
            hx, hy = hand(1, (170, 10), x, yy, s)
            rifle(ctx, hx, hy + 60*s, s*1.1, .15)
    tag_card(ctx, 60, 280, 760, 'ГРЕЧЕСКИЕ ВОЙСКА', 'В БОЛГАРИИ', hexc('#2F5A8E'), 20.9, t, icon='!')
    if t > 23.88: big_card(ctx, 540, 560, 'НА ПЕТРИЧ!', 23.88, t, bg=YELLOW, size=84, rot=.02)

def s9(ctx, t):  # Bulgaria complains to the League of Nations
    cam(ctx, lerp(1.0, 1.07, smooth((t - 24.48)/2.26)), 540, 1050, t, 1)
    palace(ctx)
    k = (t - 24.48)/2.26
    x = 160 + k*260; y = 1880 - abs(math.sin(t*9))*14
    person(ctx, x, y, .7, DIPLO2, dict(run=t*9, look=(.6, -.1), brow=.7, mouth=mtalk(t, 24.5, 26.6), la=(30, 20), ra=(150, 40), sweat=True))
    tophat(ctx, x, y, .7)
    hx, hy = hand(1, (150, 40), x, y, .7)
    ctx.save(); ctx.translate(hx, hy - 30); ctx.rotate(.2)
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -60, -80, 120, 150, 8); ctx.fill()
    setc(ctx, (.3, .3, .3, 1))
    for i in range(4): ctx.rectangle(-40, -50 + i*30, 80, 8); ctx.fill()
    ctx.restore()
    big_card(ctx, 540, 260, 'ЖАЛОБА', 24.6, t, bg=WHITE, size=100, rot=-.03)
    if t > 26.1: big_card(ctx, 540, 450, 'ЛИГА НАЦИЙ', 26.1, t, bg=YELLOW, size=84, rot=.02)

def s10(ctx, t):  # and do you know what happened?
    cam(ctx, lerp(1.05, 1.12, smooth((t - 26.74)/1.4)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2E2A40'), col=(.8, .7, 1))
    dog(ctx, 540, 1700, 1.0, t, sit=True, look=-0.4)
    qmark(ctx, 820, 1000, 260, t, 26.9, col=YELLOW)
    big_card(ctx, 540, 300, 'ЧТО СЛУЧИЛОСЬ?', 26.9, t, bg=WHITE, size=76, rot=-.03)

def s11(ctx, t):  # League orders: STOP!
    cam(ctx, lerp(1.04, 1.1, smooth((t - 28.14)/1.62)), 540, 1000, t, 1 + 10*bump(t, 29.2))
    palace(ctx)
    stop = t > 29.2
    person(ctx, 540, 1880, .85, DIPLO, dict(look=(0, .1), brow=1.0 if stop else .3, mouth=mtalk(t, 28.2, 29.6), la=(15, 10), ra=(175, 0) if stop else (60, 60)))
    tophat(ctx, 540, 1880, .85)
    tag_card(ctx, 60, 280, 680, 'ЛИГА', 'ПРИКАЗАЛА', hexc('#2F4A6B'), 28.2, t, icon='Л')
    if stop: big_card(ctx, 540, 660, 'СТОП!', 29.2, t, bg=RED, fg=WHITE, size=130, rot=.03)

def s12(ctx, t):  # Greeks turned back home
    cam(ctx, lerp(1.0, 1.06, smooth((t - 29.76)/1.14)), 540, 1000, t, 1)
    mountains(ctx); clouds(ctx, t)
    back = (t - 29.76)*300
    for i, (x0, s, y) in enumerate(((620, .5, 1700), (860, .6, 1860), (380, .55, 1780))):
        x = x0 - back; yy = y - abs(math.sin(t*8 + i))*10
        person(ctx, x, yy, s, GREEK if i % 2 else GREEK2, dict(run=t*8 + i, look=(.6, 0), flip=-1, la=(30, 20), ra=(30, 20), sweat=True, brow=-.3))
        cap(ctx, x, yy, s, flip=-1)
    big_card(ctx, 540, 260, 'ДОМОЙ!', 29.9, t, bg=WHITE, size=110, rot=-.03)

def s13(ctx, t):  # Greece pays £45,000
    cam(ctx, lerp(1.0, 1.07, smooth((t - 30.9)/3.36)), 540, 1050, t, 1 + 8*bump(t, 32.76))
    hq(ctx)
    pay = t > 32.06
    person(ctx, 300, 1880, .78, GENERAL, dict(look=(.6, .3), brow=-.5, mouth=.4 if pay else .05, la=(15, 10), ra=(70, 40), stache=True, sweat=pay))
    cap(ctx, 300, 1880, .78, col=hexc('#5E5A30'), band=RED)
    moneybag(ctx, 780, 1400, .95)
    for i in range(int(clamp((t - 32.2)/1.2)*7)):
        coin(ctx, 640 + (i % 4)*90, 1450 - (i//4)*30, 36)
    big_card(ctx, 540, 260, 'ПЛАТИТ ГРЕЦИЯ', 31.3, t, bg=WHITE, size=80, rot=-.03)
    if t > 32.76: big_card(ctx, 540, 450, '£45 000', 32.76, t, bg=YELLOW, size=100, rot=.02)

def s14(ctx, t):  # what happened to the dog? nobody knows
    cam(ctx, lerp(1.0, 1.07, smooth((t - 34.26)/2.56)), 540, 1000, t, 1)
    mountains(ctx, top=hexc('#E0A07A'), bot=hexc('#F4DDB0')); clouds(ctx, t)
    border_line(ctx, 540, 1250, 2200)
    signpost(ctx, 470, 1420, 'ГРЕЦИЯ', hexc('#2F5A8E'), flip=-1, s=.9)
    signpost(ctx, 610, 1420, 'БОЛГАРИЯ', GREEN, flip=1, s=.9)
    dog(ctx, 560, 1440, .85, t, sit=True, look=math.sin(t*1.5))
    qmark(ctx, 840, 900, 200, t, 34.4, col=YELLOW)
    big_card(ctx, 540, 260, 'А СОБАКА?', 34.5, t, bg=WHITE, size=96, rot=-.03)
    if t > 35.56: big_card(ctx, 540, 450, 'НЕ ЗНАЕТ НИКТО', 35.56, t, bg=YELLOW, size=70, rot=.02)

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.82)/1.8)), 540, 1000, t, 1)
    mountains(ctx); clouds(ctx, t)
    person(ctx, 330, 1860, .7, GREEK, dict(look=(.5, -.2), smile=.7, la=(15, 10), ra=(150, 30)))
    cap(ctx, 330, 1860, .7)
    dog(ctx, 720, 1860, .75, t, sit=True, look=-0.6)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.9, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.44), (s2, 4.7), (s3, 8.82), (s4, 11.8), (s5, 14.52), (s6, 16.16), (s7, 20.56), (s8, 24.48), (s9, 26.74), (s10, 28.14),
      (s11, 29.76), (s12, 30.9), (s13, 34.26), (s14, 36.82), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
