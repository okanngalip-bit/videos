exec(open('helpers.py').read())
exec(open('fprops.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def s1(ctx, t):  # hook: creator of Sherlock Holmes believed in fairies?
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.25)), 540, 1000, t, 1 + 8*bump(t, 3.76))
    study(ctx); desk(ctx, 540, 1420, 900)
    yes = t > 3.76
    doyle(ctx, 380, 1800, .8, dict(look=(.8, -.4) if yes else (0, .3), brow=.9 if yes else 0, mouth=.6 if yes else .05,
                                   la=(15, 10), ra=(70, 60) if not yes else (150, 30), smile=0))
    book(ctx, 640, 1330, .55, -.12)
    if yes:
        fairy(ctx, 800, 1150, .95, t, 0.0, 0)
    big_card(ctx, 540, 260, 'ШЕРЛОК ХОЛМС', 1.65, t, bg=WHITE, size=84, rot=-.03)
    if yes: big_card(ctx, 540, 440, 'ВЕРИЛ В ФЕЙ?!', 3.76, t, bg=YELLOW, size=74, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.25)/1.5)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3E5A4A'), col=(1, .85, .45))
    ear = t > 4.92
    person(ctx, 540, 1800, .85, FRAN, dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40),
                                           brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3))
    hairbow(ctx, 540, 1800, .85)
    big_card(ctx, 540, 260, 'НЕТ?', 4.36, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.92, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # England, 1917
    cam(ctx, lerp(1.0, 1.07, smooth((t - 5.75)/2.5)), 540, 1000, t, 1)
    village(ctx, t)
    for i, x in enumerate((200, 880)):
        person(ctx, x, 1714, .55, VILL[i*2 % 3], dict(look=(.5 if i == 0 else -.5, 0), flip=1 if i == 0 else -1, la=(15, 10), ra=(15, -10),
                                                     blink=(t*2 + i) % 3 < .08, mouth=mtalk(t, 6.0 + i, 7.0 + i)))
    big_card(ctx, 540, 260, 'АНГЛИЯ', 5.85, t, bg=WHITE, size=110, rot=-.03)
    if t > 6.46: big_card(ctx, 540, 450, '1917 ГОД', 6.46, t, bg=YELLOW, size=90, rot=.02)

def s4(ctx, t):  # Elsie 16 and cousin Frances 9
    cam(ctx, lerp(1.0, 1.06, smooth((t - 8.25)/3.85)), 540, 1050, t, 1)
    village(ctx, t)
    person(ctx, 330, 1880, .78, ELSIE, dict(look=(.5, 0), smile=.6, la=(15, 10), ra=(40, 40), blink=(t % 3) < .08))
    hairbow(ctx, 330, 1880, .78, col=hexc('#2F4A6B'))
    person(ctx, 760, 1720, .56, FRAN, dict(look=(-.5, -.3), smile=.7, la=(30, 40), ra=(15, -10), flip=-1))
    hairbow(ctx, 760, 1720, .56)
    tag_card(ctx, 60, 280, 600, 'ЭЛСИ', '16 ЛЕТ', GREEN, 8.39, t, icon='Э')
    tag_card(ctx, 420, 500, 600, 'ФРЭНСИС', '9 ЛЕТ', RED, 10.35, t, icon='Ф')
    if t > 11.0: big_card(ctx, 540, 760, 'КУЗИНЫ', 11.0, t, bg=YELLOW, size=64, rot=-.02)

def s5(ctx, t):  # take the camera from Elsie's father
    cam(ctx, lerp(1.0, 1.07, smooth((t - 12.1)/2.25)), 540, 1050, t, 1)
    village(ctx, t)
    give = clamp((t - 12.6)/0.9)
    person(ctx, 300, 1880, .74, FATHER, dict(look=(.6, .1), smile=.5, la=(15, 10), ra=(80, 10), mouth=mtalk(t, 12.3, 13.0)))
    flatcap(ctx, 300, 1880, .74)
    person(ctx, 800, 1802, .68, ELSIE, dict(look=(-.6, 0), smile=.7 if t > 13.54 else .2, flip=-1, ra=(80, 10), la=(15, 10)))
    hairbow(ctx, 800, 1802, .68, col=hexc('#2F4A6B'))
    hx1, hy1 = hand(1, (80, 10), 300, 1880, .74); hx2, hy2 = hand(1, (80, 10), 800, 1802, .68, flip=-1)
    camera(ctx, lerp(hx1 + 40, hx2 - 40, smooth(give)), lerp(hy1, hy2, smooth(give)) - 70, .5)
    big_card(ctx, 540, 260, 'ФОТОАППАРАТ', 13.54, t, bg=WHITE, size=80, rot=-.03)
    if t > 12.71: big_card(ctx, 540, 450, 'ПАПИН', 12.71, t, bg=YELLOW, size=70, rot=.02)

def s6(ctx, t):  # go to the brook
    cam(ctx, lerp(1.0, 1.06, smooth((t - 14.35)/1.15)), 540, 1000, t, 1)
    glade(ctx, t)
    k = (t - 14.35)/1.15
    for i, (s, out, x0, fy) in enumerate(((.62, ELSIE, 140, 1762), (.46, FRAN, -60, 1653))):
        x = x0 + k*260
        person(ctx, x, fy - abs(math.sin(t*9 + i))*14, s, out, dict(run=t*9 + i*2, look=(.6, 0), smile=.6, la=(25, 20), ra=(25, 20)))
        hairbow(ctx, x, fy - abs(math.sin(t*9 + i))*14, s, col=hexc('#2F4A6B') if i == 0 else RED)
    camera(ctx, 140 + k*260 + 110, 1762 - 650*.62 + 160, .32)
    big_card(ctx, 540, 260, 'К РУЧЬЮ', 14.6, t, bg=WHITE, size=96, rot=-.03)

def _fran_photo(ctx, w, h, t):
    ctx.save(); ctx.translate(-w/2, -h/2)
    setc(ctx, hexc('#9CC79A')); ctx.rectangle(0, 0, w, h); ctx.fill()
    setc(ctx, hexc('#6F9F6A'))
    for k in range(6): fern(ctx, k*w/5, h*0.98, 1.0)
    person(ctx, w*0.5, h + 330, 1.1, FRAN, dict(look=(.3, .3), smile=.3, la=(150, 150), ra=(15, -10)))
    for i, (fx, fy, s) in enumerate(((.2, .9, .8), (.42, .98, .7), (.66, .95, .85), (.86, .88, .7))):
        fairy(ctx, w*fx, h*fy, s, t, i*1.3, i, glow=False)
    ctx.restore()

def s7(ctx, t):  # on the photo — dancing fairies!
    cam(ctx, lerp(1.04, 1.1, smooth((t - 15.5)/2.45)), 540, 960, t, 1 + 8*bump(t, 16.62))
    if t < 16.3:
        glade(ctx, t)
        camera(ctx, 540, 1000, 1.3, flash=clamp(1 - abs(t - 16.1)/0.25))
        big_card(ctx, 540, 260, 'ЩЁЛК!', 15.9, t, bg=WHITE, size=110, rot=-.03)
    else:
        rays(ctx, t, base=hexc('#3A5A4A'), col=(1, .92, .6))
        k = back_out((t - 16.3)/.4)
        photo(ctx, 540, 960, 820, 1000, t, rot=-.04, inner=lambda c, w, h: _fran_photo(c, w, h, t), k=k)
        if t > 17.29: big_card(ctx, 540, 260, 'ФЕИ!', 17.29, t, bg=YELLOW, size=120, rot=-.03)

def s8(ctx, t):  # photo expert finds no fake
    cam(ctx, lerp(1.0, 1.07, smooth((t - 17.95)/2.5)), 540, 1050, t, 1 + 6*bump(t, 19.9))
    study(ctx); desk(ctx, 540, 1460, 1000)
    person(ctx, 300, 1880, .78, EXPERT, dict(look=(.8, .4), brow=.5, la=(15, 10), ra=(95, 20), mouth=.2))
    glasses(ctx, 300, 1880, .78)
    photo(ctx, 760, 1290, 380, 460, t, rot=.06, inner=lambda c, w, h: _fran_photo(c, w, h, t))
    mx = 700 + math.sin(t*2.2)*60; my = 1240 + math.cos(t*1.7)*40
    magnifier(ctx, mx, my, .9)
    big_card(ctx, 540, 260, 'ЭКСПЕРТ', 18.02, t, bg=WHITE, size=96, rot=-.03)
    if t > 19.9: big_card(ctx, 540, 450, 'ПОДДЕЛКИ НЕТ', 19.9, t, bg=GREEN, fg=WHITE, size=74, rot=.02)

def s9(ctx, t):  # and who declared it a great discovery?
    cam(ctx, lerp(1.05, 1.12, smooth((t - 20.45)/2.15)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2E2A40'), col=(.8, .7, 1))
    # silhouette
    setc(ctx, hexc('#141218'))
    circle(ctx, 540, 1180, 150); ctx.fill(); rrect(ctx, 370, 1310, 340, 600, 90); ctx.fill()
    qmark(ctx, 540, 1260, 220, t, 20.65, col=YELLOW)
    big_card(ctx, 540, 260, 'КТО?', 20.94, t, bg=WHITE, size=110, rot=-.03)
    if t > 21.66: big_card(ctx, 540, 450, 'ВЕЛИКОЕ ОТКРЫТИЕ', 21.66, t, bg=YELLOW, size=64, rot=.02)

def qmark(ctx, x, y, size, t, t_in, col=YELLOW):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctext(ctx, 0, 0, '?', size, col); ctx.restore()

def s10(ctx, t):  # Arthur Conan Doyle himself!
    cam(ctx, lerp(1.05, 1.12, smooth((t - 22.6)/1.75)), 540, 1000, t, 1 + 8*bump(t, 22.68))
    rays(ctx, t, base=hexc('#3A5A7A'), col=(1, .9, .6))
    doyle(ctx, 540, 1880, .9, dict(look=(.2, -.1), smile=.6, la=(15, 10), ra=(150, 150)))
    fairy(ctx, 860, 1100, .8, t, .5, 1); fairy(ctx, 210, 1000, .7, t, 2.0, 2)
    tag_card(ctx, 70, 300, 940, 'САМ ПИСАТЕЛЬ', 'АРТУР КОНАН ДОЙЛ', hexc('#2F4A6B'), 22.68, t, col2=RED, icon='!')

def s11(ctx, t):  # in the Christmas issue of The Strand
    cam(ctx, lerp(1.0, 1.07, smooth((t - 24.35)/2.3)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2F5A4A'), col=(1, .9, .6))
    k = back_out((t - 24.5)/.4) if t > 24.5 else 0
    if k > 0: magazine(ctx, 540, 1000, .95*k, t, rot=.04)
    for (hx, hy, s) in ((150, 620, 1.2), (930, 640, 1.0), (170, 1420, 1.0), (920, 1420, 1.2)): holly(ctx, hx, hy, s)
    big_card(ctx, 540, 260, 'РОЖДЕСТВО', 24.56, t, bg=RED, fg=WHITE, size=96, rot=-.03)
    if t > 25.91: big_card(ctx, 540, 1650, 'ЖУРНАЛ «СТРЭНД»', 25.91, t, bg=WHITE, size=64, rot=.02)

def s12(ctx, t):  # 1983: the old ladies confess
    cam(ctx, lerp(1.0, 1.07, smooth((t - 26.65)/2.6)), 540, 1050, t, 1 + 6*bump(t, 28.54))
    parlour(ctx)
    conf = t > 28.54
    person(ctx, 330, 1880, .74, OLDE, dict(look=(.5, .1), smile=.5 if conf else 0, la=(15, 10), ra=(70, 40) if conf else (15, -10), mouth=mtalk(t, 28.54, 29.2)))
    bun(ctx, 330, 1880, .74, OLDE['hair']); glasses(ctx, 330, 1880, .74)
    person(ctx, 770, 1802, .68, OLDF, dict(look=(-.5, .1), smile=.4 if conf else 0, flip=-1, la=(15, 10), ra=(15, -10), lid=.3))
    bun(ctx, 770, 1802, .68, OLDF['hair'])
    big_card(ctx, 540, 260, '1983 ГОД', 26.93, t, bg=WHITE, size=100, rot=-.03)
    if conf: big_card(ctx, 540, 450, 'ПРИЗНАЛИСЬ', 28.54, t, bg=YELLOW, size=84, rot=.02)

def s13(ctx, t):  # fairies were paper pictures on hatpins
    cam(ctx, lerp(1.0, 1.07, smooth((t - 29.25)/2.8)), 540, 1000, t, 1 + 6*bump(t, 30.93))
    glade(ctx, t, water=False)
    for i, (x, s) in enumerate(((220, 1.25), (540, 1.45), (860, 1.25))):
        base = 1390 + (i % 2)*20
        if t > 30.93: hatpin(ctx, x + 10, base - 330*s, base + 60, 1.2)
        fairy(ctx, x, base, s, t, i*1.1, i, paper=True)
    big_card(ctx, 540, 260, 'БУМАЖНЫЕ', 29.85, t, bg=WHITE, size=100, rot=-.03)
    if t > 30.93: big_card(ctx, 540, 450, 'ШЛЯПНЫЕ БУЛАВКИ', 30.93, t, bg=YELLOW, size=64, rot=.02)

def s14(ctx, t):  # but Frances insisted: one photo is real
    cam(ctx, lerp(1.04, 1.1, smooth((t - 32.05)/3.65)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#4A3A50'), col=(1, .9, .7))
    person(ctx, 400, 1880, .82, OLDF, dict(look=(.6, -.2), brow=.6, smile=0 if t < 34.94 else .5, la=(15, 10),
                                           ra=(150, 150) if t > 33.42 else (15, -10), mouth=mtalk(t, 33.4, 35.6)))
    bun(ctx, 400, 1880, .82, OLDF['hair'])
    photo(ctx, 820, 1180, 300, 370, t, rot=.08, inner=lambda c, w, h: _fran_photo(c, w, h, t))
    tag_card(ctx, 100, 280, 880, 'ДО КОНЦА ЖИЗНИ', 'ФРЭНСИС', RED, 32.3, t, icon='Ф')
    bubble(ctx, 560, 640, 'ОДИН — НАСТОЯЩИЙ!', 34.0, t, size=60, col=RED, tail=(-1, 1))

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 35.7)/2.3)), 540, 1000, t, 1)
    glade(ctx, t)
    person(ctx, 300, 1762, .62, ELSIE, dict(look=(.5, -.2), smile=.7, la=(15, 10), ra=(150, 30)))
    hairbow(ctx, 300, 1762, .62, col=hexc('#2F4A6B'))
    person(ctx, 780, 1666, .48, FRAN, dict(look=(-.5, -.3), smile=.7, flip=-1, la=(15, 10), ra=(150, 30)))
    hairbow(ctx, 780, 1666, .48)
    fairy(ctx, 560, 1080, .75, t, .2, 0); fairy(ctx, 900, 980, .55, t, 1.5, 3)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 35.81, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.25), (s2, 5.75), (s3, 8.25), (s4, 12.1), (s5, 14.35), (s6, 15.5), (s7, 17.95), (s8, 20.45), (s9, 22.6), (s10, 24.35),
      (s11, 26.65), (s12, 29.25), (s13, 32.05), (s14, 35.7), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
