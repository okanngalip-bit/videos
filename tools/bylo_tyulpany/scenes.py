exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def dutchman(ctx, x, y, s, out, pose, hat=True, ruff_=True):
    person(ctx, x, y, s, out, pose)
    if ruff_: ruff(ctx, x, y, s)
    if hat: capotain(ctx, x, y, s)

def sailor(ctx, x, y, s, pose):
    person(ctx, x, y, s, SAILOR, pose)
    stripes(ctx, x, y, s)
    # redraw arms/head over stripes
    person(ctx, x, y, s, dict(SAILOR, kind='none', top=(0, 0, 0, 0), sleeve=SAILOR['top'], belt=None), pose)
    knitcap(ctx, x, y, s)

def s1(ctx, t):  # hook: a bulb outweighs a house
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.95)), 540, 1000, t, 1 + 8*bump(t, 4.3))
    sky(ctx, hexc('#9CC3D6'), hexc('#F3E6C4'))
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1500, 2700, 1000); ctx.fill()
    tilt = lerp(0.0, 0.22, smooth((t - 3.0)/0.8))
    pans = scale_beam(ctx, 540, 900, 0.82, tilt)
    (lx, ly), (rx, ry) = pans
    bulb(ctx, lx, ly + 8, 0.62)
    mini_house(ctx, rx, ry + 8, 0.58)
    big_card(ctx, 540, 260, 'ОДНА ЛУКОВИЦА', 2.1, t, bg=WHITE, size=80, rot=-.03)
    if t > 4.3: big_card(ctx, 540, 450, 'ДОРОЖЕ ДОМА?!', 4.3, t, bg=RED, fg=WHITE, size=84, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.95)/2.0)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3E5A4A'), col=(1, .85, .45))
    ra = (150, 10) if t > 6.08 else (100, 30)
    dutchman(ctx, 540, 1800, .85, MERCH, dict(look=(-.6, -.2), la=(25, 15), ra=ra, brow=.7, smile=.6))
    hx, hy = hand(1, ra, 540, 1800, .85)
    tulip(ctx, hx, hy + 40, .55, col=RED)
    big_card(ctx, 540, 260, 'НЕТ?', 5.4, t, bg=WHITE, size=110, rot=-.03)
    if t > 6.08: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 6.08, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # Holland, winter 1637
    cam(ctx, lerp(1.0, 1.07, smooth((t - 6.95)/3.75)), 540, 1050, t, 1)
    canal_town(ctx, t)
    for i, (x0, out) in enumerate(((200, MERCH2), (760, LADYD))):
        x = x0 + math.sin(t*1.5 + i)*50 + (t - 6.95)*(40 if i else -30)
        person(ctx, x, 1880, .6, out, dict(look=(.4 if i else -.4, 0), la=(30, 20), ra=(30, 20), smile=.5))
        ruff(ctx, x, 1880, .6)
        if not i: capotain(ctx, x, 1880, .6)
    snowfall(ctx, t)
    big_card(ctx, 540, 260, 'ГОЛЛАНДИЯ', 7.32, t, bg=WHITE, size=96, rot=-.03)
    if t > 8.2: big_card(ctx, 540, 450, 'ЗИМА 1637', 8.2, t, bg=YELLOW, size=86, rot=.02)

def s4(ctx, t):  # whole country crazy for tulips
    cam(ctx, lerp(1.0, 1.08, smooth((t - 10.7)/2.8)), 540, 1050, t, 1 + 5*bump(t, 12.58))
    sky(ctx, hexc('#F2B8A0'), hexc('#F6E6C0'))
    cols = [RED, YELLOW, hexc('#E07AB0'), hexc('#F08A3A'), hexc('#B65CC8'), WHITE]
    for r, (y, s) in enumerate(((1250, .5), (1380, .6), (1520, .7))):
        for i in range(9):
            tulip(ctx, -40 + i*140 + r*50, y, s, col=cols[(i + r) % 6], sway=math.sin(t*2 + i + r)*0.08)
    folk = ((180, MERCH, 0), (540, LADYD2, 1), (900, MERCH3, 2))
    for i, (x, out, ph) in enumerate(folk):
        dancer(ctx, x, 1900, .62, out, t, ph*2, smile=.8, mouth=0)
        ruff(ctx, x, 1900 - abs(math.sin(t*6.5 + ph*2))*28*.62, .62)
    for i in range(6):  # floating hearts
        hy = 1100 - ((t*160 + i*190) % 700)
        setc(ctx, (0.85, .25, .3, 0.8)); hxp = 100 + i*170
        ctx.save(); ctx.translate(hxp, hy); ctx.scale(1.2, 1.2)
        ctx.move_to(0, 12); ctx.curve_to(-30, -10, -18, -34, 0, -18); ctx.curve_to(18, -34, 30, -10, 0, 12); ctx.fill(); ctx.restore()
    big_card(ctx, 540, 260, 'ТЮЛЬПАНЫ!', 11.0, t, bg=WHITE, size=100, rot=-.03)
    if t > 12.58: big_card(ctx, 540, 450, 'ВСЕ СОШЛИ С УМА', 12.58, t, bg=YELLOW, size=70, rot=.02)

def s5(ctx, t):  # trading in taverns without seeing bulbs
    cam(ctx, lerp(1.0, 1.07, smooth((t - 13.5)/4.1)), 540, 1100, t, 1)
    tavern(ctx)
    table(ctx, 540, 1500, 860)
    for i, (x, out) in enumerate(((240, MERCH), (840, MERCH3))):
        talk = (t % 1.6) < .8 if i == 0 else (t % 1.6) >= .8
        dutchman(ctx, x, 1880, .72, out, dict(look=(.7 if i == 0 else -.7, 0), flip=1 if i == 0 else -1, mouth=0.15 + 0.45*abs(math.sin(t*14)) if talk else .05,
                                               la=(15, 10), ra=(120, 50), brow=.5, smile=0))
    mug(ctx, 400, 1470, .7); mug(ctx, 700, 1470, .7)
    k = back_out((t - 14.0)/.35) if t > 14.0 else 0
    if k: contract(ctx, 540, 1350, .75*k, rot=math.sin(t*3)*0.05)
    tag_card(ctx, 60, 280, 640, 'ТОРГУЮТ', 'В ТАВЕРНАХ', hexc('#8E6A3A'), 15.4, t, icon='₪' if False else 'Т')
    if t > 16.6:
        big_card(ctx, 540, 640, 'А ЛУКОВИЦ НЕТ!', 16.6, t, bg=RED, fg=WHITE, size=74, rot=.02)

def s6(ctx, t):  # «торговля ветром»
    cam(ctx, lerp(1.04, 1.1, smooth((t - 17.6)/2.6)), 540, 1000, t, 1)
    canal_town(ctx, t*3, top=hexc('#8FB6CF'), bot=hexc('#E6EEF2'), snow=False)
    setc(ctx, (1, 1, 1, .55)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(5):  # wind streaks
        ox = ((t*900 + i*400) % 1800) - 400; oy = 700 + i*170
        ctx.move_to(ox, oy); ctx.curve_to(ox + 120, oy - 40, ox + 240, oy + 40, ox + 360, oy); ctx.stroke()
    for i in range(4):
        px = ((t - 17.6)*500 + i*330) % 1400 - 200
        py = 1000 + math.sin(t*3 + i)*120 + i*90
        contract(ctx, px, py, .6, rot=t*2 + i)
    person(ctx, 300, 1900, .66, MERCH2, dict(look=(.8, -.4), brow=.9, mouth=.6, la=(160, 30), ra=(170, 10), sweat=True))
    ruff(ctx, 300, 1900, .66)
    big_card(ctx, 540, 260, 'ТОРГОВЛЯ', 18.84, t, bg=WHITE, size=96, rot=-.03)
    if t > 19.58: big_card(ctx, 540, 450, 'ВЕТРОМ', 19.58, t, bg=YELLOW, size=100, rot=.02)

def s7(ctx, t):  # Semper Augustus — 10 000 guilders
    cam(ctx, lerp(1.0, 1.08, smooth((t - 20.2)/4.3)), 540, 1050, t, 1 + 8*bump(t, 23.02))
    setc(ctx, hexc('#3A2E40')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    rays(ctx, t, base=hexc('#3A2E40'), col=(.95, .8, .4))
    setc(ctx, hexc('#2A2230')); ctx.rectangle(-800, 1500, 2700, 1000); ctx.fill()
    spotlight(ctx, 540, -100, 1500, 360)
    pedestal(ctx, 540, 1500, 0.7)
    tulip(ctx, 540, 1206, 1.02, col=WHITE, col2=hexc('#C8263A'), flame=True, sway=math.sin(t*1.5)*0.04)
    for i in range(int(clamp((t - 23.2)/1.0)*8)):
        coin(ctx, 170 + (i % 4)*60, 1780 - (i//4)*34, 34); coin(ctx, 730 + (i % 4)*60, 1780 - (i//4)*34, 34)
    tag_card(ctx, 60, 280, 740, 'ТЮЛЬПАН', 'СЕМПЕР АВГУСТ', RED, 21.3, t, icon='✿' if False else 'S')
    if t > 23.02: big_card(ctx, 540, 640, '10 000 ГУЛЬДЕНОВ', 23.02, t, bg=YELLOW, size=70, rot=.02)

def s8(ctx, t):  # a craftsman earned that in 30 years
    cam(ctx, lerp(1.0, 1.07, smooth((t - 24.5)/2.8)), 540, 1050, t, 1 + 6*bump(t, 26.66))
    tavern(ctx)
    setc(ctx, hexc('#9C6A3E')); rrect(ctx, 560, 1380, 500, 60, 10); ctx.fill()
    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(600, 1440, 30, 300); ctx.fill(); ctx.rectangle(990, 1440, 30, 300); ctx.fill()
    hit = abs(math.sin(t*5))
    person(ctx, 330, 1880, .78, CRAFT, dict(look=(.7, .3), brow=.3, mouth=.1, la=(15, 10), ra=(110 + 50*hit, 40)))
    hx, hy = hand(1, (110 + 50*hit, 40), 330, 1880, .78)
    hammer(ctx, hx, hy, .9, rot=-1.9 + hit*0.6)
    capotain(ctx, 330, 1880, .78, col=hexc('#5A3420'), band=hexc('#3A2A1F'))
    n = int(clamp((t - 25.0)/1.5)*30)
    for i in range(n):  # one coin pile per year
        coin(ctx, 640 + (i % 6)*70, 1350 - (i//6)*26, 30)
    big_card(ctx, 540, 260, 'МАСТЕР', 24.76, t, bg=WHITE, size=96, rot=-.03)
    if t > 26.66: big_card(ctx, 540, 450, 'ЗА 30 ЛЕТ!', 26.66, t, bg=RED, fg=WHITE, size=96, rot=.02)

def s9(ctx, t):  # legend: sailor mistakes a bulb for an onion
    cam(ctx, lerp(1.0, 1.07, smooth((t - 27.3)/3.6)), 540, 1100, t, 1)
    tavern(ctx)
    table(ctx, 540, 1460, 900)
    bulb(ctx, 380, 1430, .55)
    onion(ctx, 600, 1430, .55)
    sailor(ctx, 870, 1900, .7, dict(look=(-.8, .4), brow=.2, mouth=mtalk(t, 30.6, 30.9), la=(15, 10), ra=(15, -10), flip=-1, smile=.6 if t > 30.0 else 0))
    big_card(ctx, 540, 260, 'ЛЕГЕНДА', 27.68, t, bg=WHITE, size=100, rot=-.03)
    tag_card(ctx, 60, 460, 600, 'ОДИН', 'МОРЯК', hexc('#3E4A6E'), 28.72, t, icon='М')
    if t > 30.4: bubble(ctx, 640, 900, 'ЛУК!', 30.4, t, size=80, tail=(1, 1))

def s10(ctx, t):  # ...and ate it with herring
    cam(ctx, lerp(1.04, 1.1, smooth((t - 30.9)/1.85)), 540, 1100, t, 1 + 5*bump(t, 31.4))
    tavern(ctx)
    table(ctx, 540, 1460, 900)
    herring(ctx, 420, 1400, .8, rot=0.05)
    chew = abs(math.sin(t*12))
    sailor(ctx, 640, 1900, .72, dict(look=(-.5, .3), brow=-.2, mouth=0.1 + 0.4*chew, la=(15, 10), ra=(110, 60), flip=-1))
    hx, hy = hand(1, (110, 60), 640, 1900, .72, flip=-1)
    bulb(ctx, hx, hy + 30, .3)
    big_card(ctx, 540, 260, 'СЪЕЛ!', 31.4, t, bg=WHITE, size=110, rot=-.03)
    if t > 32.12: big_card(ctx, 540, 450, 'С СЕЛЁДКОЙ', 32.12, t, bg=YELLOW, size=86, rot=.02)

def s11(ctx, t):  # February, Haarlem auction: nobody buys
    cam(ctx, lerp(1.0, 1.07, smooth((t - 32.75)/3.15)), 540, 1050, t, 1)
    tavern(ctx)
    setc(ctx, hexc('#5A3420')); rrect(ctx, 600, 1300, 380, 120, 10); ctx.fill()  # lectern
    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(640, 1420, 300, 320); ctx.fill()
    bang = (t > 35.0) and ((t - 35.0) % 0.7) < 0.15
    person(ctx, 790, 1880, .72, AUCT, dict(look=(-.7, 0), brow=.6 if t < 34.8 else -.4, mouth=mtalk(t, 33.0, 34.6), la=(15, 10), ra=(130, 20) if not bang else (100, 40), flip=-1, sweat=t > 34.8))
    capotain(ctx, 790, 1880, .72)
    hx, hy = hand(1, (130, 20) if not bang else (100, 40), 790, 1880, .72, flip=-1)
    gavel(ctx, hx, hy, .8, rot=-0.3)
    tulip(ctx, 650, 1300, .38, col=WHITE, col2=hexc('#C8263A'), flame=True)
    for i, (x, out) in enumerate(((160, MERCH), (380, MERCH2))):  # buyers turn away
        turned = t > 34.86
        person(ctx, x, 1900, .6, out, dict(look=(.6, 0) if not turned else (-.6, 0), flip=1 if not turned else -1, la=(30, 20), ra=(30, 20), brow=-.4 if turned else 0))
        ruff(ctx, x, 1900, .6)
        capotain(ctx, x, 1900, .6)
    tag_card(ctx, 60, 280, 640, 'ФЕВРАЛЬ', 'ХАРЛЕМ', hexc('#2F4A6B'), 33.1, t, icon='Х')
    if t > 34.86: big_card(ctx, 540, 640, 'НИКТО НЕ КУПИЛ!', 34.86, t, bg=RED, fg=WHITE, size=72, rot=.02)

def s12(ctx, t):  # prices crash
    cam(ctx, lerp(1.04, 1.1, smooth((t - 35.9)/1.85)), 540, 1000, t, 1 + 14*bump(t, 36.46))
    rays(ctx, t, base=hexc('#4A2E30'), col=(1, .5, .4))
    crash_chart(ctx, 100, 600, 880, 700, 0.6 + 0.4*smooth((t - 35.95)/1.2), t)
    big_card(ctx, 540, 300, 'ОБВАЛ!', 36.46, t, bg=RED, fg=WHITE, size=110, rot=-.03)

def s13(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 37.75)/2.25)), 540, 1050, t, 1)
    canal_town(ctx, t)
    snowfall(ctx, t, 30, .7)
    sailor(ctx, 280, 1880, .68, dict(look=(.6, -.2), smile=.7, la=(15, 10), ra=(150, 30)))
    dutchman(ctx, 800, 1880, .68, MERCH, dict(look=(-.6, -.2), brow=-.6, mouth=.3, la=(15, 10), ra=(15, -10), flip=-1))
    hx, hy = hand(1, (150, 30), 280, 1880, .68)
    tulip(ctx, hx, hy + 40, .5, col=RED)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.94, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.95), (s2, 6.95), (s3, 10.7), (s4, 13.5), (s5, 17.6), (s6, 20.2), (s7, 24.5), (s8, 27.3), (s9, 30.9),
      (s10, 32.75), (s11, 35.9), (s12, 37.75), (s13, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
