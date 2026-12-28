exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def king(ctx, x, y, s, pose):
    p = dict(beard=40, stache=True); p.update(pose)
    person(ctx, x, y, s, KING, p); ruff(ctx, x, y, s); crown(ctx, x, y, s)

def admiral(ctx, x, y, s, pose):
    p = dict(stache=True); p.update(pose)
    person(ctx, x, y, s, ADM, p); ruff(ctx, x, y, s); admhat(ctx, x, y, s)

def s1(ctx, t):  # hook: the mightiest ship sank right away
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.6)), 540, 1050, t, 1 + 8*bump(t, 2.56))
    harbor_bg(ctx, t)
    k = smooth((t - 2.4)/2.0)
    ship(ctx, 520, 1250 + 520*k, .8, t, tilt=0.35*smooth((t - 2.2)/0.8), ports=1)
    water_front(ctx, 1250, t)
    if t > 2.7: bubbles(ctx, t, 10, 200, 900)
    big_card(ctx, 540, 260, 'САМЫЙ ГРОЗНЫЙ КОРАБЛЬ', 1.06, t, bg=WHITE, size=62, rot=-.03)
    if t > 2.56: big_card(ctx, 540, 450, 'УТОНУЛ!', 2.56, t, bg=RED, fg=WHITE, size=100, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.6)/1.4)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    ra = (150, 10) if t > 5.1 else (100, 30)
    sailor(ctx, 540, 1800, .85, dict(look=(-.6, -.2), la=(25, 15), ra=ra, brow=.7, smile=.6))
    big_card(ctx, 540, 260, 'НЕТ?', 4.68, t, bg=WHITE, size=110, rot=-.03)
    if t > 5.1: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 5.1, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # Sweden, 1628
    cam(ctx, lerp(1.0, 1.07, smooth((t - 6.0)/2.3)), 540, 1050, t, 1)
    harbor_bg(ctx, t)
    setc(ctx, hexc('#7A6A5A')); ctx.rectangle(-800, 1100, 2700, 50); ctx.fill()
    water_front(ctx, 1150, t)
    for i, (x0, out) in enumerate(((220, OFF1), (820, LADYW))):
        x = x0 + math.sin(t*1.5 + i)*30
        person(ctx, x, 1900, .6, out, dict(look=(.4 if i else -.4, 0), la=(30, 20), ra=(30, 20), smile=.5))
        ruff(ctx, x, 1900, .6)
    big_card(ctx, 540, 260, 'ШВЕЦИЯ', 6.1, t, bg=WHITE, size=96, rot=-.03)
    if t > 6.7: big_card(ctx, 540, 450, '1628 ГОД', 6.7, t, bg=YELLOW, size=86, rot=.02)

def s4(ctx, t):  # King Gustav Adolf builds the pride of the fleet
    cam(ctx, lerp(1.0, 1.07, smooth((t - 8.3)/2.3)), 540, 1050, t, 1)
    sky(ctx, hexc('#9CC3D6'), hexc('#F3E6C4'))
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    # ship on the stocks (no sails yet), scaffolding
    ship(ctx, 640, 1180, .62, t, sails=False, flags=False)
    setc(ctx, hexc('#8E6A3A'))
    for k in range(5): ctx.rectangle(380 + k*130, 950, 14, 300); ctx.fill()
    ctx.rectangle(360, 1010, 560, 12); ctx.fill()
    hit = abs(math.sin(t*6))
    sailor(ctx, 880, 1500, .42, dict(look=(-.5, -.3), la=(15, 10), ra=(120 + 40*hit, 40), flip=-1), out=SAIL2)
    king(ctx, 260, 1900, .78, dict(look=(.8, -.3), la=(15, 10), ra=(100, -10), smile=.6, brow=.3))
    tag_card(ctx, 60, 280, 760, 'КОРОЛЬ', 'ГУСТАВ АДОЛЬФ', hexc('#2F4A8A'), 8.38, t, icon='К')
    if t > 9.76: big_card(ctx, 540, 650, 'ГОРДОСТЬ ФЛОТА', 9.76, t, bg=YELLOW, size=72, rot=.02)

def s5(ctx, t):  # «Ваза»: 64 cannons, hundreds of statues
    cam(ctx, lerp(1.0, 1.08, smooth((t - 10.6)/3.9)), 540, 1100, t, 1 + 5*bump(t, 11.9))
    harbor_bg(ctx, t, top=hexc('#8FB6CF'))
    ports = smooth((t - 11.9)/0.6)
    gl = 0.5 + 0.5*math.sin(t*8) if t > 13.42 else 0
    ship(ctx, 520, 1330, .82, t, ports=ports, gold=gl)
    water_front(ctx, 1330, t)
    if t > 13.42:
        for i in range(6):
            sx = 140 + i*28 + (i % 3)*16; sy = 1080 + (i*47 % 100)
            flash(ctx, sx + 30, sy, 26 + 10*abs(math.sin(t*6 + i)), .9)
    big_card(ctx, 540, 260, '«ВАЗА»', 11.28, t, bg=WHITE, size=110, rot=-.03)
    if t > 11.9: big_card(ctx, 540, 450, '64 ПУШКИ', 11.9, t, bg=RED, fg=WHITE, size=86, rot=.02)
    if t > 13.42: big_card(ctx, 540, 630, 'СОТНИ СТАТУЙ', 13.42, t, bg=YELLOW, size=70, rot=-.02)

def deck_bg(ctx, tilt):
    sky(ctx, hexc('#9CC3D6'), hexc('#F3E6C4'))
    ctx.save(); ctx.translate(540, 1600); ctx.rotate(tilt); ctx.translate(-540, -1600)
    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(-900, 1120, 2900, 80); ctx.fill()  # rail
    for k in range(-6, 16): ctx.rectangle(k*110, 1120, 22, 260); ctx.fill()
    setc(ctx, hexc('#9C6A3E')); ctx.rectangle(-900, 1360, 2900, 1400); ctx.fill()
    setc(ctx, hexc('#8A5A30'))
    for k in range(8): ctx.rectangle(-900, 1400 + k*110, 2900, 8); ctx.fill()
    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(500, -400, 60, 1780); ctx.fill()  # mast
    ctx.restore()

def s6(ctx, t):  # admiral's test: 30 sailors run side to side
    run = t > 16.96
    tilt = 0.08*math.sin((t - 16.96)*3.0) if run else 0
    cam(ctx, lerp(1.0, 1.06, smooth((t - 14.5)/4.5)), 540, 1100, t, 1, rot=tilt*0.3)
    deck_bg(ctx, tilt)
    if run:
        ph = (t - 16.96)*3.0
        for i in range(5):
            x = 380 + math.sin(ph + i*0.25)*160 + (i - 2)*115
            sailor(ctx, x, 1980 - (i % 3)*70, .5 - (i % 3)*0.03, dict(run=t*14 + i, look=(1 if math.cos(ph) > 0 else -1, 0), flip=1 if math.cos(ph + i*0.25) > 0 else -1,
                                                                 la=(60, 40), ra=(60, 40), mouth=.5, sweat=True), out=SAILOR if i % 2 else SAIL2)
    admiral(ctx, 870 if run else 640, 1900, .72, dict(look=(-.7, 0), flip=-1, la=(15, 10), ra=(120, 30) if t > 16.28 else (15, -10), brow=.4, mouth=mtalk(t, 15.3, 16.8)))
    tag_card(ctx, 60, 280, 600, 'АДМИРАЛ', 'ПРОВЕРКА', hexc('#26262C'), 15.36, t, icon='А')
    if run: big_card(ctx, 540, 650, '30 МАТРОСОВ', 16.96, t, bg=YELLOW, size=80, rot=.02)

def s7(ctx, t):  # rocks so hard the test is stopped
    rock = 0.17*math.sin((t - 19.0)*4.2)
    cam(ctx, lerp(1.0, 1.06, smooth((t - 19.0)/2.3)), 540, 1100, t, 1 + 10*bump(t, 20.68))
    harbor_bg(ctx, t)
    ship(ctx, 540, 1300, .85, t, tilt=rock, sails=False)
    water_front(ctx, 1300, t, amp=24)
    big_card(ctx, 540, 260, 'КАЧАЕТ!', 19.64, t, bg=WHITE, size=100, rot=-.03)
    if t > 20.68: big_card(ctx, 540, 450, 'СТОП ПРОВЕРКЕ!', 20.68, t, bg=RED, fg=WHITE, size=74, rot=.02)

def shh(ctx, x, y, s, skin=SKIN):
    hx, hy = head_pos(x, y, s)
    setc(ctx, skin); circle(ctx, hx + 18*s, hy + 128*s, 34*s); ctx.fill()
    rrect(ctx, hx - 11*s, hy + 40*s, 24*s, 95*s, 12*s); ctx.fill()

def s8(ctx, t):  # everyone kept quiet — the king is waiting
    cam(ctx, lerp(1.04, 1.1, smooth((t - 21.3)/2.1)), 540, 1050, t, 1)
    rays(ctx, t, base=hexc('#3A2E40'), col=(.95, .8, .4))
    for i, (x, out) in enumerate(((210, OFF1), (870, OFF2))):
        person(ctx, x, 1880, .62, out, dict(look=(.5 if i == 0 else -.5, 0), flip=1 if i == 0 else -1, la=(15, 10), ra=(150, 133), brow=.7, sweat=True))
        ruff(ctx, x, 1880, .62); shh(ctx, x, 1880, .62, out.get('skin', SKIN))
    admiral(ctx, 540, 1900, .74, dict(look=(0, .2), la=(15, 10), ra=(150, 133), brow=.8, sweat=True)); shh(ctx, 540, 1900, .74)
    big_card(ctx, 540, 260, 'ТСС!', 21.42, t, bg=WHITE, size=110, rot=-.03)
    if t > 22.46: big_card(ctx, 540, 450, 'КОРОЛЬ ЖДЁТ!', 22.46, t, bg=YELLOW, size=80, rot=.02)

def s9(ctx, t):  # 10 August, Vasa leaves Stockholm
    cam(ctx, lerp(1.0, 1.07, smooth((t - 23.4)/2.9)), 540, 1100, t, 1)
    harbor_bg(ctx, t)
    water_front(ctx, 1150, t, col=(0.36, 0.6, 0.76, 1))
    ship(ctx, 300 + (t - 23.4)*90, 1340, .6, t, ports=1)
    water_front(ctx, 1340, t, amp=10)
    setc(ctx, hexc('#7A6A5A')); ctx.rectangle(-800, 1640, 2700, 900); ctx.fill()  # quay
    for i, (x, out) in enumerate(((140, LADYW), (420, OFF2), (700, VIS3), (960, OFF1))):
        wave = (150 + 30*math.sin(t*8 + i), 20)
        person(ctx, x, 2060, .5, out, dict(look=(0, -.6), la=(15, 10), ra=wave, smile=.7))
        if out.get('collar'): ruff(ctx, x, 2060, .5)
    big_card(ctx, 540, 260, '10 АВГУСТА', 23.58, t, bg=WHITE, size=90, rot=-.03)
    if t > 25.24: big_card(ctx, 540, 450, 'СТОКГОЛЬМ', 25.24, t, bg=YELLOW, size=86, rot=.02)

def s10(ctx, t):  # gust, heel, water floods open gunports
    heel = 0.12*smooth((t - 26.5)/0.5) + 0.22*smooth((t - 27.3)/1.2)
    cam(ctx, lerp(1.0, 1.08, smooth((t - 26.3)/3.9)), 540, 1100, t, 1 + 12*bump(t, 27.34) + 8*bump(t, 27.98))
    harbor_bg(ctx, t, top=hexc('#7E9CB0'), bot=hexc('#DCD6C4'))
    setc(ctx, (1, 1, 1, .65)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        ox = ((t*1100 + i*380) % 1900) - 500; oy = 520 + i*120
        ctx.move_to(ox, oy); ctx.curve_to(ox + 120, oy - 40, ox + 240, oy + 40, ox + 360, oy); ctx.stroke()
    ship(ctx, 530, 1330 + 60*smooth((t - 28.0)/2), .8, t, tilt=-heel, ports=1)
    water_front(ctx, 1330, t, amp=22)
    if t > 27.98:  # water pouring in
        setc(ctx, (0.5, 0.75, 0.9, .9))
        for i in range(6):
            px = 300 + i*85; py = 1250 + i*20
            ctx.move_to(px, py); ctx.curve_to(px + 30, py + 20, px + 20, py + 40, px + 50, py + 90); ctx.line_to(px + 70, py + 90); ctx.curve_to(px + 50, py + 40, px + 50, py + 20, px + 30, py); ctx.close_path(); ctx.fill()
    big_card(ctx, 540, 260, 'ПОРЫВ ВЕТРА!', 26.42, t, bg=WHITE, size=86, rot=-.03)
    if t > 27.98: big_card(ctx, 540, 450, 'ВОДА В ПОРТЫ!', 27.98, t, bg=RED, fg=WHITE, size=78, rot=.02)

def s11(ctx, t):  # 20 minutes — on the bottom
    cam(ctx, lerp(1.0, 1.06, smooth((t - 30.2)/3.1)), 540, 1100, t, 1 + 10*bump(t, 32.92))
    g = cairo.LinearGradient(0, -400, 0, 2400); g.add_color_stop_rgb(0, .25, .5, .66); g.add_color_stop_rgb(1, .06, .16, .26)
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, (1, 1, 1, .08))
    for i in range(5): ctx.move_to(100 + i*220, -400); ctx.line_to(200 + i*220, -400); ctx.line_to(60 + i*260, 1600); ctx.line_to(20 + i*240, 1600); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6E5E44')); ctx.move_to(-800, 1750); ctx.curve_to(200, 1650, 800, 1720, 1900, 1680); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    k = smooth((t - 30.2)/2.6)
    ship(ctx, 560, lerp(900, 1640, k), .62, t, tilt=lerp(-0.3, -0.05, k), ports=1, sails=False, flags=False)
    bubbles(ctx, t, 22, 250, 900)
    for i in range(3):  # fish
        fx = ((t*120 + i*400) % 1400) - 200; fy = 500 + i*260
        setc(ctx, (YELLOW, hexc('#E07A4A'), hexc('#7FC4F0'))[i]); ellipse(ctx, fx, fy, 50, 24); ctx.fill()
        ctx.move_to(fx - 45, fy); ctx.line_to(fx - 85, fy - 24); ctx.line_to(fx - 85, fy + 24); ctx.close_path(); ctx.fill()
        setc(ctx, WHITE); circle(ctx, fx + 26, fy - 6, 8); ctx.fill(); setc(ctx, INK); circle(ctx, fx + 28, fy - 6, 4); ctx.fill()
    big_card(ctx, 540, 260, '20 МИНУТ', 30.62, t, bg=WHITE, size=96, rot=-.03)
    if t > 32.92: big_card(ctx, 540, 450, 'НА ДНЕ!', 32.92, t, bg=RED, fg=WHITE, size=100, rot=.02)

def s12(ctx, t):  # king demands the guilty one; nobody punished
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.3)/2.7)), 540, 1050, t, 1 + 6*bump(t, 34.22))
    rays(ctx, t, base=hexc('#4A2E30'), col=(1, .5, .4))
    if t < 34.84:
        king(ctx, 540, 1900, .8, dict(look=(0, .1), la=(150, 30), ra=(150, 30), brow=-.8, mouth=mtalk(t, 33.4, 34.7)))
        if t > 33.82: letter(ctx, 540, 600, .9*back_out((t - 33.82)/.35), rot=-.04)
    else:
        for i, (x, out) in enumerate(((200, OFF1), (540, ADM), (880, OFF2))):
            sh = (90, 90)
            person(ctx, x, 1880, .6, out, dict(look=(0, -.2), la=sh, ra=sh, brow=.6, smile=.3))
            ruff(ctx, x, 1880, .6)
            if out is ADM: admhat(ctx, x, 1880, .6)
            qmark(ctx, x, 1880 - 900*.6 - 120, 100, t, 35.0 + i*0.12)
        big_card(ctx, 540, 260, 'НИКОГО', 34.84, t, bg=WHITE, size=100, rot=-.03)
        if t > 35.48: big_card(ctx, 540, 450, 'НЕ НАКАЗАЛИ', 35.48, t, bg=YELLOW, size=80, rot=.02)

def s13(ctx, t):  # 300+ years later raised — now a museum
    cam(ctx, lerp(1.0, 1.07, smooth((t - 36.0)/3.6)), 540, 1100, t, 1)
    setc(ctx, hexc('#3A3440')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    spotlight(ctx, 540, -100, 1400, 520, .22)
    setc(ctx, hexc('#2A2430')); ctx.rectangle(-800, 1400, 2700, 1200); ctx.fill()
    ship(ctx, 560, 1260, .8, t, sails=False, flags=False, ports=1)
    for i, (x, out) in enumerate(((150, VIS1), (430, VIS2), (700, VIS3), (960, LADYW))):
        person(ctx, x, 1900, .5, out, dict(look=(0, -.7), la=(15, 10), ra=(160, 10) if i == 1 else (15, -10), smile=.7))
    big_card(ctx, 540, 260, '300 ЛЕТ СПУСТЯ', 36.42, t, bg=WHITE, size=72, rot=-.03)
    if t > 37.78: big_card(ctx, 540, 450, 'ПОДНЯЛИ!', 37.78, t, bg=YELLOW, size=90, rot=.02)
    if t > 39.0: big_card(ctx, 540, 640, 'МУЗЕЙ', 39.0, t, bg=RED, fg=WHITE, size=90, rot=-.02)

def s14(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 39.6)/2.2)), 540, 1050, t, 1)
    harbor_bg(ctx, t)
    water_front(ctx, 1250, t)
    ship(ctx, 560, 1250 + 18*math.sin(t*2), .7, t, tilt=0.03*math.sin(t*1.5))
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 39.74, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.6), (s2, 6.0), (s3, 8.3), (s4, 10.6), (s5, 14.5), (s6, 19.0), (s7, 21.3), (s8, 23.4), (s9, 26.3),
      (s10, 30.2), (s11, 33.3), (s12, 36.0), (s13, 39.6), (s14, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
