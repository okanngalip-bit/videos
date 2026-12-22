exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: Peter the dentist?!
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.1)), 540, 1000, t, 1 + 8*bump(t, 1.96))
    rays(ctx, t, base=hexc('#2F5A3A'), col=(1, .85, .45))
    pose = dict(look=(.4, -.2), la=(25, 15), ra=(125, 15) if t > 1.5 else (25, 15), smile=.9 if t > 1.5 else .4, brow=.5)
    peter(ctx, 540, 1500, .8, pose)
    if t > 1.5:
        hx, hy = hand(1, (125, 15), 540, 1500, .8)
        pliers(ctx, hx, hy, .9*back_out((t - 1.5)/.35), rot=.6, open_a=.08 + .1*abs(math.sin(t*7)))
    big_card(ctx, 540, 250, 'ПЁТР I', 1.06, t, bg=WHITE, size=110, rot=-.03)
    if t > 1.96: big_card(ctx, 540, 430, 'ЗУБНОЙ ВРАЧ?!', 1.96, t, bg=YELLOW, size=84, rot=.03)
    if t > 2.44: tooth(ctx, 170, 760, .9, rot=-.3, sparkle=1, t=t); tooth(ctx, 920, 700, .7, rot=.3)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.1)/1.4)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    ear = t > 3.66
    pose = dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3)
    peter(ctx, 540, 1500, .8, pose)
    big_card(ctx, 540, 260, 'НЕТ?', 3.16, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 3.66, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # Amsterdam
    cam(ctx, lerp(1.0, 1.06, smooth((t - 4.5)/1.65)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    cols = [hexc('#B5563E'), hexc('#E3B66A'), hexc('#6E8B9E'), hexc('#C9805A'), hexc('#8E6A4A')]
    for i, hx in enumerate((-160, 90, 330, 590, 840)):
        gable_house(ctx, hx, 1150, 240, 620 + (i % 2)*90, cols[i])
    canal(ctx, 1150, t)
    setc(ctx, hexc('#9C7A55')); ctx.rectangle(-800, 1380, 2700, 1100); ctx.fill()   # quay
    setc(ctx, hexc('#8A6A48')); ctx.rectangle(-800, 1380, 2700, 24); ctx.fill()
    walk = smooth((t - 4.5)/1.6)
    peter(ctx, lerp(260, 560, walk), 1720, .62, dict(look=(.6, -.1), la=(20, 10), ra=(20, 10), run=t*7, smile=.6))
    big_card(ctx, 540, 260, 'АМСТЕРДАМ', 4.62, t, bg=RED, fg=WHITE, size=96, rot=-.02)

def s4(ctx, t):  # lessons with anatomist Ruysch
    cam(ctx, lerp(1.0, 1.06, smooth((t - 6.15)/2.45)), 540, 1000, t, 1)
    office(ctx, hexc('#8E7A5E'), hexc('#836F54'))
    skeleton_chart(ctx, 400, 560, 300, 300)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-60, 900, 340, 24); ctx.fill(); ctx.rectangle(800, 900, 340, 24); ctx.fill()
    for jx, c in ((40, hexc('#C9D98A')), (170, hexc('#E3B66A'))): jar(ctx, jx, 900, .7, c)
    for jx, c in ((900, hexc('#9FC3D6')), (1030, hexc('#C9D98A'))): jar(ctx, jx, 900, .7, c)
    talk = 6.3 <= t < 7.6
    person(ctx, 300, 1440, .66, RUY, dict(look=(.8, 0), la=(25, 15), ra=(150, 40) if talk else (25, 15), mouth=mtalk(t, 6.3, 7.6), brow=.3))
    if talk or t > 7.6:
        hx, hy = hand(1, (150, 40) if talk else (25, 15), 300, 1440, .66); tooth(ctx, hx + 20, hy - 60, .5)
    peter(ctx, 790, 1440, .7, dict(look=(-.8, 0), la=(70, 70), ra=(25, 15), smile=.8 if t > 7.84 else 0, brow=.4), flip=-1)
    tag_card(ctx, 110, 210, 860, 'АНАТОМ', 'ФРЕДЕРИК РЮЙШ', hexc('#2F4A6B'), 6.24, t, icon='Р')
    if t > 7.84: big_card(ctx, 540, 500, 'МЕДИЦИНА!', 7.84, t, bg=YELLOW, size=80, rot=.02)

def s5(ctx, t):  # instrument case
    cam(ctx, lerp(1.0, 1.08, smooth((t - 8.6)/2.7)), 540, 1050, t, 1 + 5*bump(t, 10.18))
    rays(ctx, t, base=hexc('#3F6E4E'), col=(1, .9, .5))
    table(ctx, 1260)
    toolcase(ctx, 540, 1270, 1.25, smooth((t - 9.3)/.8), t)
    big_card(ctx, 540, 260, 'ВСЮДУ С СОБОЙ', 9.18, t, bg=WHITE, size=78, rot=-.02)
    if t > 10.18: big_card(ctx, 540, 430, 'НАБОР ИНСТРУМЕНТОВ', 10.18, t, bg=YELLOW, size=62, rot=.02)

def s6(ctx, t):  # courtier complains -> pliers
    cam(ctx, lerp(1.0, 1.07, smooth((t - 11.3)/3.8)), 540, 1000, t, 1 + 9*bump(t, 14.5))
    bg_hall(ctx)
    pulled = t > 14.5
    courtier(ctx, 330, 1440, .7, CRT1, dict(look=(.5, -.2), la=(25, 15), ra=(165, 150) if not pulled else (25, 15),
             brow=1, mouth=mtalk(t, 11.4, 13.4) if not pulled else .9, sweat=True))
    if not pulled: bandage(ctx, 330, 1440, .7, swell=.8)
    come = smooth((t - 13.54)/.45)
    px = lerp(1250, 780, come)
    pr = (100, 0) if t > 14.06 else (25, 15)
    peter(ctx, px, 1440, .74, dict(look=(-.8, 0), la=(25, 15), ra=pr, smile=1, brow=.6, run=t*8 if come < 1 else 0), flip=-1)
    if t > 14.06:
        hx, hy = hand(1, pr, px, 1440, .74, flip=-1)
        pliers(ctx, hx, hy, .9, rot=-1.85 if not pulled else -1.5, open_a=.05)
    if pulled:
        k = clamp((t - 14.5)/.6)
        tooth(ctx, lerp(370, 560, k), lerp(1010, 640, k) + 300*k*k, .5, rot=k*6, sparkle=0.6, t=t)
    big_card(ctx, 540, 250, 'ОЙ, ЗУБ!', 12.04, t, bg=WHITE, size=96, rot=-.03)
    if t > 14.5: big_card(ctx, 540, 430, 'ЩИПЦЫ!', 14.5, t, bg=YELLOW, size=96, rot=.03)

def s7(ctx, t):  # sailors
    cam(ctx, lerp(1.0, 1.06, smooth((t - 15.1)/1.6)), 540, 1000, t, 1)
    port(ctx, t)
    for i, (x, sc) in enumerate(((250, .62), (520, .66), (800, .62))):
        person(ctx, x, 1560 + (i % 2)*40, sc, SAIL, dict(look=(0, 0), la=(25, 15), ra=(165, 150), brow=.8, mouth=.5, sweat=i == 1))
        bandage(ctx, x, 1560 + (i % 2)*40, sc, swell=.7)
    big_card(ctx, 540, 260, 'МАТРОСЫ', 16.02, t, bg=hexc('#2F4A6B'), fg=WHITE, size=96, rot=-.02)

def s8(ctx, t):  # general Apraksin and Menshikov's wife
    cam(ctx, lerp(1.0, 1.06, smooth((t - 16.7)/2.15)), 540, 1000, t, 1 + 5*bump(t, 18.04))
    bg_palace(ctx)
    courtier(ctx, 300, 1460, .7, APR, dict(look=(.3, 0), la=(25, 15), ra=(165, 150), brow=.8, mouth=.4))
    cuffs(ctx, 300, 1460, .7, dict(la=(25, 15), ra=(165, 150)))
    setc(ctx, hexc('#2F5DA8')); ctx.save(); ctx.rectangle(300 - 84, 1460 - 560*.7*1.0 - 30, 168, 240); ctx.clip()
    ctx.set_line_width(30); ctx.move_to(300 - 90, 1460 - 560*.7 - 20); ctx.line_to(300 + 90, 1460 - 360*.7); ctx.stroke(); ctx.restore()
    bandage(ctx, 300, 1460, .7, swell=.8)
    if t > 17.74:
        k = back_out((t - 17.74)/.4)
        ctx.save(); ctx.translate(790, 1460); ctx.scale(k, k); ctx.translate(-790, -1460)
        person(ctx, 790, 1460, .62, MENSH, dict(look=(-.4, 0), la=(25, 15), ra=(165, 150), brow=.8, mouth=.3), )
        bandage(ctx, 790, 1460, .62, swell=.8)
        ctx.restore()
    tag_card(ctx, 110, 180, 860, 'ПАЦИЕНТ', 'ГЕНЕРАЛ АПРАКСИН', RED, 16.76, t, icon='Г')
    tag_card(ctx, 110, 400, 860, 'И ДАЖЕ', 'ЖЕНА МЕНШИКОВА', hexc('#C74B5A'), 18.04, t, icon='Ж')

def s9(ctx, t):  # courtiers hide
    cam(ctx, lerp(1.0, 1.06, smooth((t - 18.85)/2.55)), 540, 1000, t, 1)
    bg_palace(ctx)
    # Peter searching in the middle
    look = math.sin(t*3)
    peter(ctx, 540, 1500, .66, dict(look=(look, 0), la=(25, 15), ra=(140, 20), smile=.6, brow=.5))
    hx, hy = hand(1, (140, 20), 540, 1500, .66); pliers(ctx, hx, hy, .7, rot=.3)
    # courtiers peeking from behind curtains
    peek = smooth((t - 19.5)/.4)*(0.6 + 0.4*math.sin(t*2))
    for (x, o, fl) in ((lerp(140, 230, peek), CRT2, 1), (lerp(940, 850, peek), CRT3, -1)):
        courtier(ctx, x, 1300, .55, o, dict(look=(.8*fl, 0), la=(25, 15), ra=(165, 150), brow=1, mouth=.2, sweat=True), flip=fl)
        bandage(ctx, x, 1300, .55, swell=.8) if fl == 1 else None
        if fl == -1:
            ctx.save(); ctx.translate(2*x, 0); ctx.scale(-1, 1); bandage(ctx, x, 1300, .55, swell=.8); ctx.restore()
    setc(ctx, hexc('#8E2F2A')); ctx.rectangle(-200, 200, 320, 1300); ctx.fill(); ctx.rectangle(960, 200, 320, 1300); ctx.fill()
    setc(ctx, hexc('#7A2622'))
    for i in range(4): ctx.rectangle(-180 + i*80, 200, 22, 1300); ctx.fill(); ctx.rectangle(980 + i*80, 200, 22, 1300); ctx.fill()
    big_card(ctx, 540, 260, 'ТСС! НЕ ЗАМЕТИЛ?', 19.84, t, bg=WHITE, size=70, rot=-.02)

def s10(ctx, t):  # where are the teeth now?
    cam(ctx, lerp(1.0, 1.08, smooth((t - 21.4)/1.5)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    tooth(ctx, 540, 1100, 2.4, rot=math.sin(t*3)*.15)
    big_card(ctx, 540, 260, 'ГДЕ ЭТИ ЗУБЫ', 21.76, t, bg=WHITE, size=84, rot=-.02)
    if t > 22.32: big_card(ctx, 540, 420, 'СЕЙЧАС?', 22.32, t, bg=YELLOW, size=90, rot=.03)
    qmark(ctx, 170, 820, 190, t, 21.5); qmark(ctx, 920, 780, 170, t, 21.6)

def s11(ctx, t):  # 73 teeth
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.9)/2.5)), 540, 1000, t, 1 + 6*bump(t, 23.68))
    office(ctx, hexc('#6B7F6A'), hexc('#617460'))
    vitrine(ctx, 140, 700, 800, 600, 73, t, 23.0)
    n = int(clamp((t - 23.0)/1.3)*73)
    big_card(ctx, 540, 300, f'{max(n, 1)} ЗУБА' if n < 73 else '73 ЗУБА', 22.96, t, bg=YELLOW, size=100, rot=-.02)
    if t > 24.56: big_card(ctx, 540, 530, 'ВЫРВАЛ САМ ЦАРЬ', 24.56, t, bg=RED, fg=WHITE, size=62, rot=.02)

def s12(ctx, t):  # Kunstkamera
    cam(ctx, lerp(1.0, 1.06, smooth((t - 25.4)/1.4)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    canal(ctx, 1360, t)
    setc(ctx, hexc('#C9B48A')); ctx.rectangle(-800, 1300, 2700, 60); ctx.fill()
    kunstkamera(ctx, 540, 1300, .7)
    tag_card(ctx, 110, 150, 860, 'САНКТ-ПЕТЕРБУРГ', 'КУНСТКАМЕРА', hexc('#3E6E5A'), 25.94, t, icon='К')

def s13(ctx, t):  # some are healthy!
    cam(ctx, lerp(1.04, 1.12, smooth((t - 26.8)/1.5)), 540, 1000, t, 1 + 8*bump(t, 27.68))
    rays(ctx, t, base=hexc('#3F6E4E'), col=(1, .9, .5))
    tooth(ctx, 540, 1050, 2.6, rot=math.sin(t*2.5)*.1, sparkle=1 if t > 27.68 else 0, t=t)
    if t > 27.68:  # smiley face on the healthy tooth
        setc(ctx, hexc('#141414')); circle(ctx, 490, 950, 16); ctx.fill(); circle(ctx, 590, 950, 16); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ctx.move_to(500, 1000); ctx.curve_to(520, 1040, 560, 1040, 580, 1000); ctx.close_path(); ctx.fill()
    big_card(ctx, 540, 260, 'А СРЕДИ НИХ…', 26.92, t, bg=WHITE, size=80, rot=-.02)
    if t > 27.68: big_card(ctx, 540, 430, 'ЗДОРОВЫЕ!', 27.68, t, bg=GREEN, fg=WHITE, size=96, rot=.03)

def s14(ctx, t):  # punishment for skipping assemblies
    cam(ctx, lerp(1.0, 1.07, smooth((t - 28.3)/4.6)), 540, 1000, t, 1 + 6*bump(t, 31.28))
    ballroom(ctx, t)
    for i, (x, o) in enumerate(((140, DAM1), (380, CRT1), (640, DAM2), (900, CRT3))):
        dancer(ctx, x, 1180, .38, o, t, i*1.3)
    if t > 31.28: big_card(ctx, 540, 520, 'АССАМБЛЕЯ', 31.28, t, bg=GOLD, fg=WHITE, size=70, rot=.02)
    sneak = smooth((t - 29.4)/1.0)
    for i, (x, o) in enumerate(((lerp(300, 220, sneak), BOY1), (lerp(560, 480, sneak), BOY2))):
        person(ctx, x, 1700, .64, o, dict(look=(-.6, 0), la=(25, 15), ra=(165, 150), brow=1, mouth=mtalk(t, 31.9, 32.8), beard=140))
        bandage(ctx, x, 1700, .64, swell=.6)
    come = smooth((t - 31.96)/.5)
    px = lerp(1250, 820, come)
    big_card(ctx, 540, 250, 'ПРОГУЛЯЛ БАЛ?', 29.12, t, bg=WHITE, size=78, rot=-.02)
    if t < 31.96: return
    peter(ctx, px, 1700, .72, dict(look=(-.8, 0), la=(25, 15), ra=(140, 20), smile=1, brow=.7), flip=-1)
    hx, hy = hand(1, (140, 20), px, 1700, .72, flip=-1); pliers(ctx, hx, hy, .9, rot=-.6, open_a=.1 + .1*abs(math.sin(t*8)))

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 32.9)/2.3)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    ra = (125 + 8*math.sin(t*8), 15)
    peter(ctx, 540, 1500, .8, dict(look=(.4, -.2), la=(25, 15), ra=ra, smile=1, brow=.4))
    hx, hy = hand(1, ra, 540, 1500, .8)
    pliers(ctx, hx, hy, .9, rot=.6, open_a=.04); tooth(ctx, hx + 150*math.sin(.6) + 15, hy - 150*math.cos(.6) - 40, .45, rot=.6)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 33.02, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.1), (s2, 4.5), (s3, 6.15), (s4, 8.6), (s5, 11.3), (s6, 15.1), (s7, 16.7), (s8, 18.85), (s9, 21.4), (s10, 22.9), (s11, 25.4), (s12, 26.8), (s13, 28.3), (s14, 32.9), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
