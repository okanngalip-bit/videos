exec(open('props.py').read())
exec(open('ng_props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: New Year... on 1 September?
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.95)), 540, 1000, t, 1 + 8*bump(t, 3.07))
    rays(ctx, t, base=hexc('#2F5A3A'), col=(1, .85, .45))
    falling_leaves(ctx, t, 3.0)
    surprised = t > 3.07
    peter(ctx, 540, 1500, .8, dict(look=(.5, -.4) if surprised else (.3, -.2), la=(25, 15), ra=(125, 15), smile=0 if surprised else .8,
                                   mouth=.8 if surprised else 0, brow=1 if surprised else .4))
    big_card(ctx, 540, 250, 'НОВЫЙ ГОД', 1.68, t, bg=WHITE, size=110, rot=-.03)
    if t > 3.07: calendar_leaf(ctx, 840, 720, .75, '1', 'СЕНТЯБРЯ', back_out((t - 3.07)/.35), rot=.12, col=hexc('#C9682E'))
    if t > 3.07: big_card(ctx, 400, 470, 'В СЕНТЯБРЕ?!', 3.07, t, bg=YELLOW, size=72, rot=.03)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.95)/1.2)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    ear = t > 4.38
    pose = dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3)
    peter(ctx, 540, 1500, .8, pose)
    big_card(ctx, 540, 260, 'НЕТ?', 3.96, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 4.38, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # Moscow, end of 1699, winter
    cam(ctx, lerp(1.0, 1.07, smooth((t - 5.15)/2.55)), 540, 1000, t, 1)
    wooden_street(ctx, t)
    walk = smooth((t - 5.15)/2.5)
    person(ctx, lerp(180, 330, walk), 1560, .55, TOWN1, dict(look=(.6, 0), la=(20, 10), ra=(20, 10), run=t*7, beard=150, smile=.4))
    person(ctx, lerp(900, 760, walk), 1600, .55, TOWN2, dict(look=(-.6, 0), la=(20, 10), ra=(20, 10), run=t*7 + 1, smile=.5, flip=-1))
    snow(ctx, t)
    big_card(ctx, 540, 260, 'МОСКВА', 5.3, t, bg=RED, fg=WHITE, size=96, rot=-.02)
    if t > 5.72: big_card(ctx, 540, 450, 'КОНЕЦ 1699 ГОДА', 5.72, t, bg=WHITE, size=70, rot=.02)

def s4(ctx, t):  # year 7208 from the creation of the world
    cam(ctx, lerp(1.0, 1.06, smooth((t - 7.7)/3.75)), 540, 1000, t, 1 + 6*bump(t, 8.48))
    bg_palace(ctx)
    # scribe monk with a big chronicle board
    setc(ctx, hexc('#6E4428')); rrect(ctx, 400, 560, 560, 420, 24); ctx.fill()
    setc(ctx, hexc('#EFE2C0')); rrect(ctx, 430, 590, 500, 360, 16); ctx.fill()
    ctext(ctx, 680, 690, 'ЛЕТО', 70, hexc('#6B2A1E'))
    n = 7000 + int(clamp((t - 8.48)/0.9)*208) if t > 8.48 else 0
    ctext(ctx, 680, 860, str(max(n, 7000)) if t > 8.48 else '…', 150, RED)
    talk = 8.1 <= t < 11.4
    person(ctx, 260, 1500, .7, MONK, dict(hat='priest', beard=250, look=(.7, -.2), la=(25, 15), ra=(150, 50) if talk else (25, 15), mouth=mtalk(t, 8.1, 11.4)*0.4, brow=.2))
    if t > 10.6: big_card(ctx, 600, 300, 'ОТ СОТВОРЕНИЯ МИРА', 10.6, t, bg=YELLOW, size=60, rot=-.02)

def s5(ctx, t):  # Peter back from Europe, where the year starts on 1 January
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.45)/3.3)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    cols = [hexc('#B5563E'), hexc('#E3B66A'), hexc('#6E8B9E'), hexc('#C9805A'), hexc('#8E6A4A')]
    for i, hx in enumerate((-160, 90, 330, 590, 840)):
        gable_house(ctx, hx, 1150, 240, 620 + (i % 2)*90, cols[i])
    canal(ctx, 1150, t)
    setc(ctx, hexc('#9C7A55')); ctx.rectangle(-800, 1380, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6A48')); ctx.rectangle(-800, 1380, 2700, 24); ctx.fill()
    walk = smooth((t - 11.45)/1.6)
    peter(ctx, lerp(260, 400, walk), 1720, .62, dict(look=(.6, -.3), la=(20, 10), ra=(20, 10) if t < 13.96 else (150, 40), run=t*7 if walk < 1 else 0, smile=.7))
    big_card(ctx, 540, 260, 'ЕВРОПА', 12.8, t, bg=hexc('#2F4A6B'), fg=WHITE, size=96, rot=-.02)
    if t > 13.96: calendar_leaf(ctx, 800, 760, .8, '1', 'ЯНВАРЯ', back_out((t - 13.96)/.35), rot=.08, col=hexc('#2F6BA8'))

def s6(ctx, t):  # the decree: from 1 January, new year 1700
    cam(ctx, lerp(1.0, 1.07, smooth((t - 14.75)/4.1)), 540, 1000, t, 1 + 9*bump(t, 17.6))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .82, .4))
    k = smooth((t - 15.3)/.6)
    peter(ctx, 300, 1520, .74, dict(look=(.6, -.2), la=(25, 15), ra=(120, 20), smile=.9 if t > 17.6 else .5, brow=.6, mouth=0))
    scroll(ctx, 720, 640, 520, 700, k)
    if t > 15.99: big_card(ctx, 720, 1180, 'С 1 ЯНВАРЯ', 15.99, t, bg=WHITE, size=70, rot=-.02)
    if t > 17.6: big_card(ctx, 540, 330, '1700 ГОД!', 17.6, t, bg=YELLOW, size=120, rot=.03)

def s7(ctx, t):  # decorate gates with fir, pine, juniper
    cam(ctx, lerp(1.0, 1.06, smooth((t - 18.85)/2.65)), 540, 1000, t, 1)
    setc(ctx, hexc('#A9C4D3')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 900, 2700, 420); ctx.fill()
    setc(ctx, hexc('#6A4428'))
    for i in range(-14, 30):
        ctx.move_to(i*70, 900); ctx.line_to(i*70 + 35, 850); ctx.line_to(i*70 + 70, 900); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A5E3A')); ctx.rectangle(240, 520, 600, 800); ctx.fill()
    setc(ctx, hexc('#4F6B45')); ctx.move_to(200, 540); ctx.line_to(540, 300); ctx.line_to(880, 540); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F4F7FA')); ctx.move_to(200, 540); ctx.line_to(540, 300); ctx.line_to(880, 540); ctx.line_to(830, 540); ctx.line_to(540, 345); ctx.line_to(250, 540); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ctx.new_path(); ctx.move_to(360, 1320); ctx.line_to(360, 900); ctx.arc(540, 900, 180, math.pi, 2*math.pi); ctx.line_to(720, 1320); ctx.close_path(); ctx.fill()
    # branches pop onto the gate arch in order: fir, pine, juniper
    for i, (tt, kind, col) in enumerate(((19.4, 'fir', FIR), (20.05, 'fir', FIR2), (20.39, 'pine', hexc('#4F8A4A')), (20.6, 'pine', hexc('#4F8A4A')), (20.93, 'juniper', JUN), (21.1, 'juniper', JUN))):
        if t < tt: continue
        k = back_out((t - tt)/.3)
        side = -1 if i % 2 == 0 else 1
        fir_branch(ctx, 540 + side*30, 660 + (i//2)*90, 1.5*k, rot=math.pi if side < 0 else 0, col=col, kind=kind)
    snowground(ctx, 1300)
    person(ctx, 880, 1600, .55, TOWN3, dict(look=(-.7, -.4), la=(25, 15), ra=(160, 40), beard=120, smile=.6, flip=-1))
    snow(ctx, t, n=40)
    for (tt, txt, x, c) in ((20.05, 'ЕЛЬ', 250, FIR), (20.39, 'СОСНА', 680, hexc('#4F8A4A')), (20.93, 'МОЖЖЕВЕЛЬНИК', 540, JUN)):
        if t > tt: big_card(ctx, x, 260 if txt != 'МОЖЖЕВЕЛЬНИК' else 430, txt, tt, t, bg=c, fg=WHITE, size=64 if txt == 'МОЖЖЕВЕЛЬНИК' else 72, rot=-.02)
    if t > 20.39: pass

def s8(ctx, t):  # cannons, rockets, fires for a whole week
    cam(ctx, lerp(1.0, 1.06, smooth((t - 21.5)/3.25)), 540, 1000, t, 1 + 10*bump(t, 21.97) + 6*bump(t, 22.65))
    night_sky(ctx, hexc('#1E2A52'), hexc('#5A5A8A'))
    setc(ctx, hexc('#2A2A44'))
    for i, hx in enumerate((-200, 160, 520, 860)):
        ctx.rectangle(hx, 900, 300, 420); ctx.fill(); ctx.move_to(hx - 20, 910); ctx.line_to(hx + 150, 740); ctx.line_to(hx + 320, 910); ctx.close_path(); ctx.fill()
    snowground(ctx, 1300, hexc('#C9D2E4'), hexc('#B4BED4'))
    rec = clamp((t - 21.97)/.15)*(1 - clamp((t - 22.2)/.5))
    cannon(ctx, 260, 1440, .9, recoil=rec)
    flash(ctx, 260 + 250*.9, 1440 - 180*.9, (t - 21.97)/.4, 1.0)
    smoke(ctx, 300 + 250*.9, 1440 - 220*.9, (t - 22.0)/1.6, 1.2)
    if t > 22.65:
        u = clamp((t - 22.65)/1.0)
        rx, ry = lerp(760, 680, u), lerp(1250, 420, u)
        if u < 1: rocket(ctx, rx, ry, .8, rot=-.1, t=t); spark_trail(ctx, 760, 1300, rx, ry + 100, t)
        burst(ctx, 680, 420, (t - 23.65)/1.2, col=(1, .8, .25), seed=.3)
    bonfire(ctx, 820, 1560, .9, t) if t > 23.55 else None
    big_card(ctx, 540, 250, 'ПУШКИ!', 21.97, t, bg=RED, fg=WHITE, size=90, rot=-.03) if t > 21.97 else None
    if t > 24.29: big_card(ctx, 540, 600, 'ЦЕЛУЮ НЕДЕЛЮ', 24.29, t, bg=YELLOW, size=70, rot=.02)

def s9(ctx, t):  # boyars shocked: a holiday in winter?!
    cam(ctx, lerp(1.04, 1.12, smooth((t - 24.75)/1.9)), 540, 1000, t, 1 + 8*bump(t, 26.23))
    wooden_street(ctx, t)
    for i, (bx, o, sc, band) in enumerate(((240, BOYAR2, .62, GREEN), (840, BOYAR3, .62, hexc('#2F4A6B')), (540, BOYAR1, .72, RED))):
        boyar(ctx, bx, 1620 + (0 if i == 2 else -40), sc, o, dict(look=(0, -.3), la=(150, 60), ra=(150, 60), brow=1, mouth=.9 if t > 25.27 else .4, sweat=True, beard=240), band=band)
    snow(ctx, t, n=80, big=1.2)
    big_card(ctx, 540, 260, 'В ШОКЕ', 25.27, t, bg=WHITE, size=96, rot=-.03) if t > 25.27 else None
    if t > 26.23: big_card(ctx, 540, 450, 'ЗИМОЙ?!', 26.23, t, bg=hexc('#7FC4F0'), fg=WHITE, size=110, rot=.03)

def s10(ctx, t):  # New Year's night over Red Square: the first rocket
    cam(ctx, lerp(1.0, 1.06, smooth((t - 26.65)/3.2)), 540, 1000, t, 1 + 8*bump(t, 29.23))
    red_square(ctx)
    for i, x in enumerate((80, 250, 420, 640, 820, 990)):
        o = (TOWN1, TOWN2, TOWN3, TOWN2, TOWN1, TOWN3)[i]
        person(ctx, x, 1995 + (i % 2)*35, .42, o, dict(look=(0, -1), la=(25, 15), ra=(25, 15), mouth=.5 if t > 29.23 else 0, beard=120 if o is not TOWN2 else None))
    if t > 28.48:
        u = clamp((t - 28.48)/.75)
        rx, ry = 540, lerp(1300, 360, u)
        if u < 1: rocket(ctx, rx, ry, .9, t=t); spark_trail(ctx, 540, 1300, rx, ry + 110, t)
        burst(ctx, 540, 360, (t - 29.23)/1.3, r=320, col=(1, .78, .25), n=20)
        burst(ctx, 540, 360, (t - 29.35)/1.2, r=200, col=(1, .4, .3), n=14, seed=.2)
    tag_card(ctx, 110, 150, 860, 'НОВОГОДНЯЯ НОЧЬ', 'КРАСНАЯ ПЛОЩАДЬ', RED, 27.36, t, icon='К')

def s11(ctx, t):  # who launched it?
    cam(ctx, lerp(1.04, 1.1, smooth((t - 29.85)/1.35)), 540, 1000, t, 1)
    night_sky(ctx)
    setc(ctx, (1, .85, .45, .12)); circle(ctx, 540, 1050, 380); ctx.fill()
    # mysterious figure in silhouette holding a launch stick
    setc(ctx, hexc('#0E1428')); ctx.save(); ctx.translate(540, 1500); ctx.scale(.75, .75)
    rrect(ctx, -120, -560, 240, 320, 60); ctx.fill(); circle(ctx, 0, -680, 125); ctx.fill()
    rrect(ctx, -84, -260, 68, 260, 26); ctx.fill(); rrect(ctx, 16, -260, 68, 260, 26); ctx.fill()
    ctx.set_line_width(60); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(-108, -520); ctx.line_to(-150, -300); ctx.stroke(); ctx.move_to(108, -520); ctx.line_to(210, -720); ctx.stroke()
    ctx.set_line_width(10); ctx.move_to(215, -730); ctx.line_to(240, -900); ctx.stroke()
    ctx.restore()
    tricorne(ctx, 540, 1500, .75, col=hexc('#0E1428'))
    snowground(ctx, 1500, hexc('#C9D2E4'), hexc('#B4BED4'))
    qmark(ctx, 240, 760, 220, t, 30.0); qmark(ctx, 850, 700, 190, t, 30.34); qmark(ctx, 540, 520, 160, t, 30.6)
    big_card(ctx, 540, 260, 'КТО ЗАПУСТИЛ?', 30.0, t, bg=WHITE, size=84, rot=-.02) if t > 30.0 else None

def s12(ctx, t):  # The tsar himself! Tomorrow's salute — greetings from Peter
    cam(ctx, lerp(1.0, 1.07, smooth((t - 31.2)/2.85)), 540, 1000, t, 1 + 9*bump(t, 31.27))
    night_sky(ctx, hexc('#1A2350'), hexc('#3E3A6E'))
    for i, (bx, by, tt, c) in enumerate(((220, 700, 31.3, (1, .8, .25)), (860, 640, 31.8, (.5, .85, 1)), (540, 120, 32.4, (1, .45, .4)), (200, 1000, 32.9, (.6, 1, .5)), (880, 1000, 33.3, (1, .8, .25)))):
        burst(ctx, bx, by, ((t - tt) % 1.6)/1.3 if t > tt else -1, r=220, col=c, n=16, seed=i)
    snowground(ctx, 1500, hexc('#C9D2E4'), hexc('#B4BED4'))
    ra = (150, 30)
    peter(ctx, 540, 1560, .8, dict(look=(.3, -.6), la=(25, 15), ra=ra, smile=1, brow=.5))
    hx, hy = hand(1, ra, 540, 1560, .8)
    rocket(ctx, hx + 10, hy - 60, .7, rot=.2, flame=False)
    big_card(ctx, 540, 300, 'САМ ЦАРЬ!', 31.27, t, bg=YELLOW, size=110, rot=-.03) if t > 31.27 else None
    if t > 33.25: big_card(ctx, 540, 490, 'ПРИВЕТ ОТ ПЕТРА', 33.25, t, bg=RED, fg=WHITE, size=72, rot=.02)

def s13(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.05, smooth((t - 34.05)/1.9)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    fir_tree(ctx, 860, 1500, .9, deco=True, t=t)
    ra = (125 + 8*math.sin(t*8), 15)
    peter(ctx, 380, 1500, .78, dict(look=(.4, -.2), la=(25, 15), ra=ra, smile=1, brow=.4))
    burst(ctx, 300, 650, ((t - 34.2) % 1.5)/1.3, r=180, col=(1, .85, .3), n=14)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.1, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.95), (s2, 5.15), (s3, 7.7), (s4, 11.45), (s5, 14.75), (s6, 18.85), (s7, 21.5), (s8, 24.75), (s9, 26.65), (s10, 29.85), (s11, 31.2), (s12, 34.05), (s13, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
