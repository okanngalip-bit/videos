exec(open('props.py').read())
# все времена — время ролика (озвучка + VO_OFF 0.4)

def s1(ctx, t):  # hook: capsule + UFO pilot in red
    cam(ctx, lerp(1.0, 1.08, smooth(t/5.2)), 540, 1000, t, 1 + 8*bump(t, 3.08))
    space_bg(ctx, t, ey=2050, er=1150)
    capsule(ctx, 470, 1240, .85, -.08)
    x = lerp(1250, 620, smooth((t - .6)/2.6))
    sleigh_team(ctx, x - 300, 830, .55, t)
    big_card(ctx, 540, 260, 'НЛО?!', 3.08, t, bg=YELLOW, size=110, rot=-.03)
    if t > 4.32: big_card(ctx, 540, 450, 'В КРАСНОМ КОСТЮМЕ', 4.32, t, bg=RED, fg=WHITE, size=60, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 5.2)/1.5)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    ear = t > 5.9
    astro(ctx, 540, 1500, .8, dict(look=(-.6, -.2) if ear else (0, 0), la=(25, 15), ra=(165, 150) if ear else (110, 40), brow=.7, smile=.6 if ear else 0, mouth=0 if ear else .3), hel=False)
    big_card(ctx, 540, 260, 'НЕТ?', 5.3, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 5.92, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # December 1965 launch
    cam(ctx, lerp(1.0, 1.1, smooth((t - 6.7)/2.3)), 540, 1000, t, 2 + 10*clamp((t - 7.6)/.4)*(1 - clamp((t - 8.6)/.4)))
    ctx.translate(0, 190); gantry_launch(ctx, t, 7.9); ctx.translate(0, -190)
    big_card(ctx, 540, 250, 'ДЕКАБРЬ 1965', 6.82, t, bg=WHITE, size=92, rot=-.03)

def s4(ctx, t):  # Gemini 6 in orbit
    u = smooth((t - 9.0)/2.8)
    cam(ctx, lerp(1.0, 1.1, u), 540, 1000, t, 1)
    space_bg(ctx, t, ey=2150, er=1250)
    capsule(ctx, lerp(380, 600, u), 1050, 1.15, -.05)
    if t > 9.08: big_card(ctx, 540, 300, 'КОСМИЧЕСКИЙ КОРАБЛЬ', 9.08, t, bg=WHITE, size=60, rot=-.02)
    if t > 10.36: big_card(ctx, 540, 480, 'ДЖЕМИНИ-6', 10.36, t, bg=YELLOW, size=96, rot=.03)

def s5(ctx, t):  # crew
    cam(ctx, lerp(1.0, 1.05, smooth((t - 11.8)/2.0)), 540, 1000, t, 1)
    cabin(ctx)
    m1 = mtalk(t, 11.9, 12.4); m2 = mtalk(t, 12.9, 13.5)
    astro(ctx, 300, 1750, .78, dict(look=(.4, 0), la=(15, 10), ra=(130, 60) if t > 12.0 else (15, -10), smile=.6))
    astro(ctx, 790, 1750, .78, dict(look=(-.4, 0), la=(130, 60) if t > 13.04 else (15, 10), ra=(15, -10), smile=.6), outfit=SUIT2)
    if t > 12.0: tag_card(ctx, 40, 110, 430, 'УОЛЛИ', 'ШИРРА', RED, 12.0, t, icon='1')
    if t > 13.04: tag_card(ctx, 520, 110, 535, 'ТОМ', 'СТАФФОРД', hexc('#2F5FA8'), 13.04, t, icon='2')

def s6(ctx, t):  # 9 days to Christmas
    cam(ctx, lerp(1.0, 1.07, smooth((t - 13.8)/2.4)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F6B4F'), col=(1, .9, .55))
    xtree(ctx, 790, 1440, 1.5, t)
    astro(ctx, 330, 1650, .68, dict(look=(.7, -.4), la=(15, 10), ra=(15, -10), smile=.8, lid=.3), hel=False)
    calendar(ctx, 290, 760, .9, -.06, num='16')
    if t > 14.88: big_card(ctx, 650, 300, 'ДО РОЖДЕСТВА', 14.88, t, bg=WHITE, size=64, rot=.03)
    if t > 15.54: big_card(ctx, 760, 470, '9 ДНЕЙ', 15.54, t, bg=RED, fg=WHITE, size=84, rot=-.03)
    snowfall(ctx, t, 40, .6)

def s7(ctx, t):  # Stafford radios: I see an object
    cam(ctx, lerp(1.0, 1.1, smooth((t - 16.2)/3.7)), 540, 1000, t, 1 + 9*bump(t, 17.96))
    cabin(ctx)
    talk = mtalk(t, 17.9, 19.6)
    astro(ctx, 310, 1760, .78, dict(look=(.6, -.4), la=(15, 10), ra=(15, -10), brow=-.3, mouth=.4), hel=True)
    astro(ctx, 780, 1760, .82, dict(look=(-.7, -.5), la=(160, 140), ra=(15, -10), brow=.6, mouth=talk, sweat=t > 18), outfit=SUIT2)
    mic(ctx, 690, 1155, .9)
    big_card(ctx, 540, 250, 'ВИЖУ ОБЪЕКТ!', 17.96, t, bg=YELLOW, size=90, rot=-.03)
    if t > 18.84:
        k = back_out((t - 18.84)/.3); ctx.save(); ctx.translate(780, 640); ctx.scale(k, k)
        setc(ctx, YELLOW); ctx.set_line_width(14); ctx.move_to(-110, -90); ctx.line_to(90, 80); ctx.stroke()
        ctx.move_to(110, 100); ctx.line_to(50, 85); ctx.line_to(95, 40); ctx.close_path(); ctx.fill()
        ctext(ctx, -110, -110, 'С', 48, WHITE); ctext(ctx, 125, 150, 'Ю', 48, WHITE); ctx.restore()

def s8(ctx, t):  # eight small modules + pilot in red
    u = smooth((t - 19.9)/3.0)
    cam(ctx, lerp(1.0, 1.12, u), lerp(540, 600, u), 1000, t, 1 + 8*bump(t, 22.2))
    space_bg(ctx, t, ey=2200, er=1200)
    sleigh_team(ctx, lerp(170, 250, u), 1000, .62, t, dict(look=(1, 0), la=(60, 40), ra=(170, 40) if t > 21.56 else (60, 40), smile=.8))
    if t > 20.32:
        for i in range(8):
            if t > 20.32 + i*.07:
                cx = 0.62*(330 + (i//2)*230 + (i % 2)*40) + lerp(170, 250, u) + 40; cy = 1000 + 0.62*(-170 - (i % 2)*50) - 150
                k = back_out((t - 20.32 - i*.07)/.25); ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
                setc(ctx, YELLOW); circle(ctx, 0, 0, 28); ctx.fill(); ctext(ctx, 0, 12, str(i + 1), 34, INK); ctx.restore()
        big_card(ctx, 540, 300, '8 МАЛЕНЬКИХ МОДУЛЕЙ', 20.32, t, bg=WHITE, size=58, rot=-.02)
    if t > 22.2: big_card(ctx, 540, 480, 'КРАСНЫЙ КОСТЮМ!', 22.2, t, bg=RED, fg=WHITE, size=76, rot=.03)

def s9(ctx, t):  # mission control tense
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.9)/1.5)), 540, 1000, t, 1 + 4*clamp((t - 23.84)/.2))
    console_room(ctx, t, red=True)
    console(ctx, 40, 1150, 330, t); console(ctx, 380, 1150, 320, t); console(ctx, 710, 1150, 330, t)
    for i, (x, o) in enumerate(((210, CTRL), (540, CTRL2), (870, CTRL3))):
        person(ctx, x, 1840, .62, o, dict(look=(0, -.5), la=(15, 10), ra=(160, 150) if i == 1 else (15, -10), brow=.8, mouth=.35, sweat=t > 23.5))
    big_card(ctx, 540, 120, 'ЦЕНТР УПРАВЛЕНИЯ', 22.98, t, bg=WHITE, size=56, rot=-.02)
    if t > 23.84: big_card(ctx, 540, 840, 'НАПРЯГЛИСЬ', 23.84, t, bg=YELLOW, size=88, rot=.03)

def s10(ctx, t):  # what sounded from space? Jingle Bells
    cam(ctx, lerp(1.0, 1.1, smooth((t - 24.4)/2.8)), 540, 1000, t, 1 + 8*bump(t, 26.34))
    space_bg(ctx, t, ey=2100, er=1200)
    capsule(ctx, 540, 1080, 1.0, -.05)
    for k in range(5): note_float(ctx, 520 + (k - 2)*130, 950, t, 25.5, k, col=(YELLOW, WHITE)[k % 2], s=.7)
    if t > 25.5: qmark(ctx, 880, 700, 200, t, 25.5)
    if t > 26.34: big_card(ctx, 540, 300, 'ДЖИНГЛ БЕЛЛС!', 26.34, t, bg=RED, fg=WHITE, size=96, rot=-.03)

def s11(ctx, t):  # harmonica and bells
    cam(ctx, lerp(1.0, 1.06, smooth((t - 27.2)/3.8)), 540, 1000, t, 1)
    cabin(ctx)
    playing = t > 27.38; ring = t > 29.86
    ax, ay, s = 300, 1760, .78
    astro(ctx, ax, ay, s, dict(look=(.2, -.2), la=(120, 160) if playing else (15, 10), ra=(120, 160) if playing else (15, -10), lid=.4 if playing else 0, brow=.5), hel=False)
    if playing:
        harmonica(ctx, ax, ay - 606*s, .75)
    bx, by = 790, 1760
    rpose = (170, 20) if ring else (15, -10)
    astro(ctx, bx, by, s, dict(look=(-.3, -.3), la=(15, 10), ra=rpose, smile=.8), outfit=SUIT2, hel=False)
    if ring:
        hx, hy = hand(1, rpose, bx, by, s); bells(ctx, hx, hy - 40, .7, t, 1)
    for k in range(4): note_float(ctx, 300 + k*160, 900, t, 27.5, k, col=(YELLOW, WHITE)[k % 2], s=.55)
    if playing: big_card(ctx, 330, 300, 'ГАРМОШКА', 28.96 if t > 28.96 else 99, t, bg=YELLOW, size=64, rot=-.03)
    if ring: big_card(ctx, 760, 470, 'БУБЕНЧИКИ', 30.48, t, bg=WHITE, size=64, rot=.03)

def s12(ctx, t):  # first musical instruments in space
    cam(ctx, lerp(1.04, 1.12, smooth((t - 31.0)/2.8)), 540, 980, t, 1 + 9*bump(t, 32.54))
    rays(ctx, t, base=hexc('#14203A'), col=(1, .85, .45))
    harmonica(ctx, 360, 1020, 1.6, -.12); bells(ctx, 740, 1040, 1.4, t, .5)
    big_card(ctx, 540, 300, 'ПЕРВЫЕ', 31.66, t, bg=YELLOW, size=100, rot=-.03)
    if t > 32.54: big_card(ctx, 540, 500, 'ИНСТРУМЕНТЫ В КОСМОСЕ', 32.54, t, bg=WHITE, size=56, rot=.02)

def s13(ctx, t):  # museum in Washington
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.8)/2.2)), 540, 1000, t, 1)
    setc(ctx, hexc('#D9CDB4')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C9BB9C'))
    for i in range(-6, 16): ctx.rectangle(i*180, 300, 60, 1000); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    museum_case(ctx, 540, 960, 1.15, t)
    person(ctx, 150, 1760, .6, VIS1, dict(look=(.8, -.2), smile=.5))
    person(ctx, 930, 1760, .6, VIS2, dict(look=(-.8, -.2), smile=.6, la=(15, 10), ra=(150, 30)))
    big_card(ctx, 540, 230, 'МУЗЕЙ', 34.8, t, bg=WHITE, size=90, rot=-.03)
    if t > 35.22: big_card(ctx, 540, 410, 'ВАШИНГТОН', 35.22, t, bg=YELLOW, size=80, rot=.02)

def s14(ctx, t):  # ending
    u = smooth((t - 36.0)/2.0)
    cam(ctx, lerp(1.0, 1.06, u), 540, 1050, t, 1)
    space_bg(ctx, t, ey=2050, er=1150)
    capsule(ctx, 430, 1250, .8, -.06)
    sleigh_team(ctx, lerp(150, 260, u), 760, .5, t, dict(look=(-1, 0), la=(60, 40), ra=(160, 40 + 30*math.sin(t*8)), smile=.9))
    for k in range(3): note_float(ctx, 300 + k*140, 1150, t, 36.0, k, col=YELLOW, s=.5)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.16, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 5.2), (s2, 6.7), (s3, 9.0), (s4, 11.8), (s5, 13.8), (s6, 16.2), (s7, 19.9), (s8, 22.9), (s9, 24.4), (s10, 27.2), (s11, 31.0), (s12, 33.8), (s13, 36.0), (s14, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
