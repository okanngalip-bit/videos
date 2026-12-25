exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def talking(t, a, b): return 0.25 + 0.75*abs(math.sin(t*17)) if a <= t < b else 0.0

def s1(ctx, t):  # hook: a parrot ruined a president's funeral
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.5)), 540, 1000, t, 1 + 8*bump(t, 1.5))
    estate(ctx, t)
    _CTX[0] = ctx
    for i, (x, o) in enumerate(((150, M1), (930, L1))):
        sh = t > 1.5
        person(ctx, x, 1760, .62, o, dict(look=((1 if i == 0 else -1)*.8, -.4), flip=1 if i == 0 else -1, brow=.8 if sh else 0, mouth=.5 if sh else 0, la=(15, 10), ra=(15, -10)))
    perch(ctx, 540, 1180, .9)
    parrot(ctx, 540, 1180, .9, t, flap=.8 if t > 1.5 else 0, talk=talking(t, 1.5, 3.5), angry=1 if t > 1.5 else 0)
    grawlix(ctx, 800, 640, .9, t, 1.5, tail=(-1, 1))
    big_card(ctx, 540, 260, 'ПОПУГАЙ', 1.1, t, bg=WHITE, size=96, rot=-.03)
    if t > 2.3: big_card(ctx, 540, 440, 'СОРВАЛ ПОХОРОНЫ', 2.3, t, bg=RED, fg=WHITE, size=64, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.5)/1.5)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#3E5A4A'), col=(1, .85, .45))
    ear = t > 4.1
    person(ctx, 540, 1560, .85, M2, dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3))
    big_card(ctx, 540, 260, 'НЕТ?', 3.56, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.1, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # June 1845, the Hermitage
    cam(ctx, lerp(1.0, 1.07, smooth((t - 5.0)/2.6)), 540, 1000, t, 1)
    estate(ctx, t)
    big_card(ctx, 540, 260, 'ИЮНЬ', 5.1, t, bg=WHITE, size=90, rot=-.03)
    if t > 5.5: big_card(ctx, 540, 450, '1845 ГОД', 5.5, t, bg=YELLOW, size=100, rot=.02)
    tag_card(ctx, 140, 1230, 800, 'ТЕННЕССИ, США', 'ПОМЕСТЬЕ', GREEN, 6.4, t)

def s4(ctx, t):  # Andrew Jackson died, the 7th president
    cam(ctx, lerp(1.0, 1.07, smooth((t - 7.6)/2.7)), 540, 960, t, 1 + 6*bump(t, 8.92))
    parlor(ctx, t)
    _CTX[0] = ctx
    frame_portrait(ctx, 400, 860, 560, 760, JACK, extra=jack_hair, ribbon=t > 7.76, pose=dict(brow=-.3, look=(.2, 0), lid=.2))
    tag_card(ctx, 60, 110, 760, 'ЭНДРЮ ДЖЕКСОН', 'УМЕР', hexc('#26262C'), 8.1, t, col2=INK, icon='†')
    if t > 8.92: big_card(ctx, 540, 1360, '7-Й ПРЕЗИДЕНТ США', 8.92, t, bg=RED, fg=WHITE, size=58, rot=-.03)

def s5(ctx, t):  # crowds gather: politicians, neighbours, friends
    cam(ctx, lerp(1.04, 1.1, smooth((t - 10.3)/4.3)), 540, 1050, t, 1)
    estate(ctx, t)
    big_card(ctx, 540, 260, 'ЭРМИТАЖ', 11.2, t, bg=YELLOW, size=96, rot=-.03)
    groups = [(12.72, 'ПОЛИТИКИ', [(160, M1), (300, M3)]), (13.38, 'СОСЕДИ', [(470, L2), (610, M2)]), (14.0, 'ДРУЗЬЯ', [(780, L1), (920, M3)])]
    for (t0, lab, ppl) in groups:
        if t < t0 - 0.9: continue
        walk = smooth((t - (t0 - 0.9))/0.8)
        for j, (x, o) in enumerate(ppl):
            person(ctx, x, 1420 + 380*(1 - walk) + 0*j, .42, o, dict(look=(0, -.3), run=t*7 + j if walk < 1 else 0, la=(15, 10), ra=(15, -10)))
        if t > t0:
            cx = sum(p[0] for p in ppl)/2
            big_card(ctx, cx, 860 if lab == 'СОСЕДИ' else 960, lab, t0, t, bg=WHITE, size=46)

def s6(ctx, t):  # the minister prepares his sermon
    cam(ctx, lerp(1.04, 1.1, smooth((t - 14.6)/1.6)), 540, 1050, t, 1)
    estate(ctx, t)
    person(ctx, 540, 1640, .72, REV, dict(look=(0, .5), la=(40, 100), ra=(40, 100), lid=.3, mouth=.05))
    lectern(ctx, 540, 1700, 1.0)
    book(ctx, 540, 1272, 1.0)
    tag_card(ctx, 150, 110, 780, 'СВЯЩЕННИК', 'ГОТОВИТ ПРОПОВЕДЬ', hexc('#26262C'), 14.75, t, col2=RED, icon='†')

def s7(ctx, t):  # silence
    cam(ctx, lerp(1.1, 1.14, smooth((t - 16.2)/.8)), 540, 1100, t, 0)
    estate(ctx, t)
    for i, (x, o) in enumerate(((200, M1), (540, L1), (880, M3))):
        person(ctx, x, 1760, .6, o, dict(look=(0, -.3), lid=.4, la=(15, 10), ra=(15, -10), blink=(t*3 + i) % 3 < .1))
    big_card(ctx, 540, 360, 'ТИШИНА...', 16.32, t, bg=hexc('#26262C'), fg=WHITE, size=84)

def s8(ctx, t):  # a scream from the house — choice swearing
    sh = 1 + 10*bump(t, 18.1) + 12*bump(t, 19.2) + (4 if t > 18.1 else 0)
    cam(ctx, lerp(1.0, 1.08, smooth((t - 17.0)/2.6)), 540, 1000, t, sh)
    estate(ctx, t)
    _CTX[0] = ctx
    for i, (x, o) in enumerate(((180, M2), (900, L2))):
        sc = t > 18.1
        person(ctx, x, 1760, .6, o, dict(look=(.8*(1 - 2*i), -.6) if sc else (0, 0), flip=1 - 2*i, brow=.9 if sc else 0, mouth=.6 if sc else 0, sweat=sc, la=(15, 10), ra=(15, -10)))
    if t > 18.1:
        grawlix(ctx, 360, 640, .95, t, 18.1, txt='#@$%!', tail=(1, 1), rot=-.06)
    if t > 18.6:
        grawlix(ctx, 760, 520, .8, t, 18.6, txt='&*!#@', tail=(-1, 1), rot=.07)
    big_card(ctx, 540, 260, 'КРИК!', 18.1, t, bg=YELLOW, size=100, rot=-.03) if t > 18.1 else None
    if t > 19.2: big_card(ctx, 540, 1050, 'ОТБОРНАЯ БРАНЬ!', 19.2, t, bg=RED, fg=WHITE, size=66, rot=.02)

def s9(ctx, t):  # who dared?
    cam(ctx, lerp(1.08, 1.14, smooth((t - 19.6)/.9)), 540, 1150, t, 1)
    estate(ctx, t)
    for i, (x, o) in enumerate(((200, M1), (540, L1), (880, M3))):
        lk = math.sin(t*6 + i*2)
        person(ctx, x, 1760, .6, o, dict(look=(lk, -.2), brow=.7, mouth=.3, la=(15, 10), ra=(15, -10)))
    big_card(ctx, 540, 380, 'КТО ПОСМЕЛ?', 19.72, t, bg=WHITE, size=88, rot=-.02)
    qmark(ctx, 220, 1000, 150, t, 19.9); qmark(ctx, 860, 980, 150, t, 20.1)

def s10(ctx, t):  # reveal: Poll, Jackson's grey parrot, bought for Rachel
    cam(ctx, lerp(1.0, 1.06, smooth((t - 20.5)/4.0)), 540, 1000, t, 1 + 6*bump(t, 20.86))
    parlor(ctx, t)
    if t > 23.66:
        k = back_out((t - 23.66)/.35)
        ctx.save(); ctx.translate(840, 1000); ctx.scale(k, k); ctx.translate(-840, -1000)
        frame_portrait(ctx, 840, 1000, 300, 400, RACH, pose=dict(smile=.5))
        heart(ctx, 940, 830, 0.9)
        ctx.restore()
    perch(ctx, 400, 1150, 1.0)
    parrot(ctx, 400, 1150, 1.05, t, flap=0, talk=0, look=(.5, 0) if t < 23.66 else (1, -.3), angry=0)
    big_card(ctx, 540, 260, 'ЭТО ПОЛЛ!', 20.86, t, bg=YELLOW, size=100, rot=-.03)
    if t > 21.42: big_card(ctx, 540, 440, 'СЕРЫЙ ПОПУГАЙ', 21.42, t, bg=WHITE, size=64, rot=.02)
    if t > 23.66: big_card(ctx, 620, 1330, 'ДЛЯ ЖЕНЫ РЭЙЧЕЛ', 23.66, t, bg=RED, fg=WHITE, size=54, rot=-.02)

def s11(ctx, t):  # saw the crowd, got excited, swore loud and long
    calm = t < 25.38
    cam(ctx, lerp(1.0, 1.08, smooth((t - 24.5)/4.9)), 540, 1000, t, 1 if calm else 4 + 8*bump(t, 26.82))
    parlor(ctx, t)
    _CTX[0] = ctx
    perch(ctx, 330, 1080, .95)
    parrot(ctx, 330, 1080, 1.0, t, flap=0 if calm else 1.0, talk=0 if calm else talking(t, 25.38, 29.5), angry=0 if calm else 1, look=(1, .2))
    person(ctx, 860, 1760, .62, REV, ears_pose() if t > 26.16 else dict(look=(-.8, -.3), brow=.6, mouth=.4))
    if calm:
        qmark(ctx, 330, 300, 0, t, 99)
        big_card(ctx, 540, 260, 'УВИДЕЛ ТОЛПУ', 24.6, t, bg=WHITE, size=80, rot=-.03)
    else:
        for k, (x, y, txt, t0, tl) in enumerate(((640, 260, '#@$%!', 25.4, (-1, 1)), (180, 380, '%&#!', 26.16, (1, 1)), (700, 520, '@*#$!', 26.82, (-1, 1)), (280, 160, '!#@%&', 27.36, (1, 1)))):
            grawlix(ctx, x, y, .72, t, t0, txt=txt, tail=tl, rot=(-.08 if k % 2 else .06))
        if t > 26.82: big_card(ctx, 400, 1230, 'ГРОМКО И ДОЛГО!', 26.82, t, bg=RED, fg=WHITE, size=64, rot=.02)

def s12(ctx, t):  # the parrot had to be carried out of the house
    cam(ctx, lerp(1.04, 1.1, smooth((t - 29.4)/1.8)), 540, 1050, t, 1)
    estate(ctx, t)
    k = smooth((t - 29.5)/1.6)
    x = lerp(380, 640, k)
    ra = (140, 10)
    person(ctx, x, 1640, .6, SERV, dict(look=(.8, -.2), la=(15, 10), ra=ra, run=t*8, smile=0, brow=.6, sweat=True))
    hx, hy = hand(1, ra, x, 1640, .6)
    cage(ctx, hx, hy + 540*.55 - 14, .55, t, talk=talking(t, 29.4, 31.3), flap=.7, angry=1, look=(-1, 0))
    big_card(ctx, 540, 260, 'УНЕСТИ ИЗ ДОМА!', 30.28, t, bg=YELLOW, size=76, rot=-.03)

def s13(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 31.2)/2.0)), 540, 1000, t, 1)
    estate(ctx, t)
    cage(ctx, 540, 1700, .9, t, talk=0, flap=0, angry=.6, look=(.6, -.2))
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 31.26, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.5), (s2, 5.0), (s3, 7.6), (s4, 10.3), (s5, 14.6), (s6, 16.2), (s7, 17.0), (s8, 19.6), (s9, 20.5), (s10, 24.5), (s11, 29.4), (s12, 31.2), (s13, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
