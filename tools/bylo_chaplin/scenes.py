exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: Charlie Chaplin was stolen?
    cam(ctx, lerp(1.0, 1.08, smooth(t/2.78)), 540, 1000, t, 1 + 8*bump(t, 1.36))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    film_strip(ctx, 540, 1180, 1400, rot=-0.08)
    ra = (130 + 6*math.sin(t*6), 20)
    chaplin(ctx, 540, 1500, .78, dict(look=(.3, -.2), la=(20, 10), ra=ra, smile=.8, brow=.3))
    hx, hy = hand(1, ra, 540, 1500, .78); film_reel(ctx, hx + 40, hy - 70, 95, t*3)
    big_card(ctx, 540, 250, 'ЧАРЛИ ЧАПЛИН', 1.92, t, bg=WHITE, size=92, rot=-.03)
    if t > 1.36: big_card(ctx, 540, 440, 'УКРАЛИ?!', 1.36, t, bg=YELLOW, size=88, rot=.03)

def s2(ctx, t):  # after his death: grave
    cam(ctx, lerp(1.04, 1.12, smooth((t - 2.78)/1.27)), 540, 1050, t, 1)
    sky(ctx, hexc('#9CB4C8'), hexc('#E9E2CF')); clouds(ctx, t)
    mountains(ctx, 1000); ground(ctx, 1000)
    for tx in (-80, 1160): tombstone(ctx, tx, 1260, .7, lines=('', ''), flowers=False)
    tombstone(ctx, 540, 1350, 1.15)
    big_card(ctx, 540, 280, 'ПОСЛЕ СМЕРТИ?!', 3.4, t, bg=YELLOW, size=80, rot=-.02)

def s3(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.05)/1.6)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    ear = t > 4.68
    pose = dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3)
    person(ctx, 540, 1500, .8, VIL, pose)
    big_card(ctx, 540, 260, 'НЕТ?', 4.13, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.68, t, bg=YELLOW, size=72, rot=.02)

def s4(ctx, t):  # March 1978, Switzerland
    u = smooth((t - 5.65)/3.7)
    cam(ctx, lerp(1.0, 1.1, u), lerp(470, 610, u), 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    mountains(ctx, 980); lake(ctx, 900, 200, t)
    ground(ctx, 1100, hexc('#8FB06A'), hexc('#7FA05A'))
    chalet(ctx, 80, 1180, 260, 240); chalet(ctx, 720, 1220, 300, 280, col=hexc('#E3B6A8'), roof=hexc('#5A3A26'))
    if t > 8.6: swiss_flag(ctx, 440, 900 - 90*back_out((t - 8.6)/.4), 1.0, t)
    big_card(ctx, 540, 270, 'МАРТ 1978', 5.73, t, bg=WHITE, size=96, rot=-.03)
    if t > 8.6: big_card(ctx, 540, 460, 'ШВЕЙЦАРИЯ', 8.6, t, bg=RED, fg=WHITE, size=78, rot=.03)

def s5(ctx, t):  # died on Christmas
    cam(ctx, lerp(1.0, 1.07, smooth((t - 9.35)/1.9)), 540, 980, t, 1)
    setc(ctx, hexc('#5A4A6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#4E3F5E'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#6E4428')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    xmas_tree(ctx, 190, 1300, 1.1, t)
    setc(ctx, WOOD2); rrect(ctx, 380, 1150, 560, 60, 10); ctx.fill(); ctx.rectangle(420, 1210, 40, 120); ctx.fill(); ctx.rectangle(860, 1210, 40, 120); ctx.fill()
    frame_portrait(ctx, 660, 810, .95, t)
    candle(ctx, 470, 1150, 1.0, t); candle(ctx, 850, 1150, 1.0, t)
    big_card(ctx, 540, 250, 'РОЖДЕСТВО 1977', 10.58, t, bg=WHITE, size=80, rot=-.02)

def s6(ctx, t):  # two months later the grave is dug up
    cam(ctx, lerp(1.0, 1.08, smooth((t - 11.25)/2.7)), 540, 1050, t, 1 + 6*bump(t, 13.3))
    sky(ctx, hexc('#B9C9D6'), hexc('#EDE6D6')); clouds(ctx, t)
    mountains(ctx, 980); ground(ctx, 980)
    tombstone(ctx, 330, 1080, .9, flowers=False)
    pit(ctx, 360, 1200, 420, 130)
    shovel(ctx, 820, 1240, .9, rot=.35)
    shock = t > 13.28
    person(ctx, 870, 1560, .66, KEEP, dict(look=(-1, .2), la=(150, 40) if shock else (20, 10), ra=(150, 40) if shock else (20, 10), mouth=.9 if shock else .1, brow=.9 if shock else .2, sweat=shock), )
    big_card(ctx, 540, 270, '2 МЕСЯЦА СПУСТЯ', 11.66, t, bg=WHITE, size=74, rot=-.02)
    if shock: big_card(ctx, 540, 450, 'МОГИЛА РАЗРЫТА!', 13.28, t, bg=YELLOW, size=70, rot=.02)

def s7(ctx, t):  # no coffin!
    cam(ctx, lerp(1.15, 1.3, smooth((t - 13.98)/.95)), 540, 1050, t, 4 + 10*bump(t, 14.48))
    ground(ctx, -400, DIRT, DIRT2)
    pit(ctx, 540, 1050, 900, 520, mound=False)
    setc(ctx, (1, 1, 1, .08)); ellipse(ctx, 540, 1080, 300, 120); ctx.fill()
    qmark(ctx, 540, 1180, 300, t, 14.1, col=YELLOW)
    big_card(ctx, 540, 380, 'ГРОБА НЕТ!', 14.05, t, bg=RED, fg=WHITE, size=96, rot=-.03)

def s8(ctx, t):  # ransom call to Oona
    cam(ctx, lerp(1.0, 1.06, smooth((t - 14.92)/4.2)), 540, 980, t, 1)
    setc(ctx, hexc('#C9B48A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#BBA67C'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#7A5A3E')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    # Oona with the phone (left)
    picked = t > 15.88
    ra = PHONE_ARM if picked else (40, 20)
    oona(ctx, 330, 1500, .7, dict(look=(.8, -.1), la=(20, 10), ra=ra, brow=.6 if t > 16.4 else .2, mouth=.6 if t > 16.4 else 0))
    setc(ctx, WOOD2); rrect(ctx, 60, 1180, 330, 40, 8); ctx.fill(); ctx.rectangle(90, 1220, 30, 200); ctx.fill(); ctx.rectangle(330, 1220, 30, 200); ctx.fill()
    phone(ctx, 180, 1182, .7, handset=not picked, ring=0 if picked else 1, t=t)
    if picked:
        on_phone(ctx, 330, 1500, .7)
    # caller in a booth (right), in a bubble
    k = clamp((t - 15.88)/.3)
    if k > 0:
        ctx.save(); ctx.translate(800, 820); ctx.scale(back_out(k), back_out(k))
        setc(ctx, (0, 0, 0, .25)); circle(ctx, 8, 12, 250); ctx.fill()
        setc(ctx, hexc('#3A4560')); circle(ctx, 0, 0, 250); ctx.fill()
        ctx.save(); circle(ctx, 0, 0, 240); ctx.clip()
        booth(ctx, 0, 380, .6)
        person(ctx, 0, 330, .44, CALLER, dict(look=(-.5, 0), lid=.5, brow=-.6, la=(20, 10), ra=PHONE_ARM, mouth=mtalk(t, 16.0, 18.7)))
        fedora(ctx, 0, 330, .44, hexc('#2A2622'))
        setc(ctx, CALLER['top']); on_phone(ctx, 0, 330, .44)
        booth_front(ctx, 0, 380, .6)
        ctx.restore(); ctx.restore()
    big_card(ctx, 330, 250, 'УНА ЧАПЛИН', 15.67, t, bg=WHITE, size=70, rot=-.03)
    if t > 16.4: big_card(ctx, 760, 1180, '$600 000', 16.4, t, bg=YELLOW, size=80, rot=.04)

def s9(ctx, t):  # "Charlie would have thought it ridiculous"
    cam(ctx, lerp(1.04, 1.12, smooth((t - 19.15)/2.75)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    ra = PHONE_ARM
    oona(ctx, 540, 1550, .82, dict(look=(-.3, -.3), la=(80, 80), ra=ra, brow=-.4, lid=.35, smile=.35 if t > 20.9 else 0, mouth=mtalk(t, 19.56, 21.4, 11)*0.6))
    on_phone(ctx, 540, 1550, .82)
    big_card(ctx, 540, 300, '«ЧАРЛИ СЧЁЛ БЫ', 20.2, t, bg=WHITE, size=66, rot=-.02)
    if t > 21.32: big_card(ctx, 540, 470, 'ЭТО НЕЛЕПЫМ»', 21.32, t, bg=YELLOW, size=72, rot=.02)

def s10(ctx, t):  # refused to pay
    cam(ctx, lerp(1.06, 1.1, smooth((t - 21.9)/1.15)), 540, 980, t, 2 + 8*bump(t, 22.34))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    money_bag(ctx, 540, 1000, 1.6)
    if t > 22.34:
        k = back_out((t - 22.34)/.3); ctx.save(); ctx.translate(540, 960); ctx.scale(k, k); ctx.rotate(-.2)
        setc(ctx, RED); ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-260, -260); ctx.line_to(260, 260); ctx.move_to(260, -260); ctx.line_to(-260, 260); ctx.stroke(); ctx.restore()
    big_card(ctx, 540, 300, 'ПЛАТИТЬ?', 21.95, t, bg=WHITE, size=92, rot=-.02)
    if t > 22.34: big_card(ctx, 540, 1330, 'НИ ЦЕНТА!', 22.34, t, bg=YELLOW, size=80, rot=.03)

def s11(ctx, t):  # phone tapping
    cam(ctx, lerp(1.0, 1.07, smooth((t - 23.05)/2.0)), 540, 1000, t, 1)
    setc(ctx, hexc('#6B7F6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#617460'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    cop(ctx, 760, 1560, .72, dict(look=(-.7, .3), la=(20, 10), ra=(60, 70), brow=.6, mouth=.1))
    headphones(ctx, 760, 1560, .72)
    person(ctx, 300, 1560, .68, DET, dict(look=(.8, .1), la=(20, 10), ra=(70, 80), brow=.5, mouth=mtalk(t, 23.14, 24.6)*0.5))
    setc(ctx, WOOD2); rrect(ctx, 60, 1180, 960, 46, 8); ctx.fill(); ctx.rectangle(110, 1226, 40, 300); ctx.fill(); ctx.rectangle(930, 1226, 40, 300); ctx.fill()
    tape_recorder(ctx, 540, 1100, .7, t, spin=t > 24.56)
    phone(ctx, 860, 1182, .5)
    big_card(ctx, 540, 270, 'ПРОСЛУШКА', 24.56, t, bg=YELLOW, size=90, rot=-.03)

def s12(ctx, t):  # 200 phone booths
    u = smooth((t - 25.05)/2.35)
    cam(ctx, lerp(1.15, 0.95, u), 540, 1050, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    mountains(ctx, 900); ground(ctx, 900, hexc('#9C9A92'), hexc('#8A8880'))
    for r, (yb, sc) in enumerate(((1000, .32), (1150, .42), (1340, .55))):
        for k in range(7 - r*2):
            bx = 540 + (k - (6 - r*2)/2)*(900/(7 - r*2) + r*40)
            booth(ctx, bx, yb, sc, col=hexc('#E2B23C'))
            if (k + r) % 2 == 0:
                cop(ctx, bx + 130*sc*2.2*(-1 if k % 2 else 1), yb + 10, sc*0.55, dict(look=(1 if k % 2 else -1, 0), la=(20, 10), ra=(20, 10), brow=.5), outfit=POL2 if r == 1 else POL)
    big_card(ctx, 540, 280, '200 БУДОК', 25.73, t, bg=WHITE, size=96, rot=-.03)

def s13(ctx, t):  # who got caught?
    cam(ctx, lerp(1.08, 1.16, smooth((t - 27.4)/1.0)), 540, 1000, t, 1 + 6*bump(t, 27.96))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    booth(ctx, 540, 1500, .9)
    person(ctx, 540, 1430, .6, CALLER, dict(look=(.8 if t > 27.96 else -.4, -.2), la=(20, 10), ra=PHONE_ARM, brow=.9 if t > 27.96 else -.5, mouth=.8 if t > 27.96 else .1, sweat=t > 27.96))
    fedora(ctx, 540, 1430, .6, hexc('#2A2622'))
    on_phone(ctx, 540, 1430, .6)
    booth_front(ctx, 540, 1500, .9)
    big_card(ctx, 540, 250, 'КТО ПОПАЛСЯ?', 27.49, t, bg=WHITE, size=84, rot=-.03)

def s14(ctx, t):  # two car mechanics
    cam(ctx, lerp(1.0, 1.06, smooth((t - 28.42)/1.55)), 540, 1000, t, 1 + 6*bump(t, 28.49))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    cop(ctx, 120, 1560, .62, dict(look=(.8, 0), la=(20, 10), ra=(70, 60), brow=.5))
    cop(ctx, 960, 1560, .62, dict(look=(-.8, 0), la=(70, 60), ra=(20, 10), brow=.5), outfit=POL2)
    for x, o, lk in ((390, MECH1, .6), (690, MECH2, -.6)):
        person(ctx, x, 1580, .68, o, dict(look=(lk, .3), la=(25, -55), ra=(25, -55), brow=.8, mouth=.3, sweat=True))
    for x in (390, 690):
        lx, ly = hand(-1, (25, -55), x, 1580, .68); rx, ry = hand(1, (25, -55), x, 1580, .68)
        cuffs_link(ctx, lx, ly, rx, ry, .68)
    wrench(ctx, 250, 760, .9, rot=-.5); wrench(ctx, 830, 760, .9, rot=.5)
    big_card(ctx, 540, 250, '2 АВТОМЕХАНИКА', 28.49, t, bg=WHITE, size=76, rot=-.03)

def s15(ctx, t):  # cornfield, 1.5 km from home
    u = smooth((t - 29.95)/3.65)
    cam(ctx, lerp(1.0, 1.08, u), 540, 1050, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    mountains(ctx, 900); ground(ctx, 900, hexc('#B9A86A'), hexc('#A8985E'))
    chalet(ctx, 820, 930, 170, 150, col=hexc('#E9D9B0'))
    for k in range(14): corn(ctx, -60 + k*85, 1000, 300, t, k)
    pit(ctx, 520, 1260, 560, 170)
    coffin(ctx, 520, 1240, .75, rot=-.05)
    cop(ctx, 230, 1560, .6, dict(look=(.6, .3), la=(20, 10), ra=(150, 60), brow=.4))
    shovel(ctx, 330, 1180, .8, rot=.25)
    for k in range(6): corn(ctx, -100 + k*230, 1700, 420, t, k*2)
    if t > 31.92: sign_post(ctx, 880, 1400, .9, '1,5 КМ', arrow=1)
    big_card(ctx, 540, 270, 'КУКУРУЗНОЕ ПОЛЕ', 30.99, t, bg=YELLOW, size=70, rot=-.02)

def s16(ctx, t):  # now under concrete. just in case
    cam(ctx, lerp(1.0, 1.07, smooth((t - 33.6)/2.3)), 540, 1050, t, 1 + 6*bump(t, 34.66))
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    mountains(ctx, 980); ground(ctx, 980)
    tombstone(ctx, 540, 1080, .85)
    slab(ctx, 540, 1330, 620, 210, wet=1 - clamp((t - 34.7)/1.0))
    mixer(ctx, 940, 1200, .9, t)
    pour(ctx, 1000, 930, 760, 1110, clamp((t - 33.7)/.4) if t < 35.2 else 0)
    person(ctx, 150, 1600, .62, KEEP, dict(look=(.7, .2), la=(20, 10), ra=(140, 60), smile=.6 if t > 35.1 else 0, brow=.3))
    hx, hy = hand(1, (140, 60), 150, 1600, .62)
    setc(ctx, hexc('#8A94A0')); ctx.move_to(hx, hy); ctx.line_to(hx + 60, hy - 30); ctx.line_to(hx + 70, hy + 40); ctx.close_path(); ctx.fill()
    big_card(ctx, 540, 260, 'ПОД БЕТОНОМ', 34.66, t, bg=WHITE, size=90, rot=-.03)
    if t > 35.1: big_card(ctx, 540, 440, 'НА ВСЯКИЙ СЛУЧАЙ', 35.1, t, bg=YELLOW, size=64, rot=.02)

def s17(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 35.92)/2.2)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    film_strip(ctx, 540, 1250, 1400, rot=.06)
    frame_portrait(ctx, 540, 880, 1.05, t, ribbon=False)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.0, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 2.78), (s2, 4.05), (s3, 5.65), (s4, 9.35), (s5, 11.25), (s6, 13.98), (s7, 14.92), (s8, 19.15), (s9, 21.9), (s10, 23.05), (s11, 25.05), (s12, 27.4), (s13, 28.42), (s14, 29.95), (s15, 33.6), (s16, 35.92), (s17, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
