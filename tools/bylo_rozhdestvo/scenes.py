exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def feast(ctx, t, base=1250):
    interior(ctx)
    garland(ctx, 230, t)
    setc(ctx, hexc('#3A2A20')); rrect(ctx, 700, 420, 300, 360, 12); ctx.fill()           # dark window
    setc(ctx, hexc('#2A3A5A')); ctx.rectangle(720, 440, 260, 320); ctx.fill()
    setc(ctx, WHITE)
    for sx, sy in ((760, 500), (900, 560), (820, 680), (940, 700)): circle(ctx, sx, sy, 5); ctx.fill()

def cromwell(ctx, x, y, s, pose=None):
    p = dict(brow=.5, look=(0, 0), la=(15, 10), ra=(15, -10)); p.update(pose or {})
    person(ctx, x, y, s, CROM, p)
    long_hair(ctx, x, y, s, CROM['hair'])
    crom_face(ctx, x, y, s)

def puritan(ctx, x, y, s, o, pose=None, hat=True):
    p = dict(brow=.8, lid=.35, la=(15, 10), ra=(15, -10)); p.update(pose or {})
    if o.get('lady'): p['hat'] = 'coif'
    person(ctx, x, y, s, o, p)
    if hat and not o.get('lady'): capotain(ctx, x, y, s)

def soldier(ctx, x, y, s, o, t, ph=0.0, walk=True):
    run = t*7 + ph if walk else 0
    bob = abs(math.sin(run))*10*s if walk else 0
    ra = (40, 60)
    hx, hy = hand(1, ra, x, y - bob, s)
    pike(ctx, hx, hy, s)
    person(ctx, x, y - bob, s, o, dict(look=(.6, 0), brow=.6, la=(15, 10), ra=ra, run=run))
    pothelmet(ctx, x, y - bob, s)

def mayor(ctx, x, y, s, pose=None, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.translate(-x, -y)
    p = dict(la=(15, 10), ra=(15, -10)); p.update(pose or {})
    person(ctx, x, y, s, MAYOR, p)
    chain(ctx, x, y, s)
    hy = y - 680*s
    setc(ctx, hexc('#1A1A1E')); ellipse(ctx, x, hy - 92*s, 170*s, 26*s); ctx.fill()
    rrect(ctx, x - 104*s, hy - 200*s, 208*s, 112*s, 30*s); ctx.fill()
    ctx.restore()

def king(ctx, x, y, s, pose=None):
    p = dict(smile=.6, la=(15, 10), ra=(15, -10)); p.update(pose or {})
    person(ctx, x, y, s, KING, p)
    curls(ctx, x, y, s, KING['hair'])
    hy = y - 680*s
    setc(ctx, KING['hair']); ctx.new_path(); ctx.arc(x, hy - 20*s, 132*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, KING['hair']); ctx.rectangle(x - 20*s, hy + 46*s, 40*s, 7*s); ctx.fill()  # thin moustache
    crown(ctx, x, y, s)

def s1(ctx, t):  # hook: Christmas banned in England
    cam(ctx, lerp(1.0, 1.08, smooth(t/2.7)), 540, 1000, t, 1 + 10*bump(t, 1.66))
    feast(ctx, t)
    sh = t > 1.66
    table(ctx, 540, 1130, 900)
    goose(ctx, 330, 1100, .8); pudding(ctx, 720, 1100, .85)
    candle2(ctx, 130, 1100, .8, t); candle2(ctx, 950, 1100, .8, t)
    for i, (x, o) in enumerate(((210, MAN1), (870, LADY3))):
        person(ctx, x, 1850, .6, o, dict(look=((1 if i == 0 else -1)*.6, -.3), flip=1 if i == 0 else -1, smile=0 if sh else .6,
                                          mouth=.6 if sh else 0, brow=-.6 if sh else 0, sweat=sh, la=(15, 10), ra=(150, 30) if sh else (15, -10)))
    big_card(ctx, 540, 260, 'РОЖДЕСТВО', 0.9, t, bg=WHITE, size=96, rot=-.03)
    stamp(ctx, 540, 760, 'ЗАПРЕЩЕНО', 1.66, t, size=96)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 2.7)/1.2)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3E5A4A'), col=(1, .85, .45))
    ear = t > 3.2
    person(ctx, 540, 1700, .85, MAN2, dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3))
    big_card(ctx, 540, 260, 'НЕТ?', 2.78, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 3.2, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # 1647, the time of Oliver Cromwell
    cam(ctx, lerp(1.0, 1.07, smooth((t - 3.9)/3.7)), 540, 1000, t, 1 + 6*bump(t, 6.6))
    rays(ctx, t, base=hexc('#4A3E36'), col=(.95, .8, .5))
    cromwell(ctx, 540, 1880, .9, dict(look=(.3, -.1), mouth=mtalk(t, 99, 99), ra=(40, 60)))
    big_card(ctx, 540, 260, '1647 ГОД', 3.98, t, bg=WHITE, size=100, rot=-.03)
    tag_card(ctx, 90, 420, 900, 'ВРЕМЯ', 'ОЛИВЕРА КРОМВЕЛЯ', hexc('#8A6A44'), 6.1, t, col2=RED, icon='!')

def s4(ctx, t):  # the Puritans: strict enemies of any fun
    cam(ctx, lerp(1.03, 1.1, smooth((t - 7.6)/3.4)), 540, 1050, t, 1)
    bg_street(ctx, top=hexc('#A9B8C4'), bot=hexc('#E6DCC4'))
    k = smooth((t - 7.6)/0.6)
    for i, (x, o) in enumerate(((210, PUR1), (540, PURL), (870, PUR2))):
        puritan(ctx, x, 1800 + 60*(1 - k), .62, o, dict(look=(0, .1), blink=(t*2 + i) % 3 < .08))
    big_card(ctx, 540, 260, 'ПУРИТАНЕ', 8.4, t, bg=hexc('#26262C'), fg=WHITE, size=96, rot=-.03)
    if t > 9.48:
        big_card(ctx, 540, 440, 'ПРОТИВ ВЕСЕЛЬЯ', 9.48, t, bg=RED, fg=WHITE, size=66, rot=.02)

def s5(ctx, t):  # Parliament declares: Christmas is not a holiday
    cam(ctx, lerp(1.0, 1.08, smooth((t - 11.0)/3.1)), 540, 1050, t, 1 + 12*bump(t, 13.56))
    commons(ctx)
    for i, x in enumerate((60, 200, 880, 1020)):
        puritan(ctx, x, 1300, .36, (PUR1, PUR2, PUR2, PUR1)[i], dict(look=((1 if x < 540 else -1)*.6, -.2)))
    up = t > 11.62
    person(ctx, 540, 1880, .72, SPEAK, dict(look=(0, 0), brow=.8, mouth=mtalk(t, 11.62, 14.0), la=(15, 10), ra=(150, 40) if up else (15, -10)))
    if up:
        k = back_out((t - 11.62)/.35)
        ctx.save(); ctx.translate(540, 870); ctx.scale(k, k); scroll(ctx, 0, 0, .8, rot=.05); ctx.restore()
    big_card(ctx, 540, 260, 'ПАРЛАМЕНТ', 11.2, t, bg=WHITE, size=96, rot=-.03)
    stamp(ctx, 540, 500, 'НЕ ПРАЗДНИК!', 13.56, t, size=84, rot=.08)

def s6(ctx, t):  # no feasts, no carols, no holly
    cam(ctx, lerp(1.04, 1.1, smooth((t - 14.1)/2.4)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#5A3A30'), col=(1, .85, .5))
    big_card(ctx, 540, 260, 'НИКАКИХ', 14.24, t, bg=hexc('#26262C'), fg=WHITE, size=96, rot=-.03)
    items = ((14.64, 'ПИРОВ', 540, 620), (15.26, 'ГИМНОВ', 280, 1100), (15.74, 'ОСТРОЛИСТА', 800, 1100))
    for k, (t0, lab, x, y) in enumerate(items):
        if t < t0: continue
        sc = back_out((t - t0)/.35)
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 190); ctx.fill()
        if k == 0: goose(ctx, 0, 70, .75)
        elif k == 1: note(ctx, -30, -10, 1.3, col=INK)
        else: holly(ctx, 0, 60, 1.25)
        ctx.restore()
        no_sign(ctx, x, y, 190, smooth((t - t0 - .25)/.2) if t > t0 + .25 else 0)
        big_card(ctx, x, y + 250, lab, t0 + .1, t, bg=YELLOW, size=50)

def s7(ctx, t):  # shops must stay open like any ordinary day
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.5)/2.45)), 540, 1050, t, 1)
    sky(ctx, hexc('#A9B8C4'), hexc('#E6DCC4'))
    house(ctx, -300, 1300, 380, 760, HOUSE_COLS[3])
    shopfront(ctx, 140, 1300, 800, 900, HOUSE_COLS[0], t=t, sign_t=16.66)
    house(ctx, 990, 1300, 380, 720, HOUSE_COLS[1])
    cobbles(ctx, 1300)
    person(ctx, 360, 1820, .62, SHOPK, dict(look=(.4, -.2), brow=-.6, mouth=.2, lid=.35, la=(60, 60), ra=(60, 60)))
    if t > 17.46: big_card(ctx, 540, 260, '25 ДЕКАБРЯ', 17.46, t, bg=WHITE, size=90, rot=-.03)
    if t > 18.1: big_card(ctx, 540, 440, 'КАК В ОБЫЧНЫЙ ДЕНЬ', 18.1, t, bg=RED, fg=WHITE, size=58, rot=.02)

def canter_bg(ctx, t):
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    canterbury(ctx, 560, 1150, .72)
    for i, hx in enumerate((-320, 820)):
        house(ctx, hx, 1300, 420, 560 + (i % 2)*60, HOUSE_COLS[(i + 2) % 5])
    cobbles(ctx, 1300)

def s8(ctx, t):  # what happened in Canterbury?
    cam(ctx, lerp(1.08, 1.0, smooth((t - 18.95)/1.6)), 540, 1000, t, 1)
    canter_bg(ctx, t)
    qmark(ctx, 220, 1100, 170, t, 19.12, col=RED); qmark(ctx, 860, 1060, 170, t, 19.34, col=RED)
    big_card(ctx, 540, 260, 'КЕНТЕРБЕРИ', 19.9, t, bg=YELLOW, size=96, rot=-.03)

def s9(ctx, t):  # the mayor forces traders to open
    cam(ctx, lerp(1.0, 1.07, smooth((t - 20.55)/2.25)), 540, 1050, t, 1 + 5*bump(t, 21.12))
    canter_bg(ctx, t)
    pt = t > 21.12
    mayor(ctx, 300, 1840, .66, dict(look=(.8, 0), brow=.9, mouth=mtalk(t, 21.12, 22.7), ra=(95, 5) if pt else (15, -10)))
    person(ctx, 800, 1840, .6, SHOPK, dict(flip=-1, look=(-.6, 0), brow=-.6, sweat=pt, mouth=.4 if pt else 0, la=(15, 10), ra=(15, -10)))
    big_card(ctx, 540, 260, 'МЭР', 20.7, t, bg=WHITE, size=100, rot=-.03)
    if pt: grawlix(ctx, 600, 760, .8, t, 21.12, txt='ОТКРЫВАЙ!', tail=(-1, 1), col=RED, rot=-.04)

def s10(ctx, t):  # the townsfolk rioted
    riot = t > 23.44
    cam(ctx, lerp(1.0, 1.07, smooth((t - 22.8)/1.65)), 540, 1050, t, 1 + (6 if riot else 0) + 10*bump(t, 23.44))
    canter_bg(ctx, t)
    for i, (x, o) in enumerate(((120, MAN1), (330, LADY2), (540, MAN3), (750, LADY3), (960, MAN2))):
        j = math.sin(t*12 + i*1.7)*14 if riot else 0
        person(ctx, x, 1860 - (60 if i % 2 else 0) - abs(j), .5, o, dict(look=(0, -.4), brow=.9, mouth=.6 if riot else .2,
                                                                          la=(15, 10), ra=(165 + j, 10) if riot else (15, -10), flip=1 if i < 2 else -1))
    big_card(ctx, 540, 260, 'ГОРОЖАНЕ', 23.02, t, bg=WHITE, size=90, rot=-.03)
    if riot: big_card(ctx, 540, 450, 'БУНТ!', 23.44, t, bg=RED, fg=WHITE, size=110, rot=.03)

def s11(ctx, t):  # smashed the Puritans' windows
    cam(ctx, lerp(1.0, 1.06, smooth((t - 24.45)/1.5)), 540, 1000, t, 2 + 14*bump(t, 25.06))
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    setc(ctx, HOUSE_COLS[0]); ctx.rectangle(-200, 300, 1500, 1100); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(-200, 300, 1500, 24); ctx.fill(); ctx.rectangle(-200, 1300, 1500, 24); ctx.fill()
    br = smooth((t - 25.06)/.12) if t > 25.06 else 0
    window_lead(ctx, 260, 520, 560, 620, br, t)
    if t > 25.3:  # angry Puritan peeks through the broken window
        k = smooth((t - 25.3)/.3)
        ctx.save(); ctx.rectangle(260, 520, 560, 620); ctx.clip()
        puritan(ctx, 540, 1300 + 250*(1 - k), .5, PUR1, dict(brow=.9, mouth=.5, lid=0, look=(0, .3)))
        ctx.restore()
    if 24.58 <= t < 25.06:
        k = (t - 24.58)/.48
        rock(ctx, lerp(-60, 500, k), lerp(1500, 800, k) - 260*math.sin(math.pi*k), 2.0)
    shards(ctx, 500, 800, t, 25.06)
    big_card(ctx, 540, 220, 'ДЗЫНЬ!', 25.06, t, bg=YELLOW, size=96, rot=-.04)
    if t > 25.3: big_card(ctx, 540, 1350, 'ОКНА ПУРИТАН', 25.3, t, bg=WHITE, size=64, rot=.02)

def s12(ctx, t):  # and knocked the mayor off his feet
    cam(ctx, lerp(1.0, 1.07, smooth((t - 25.94)/1.36)), 540, 1050, t, 2 + 14*bump(t, 26.64))
    canter_bg(ctx, t)
    for i, (x, o) in enumerate(((140, MAN3), (960, LADY2))):
        person(ctx, x, 1660, .45, o, dict(look=(.6*(1 - 2*i), 0), flip=1 - 2*i, brow=.9, mouth=.5, la=(15, 10), ra=(165, 10)))
    fall = smooth((t - 26.64)/.35) if t > 26.64 else 0
    mayor(ctx, 330, 1840, .66, dict(look=(0, -.6) if fall else (-.6, 0), brow=-.8 if fall else .6, mouth=.7 if fall else .2,
                                    la=(150, 40) if fall else (15, 10), ra=(150, 40) if fall else (15, -10), sweat=fall > 0), rot=1.35*fall)
    big_card(ctx, 540, 260, 'САМОГО МЭРА', 26.04, t, bg=WHITE, size=84, rot=-.03)
    if t > 26.64: big_card(ctx, 540, 440, 'СБИЛИ С НОГ!', 26.64, t, bg=RED, fg=WHITE, size=74, rot=.03)

def s13(ctx, t):  # London: soldiers patrol so nobody celebrates
    cam(ctx, lerp(1.0, 1.07, smooth((t - 27.3)/2.9)), 540, 1050, t, 1)
    bg_street(ctx, top=hexc('#A9B8C4'), bot=hexc('#E6DCC4'))
    k = (t - 27.3)/2.9
    for i, (x0, o) in enumerate(((-100, SOLD), (200, SOLD2), (500, SOLD))):
        soldier(ctx, x0 + 380*k, 1860, .55, o, t, ph=i*1.1)
    if t > 29.26:  # a townswoman hides a pudding behind the shutter
        kk = smooth((t - 29.26)/.4)
        setc(ctx, hexc('#2A2420')); rrect(ctx, 790, 820, 200, 200, 10); ctx.fill()
        person(ctx, 890, 1200 + 40*(1 - kk), .3, LADY3, dict(look=(-.8, 0), brow=-.6, sweat=True))
        pudding(ctx, 950, 1060, .45*kk)
    big_card(ctx, 540, 260, 'ЛОНДОН', 27.74, t, bg=WHITE, size=96, rot=-.03)
    if t > 28.4: big_card(ctx, 540, 440, 'СОЛДАТСКИЕ ПАТРУЛИ', 28.4, t, bg=RED, fg=WHITE, size=56, rot=.02)

def s14(ctx, t):  # 1660: the king returns, and with him Christmas
    cam(ctx, lerp(1.0, 1.08, smooth((t - 30.2)/3.9)), 540, 1000, t, 1 + 8*bump(t, 32.18))
    rays(ctx, t, base=hexc('#7A3A2E'), col=(1, .85, .45))
    xmas = t > 33.6
    if xmas:
        garland(ctx, 120, t)
        for i, (x, o) in enumerate(((120, MAN1), (960, LADY3))):
            dancer(ctx, x, 1880, .5, o, t, i*1.3, smile=.7)
    king(ctx, 540, 1880, .82, dict(la=(15, 10), ra=(150, 30) if t > 32.18 else (15, -10), look=(0, -.1)))
    big_card(ctx, 540, 300, '1660 ГОД', 30.52, t, bg=WHITE, size=96, rot=-.03)
    if t > 32.18: big_card(ctx, 540, 480, 'КОРОЛЬ ВЕРНУЛСЯ', 32.18, t, bg=YELLOW, size=64, rot=.02)
    if xmas:
        big_card(ctx, 540, 660, 'И РОЖДЕСТВО!', 33.6, t, bg=GREEN, fg=WHITE, size=70, rot=-.02)

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.1)/2.3)), 540, 1000, t, 1)
    feast(ctx, t)
    table(ctx, 540, 1130, 900)
    goose(ctx, 330, 1100, .8); pudding(ctx, 720, 1100, .85)
    candle2(ctx, 130, 1100, .8, t); candle2(ctx, 950, 1100, .8, t)
    for i, (x, o) in enumerate(((210, MAN1), (870, LADY3))):
        person(ctx, x, 1850, .6, o, dict(look=((1 if i == 0 else -1)*.6, -.3), flip=1 if i == 0 else -1, smile=.7, la=(15, 10), ra=(150, 30)))
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.22, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 2.7), (s2, 3.9), (s3, 7.6), (s4, 11.0), (s5, 14.1), (s6, 16.5), (s7, 18.95), (s8, 20.55), (s9, 22.8), (s10, 24.45),
      (s11, 25.94), (s12, 27.3), (s13, 30.2), (s14, 34.1), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
