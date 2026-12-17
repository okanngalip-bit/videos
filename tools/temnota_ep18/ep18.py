

# ================= episode 18 «Свисток» =================
T_CHERN = WT('01_narr', 'ЧЁРНЫМИ,')
T_TEN = WT('01_narr', 'ТЕНЬ')
T_PODN = WT('01_narr', 'ПОДНЯЛА')
T_SVK = WT('01_narr', 'СВИСТКУ.')
T_BEGOM = WT('02_palych', 'БЕГОМ!')
T_SVIST = WT('03_narr', 'СВИСТ')
T_SKR = WT('03_narr', 'СКРЮЧИЛОСЬ,')
T_OTPR = WT('03_narr', 'ОТПРЯНУЛИ')
T_HVAT = WT('05_gosha', 'ХВАТАЙ')
T_BEZHIM = WT('05_gosha', 'БЕЖИМ!')
T_MIMO = WT('06_narr', 'МИМО')
T_ZAZH = WT('06_narr', 'ЗАЖИГАЛКА')
T_GASNET = WT('07_vovan', 'ГАСНЕТ!')
T_POGAS = WT('08_narr', 'ПОГАС')
T_SVISTNUL = WT('08_narr', 'СВИСТНУЛ.')

PDOOR = (1265, FLOOR - 30, PS)
LIGHTER = (1.0, 0.62, 0.32)
GIRL_S, KID_S = 0.62, 0.72
WALLX = 1640
GOSHA_B, VOV_B, GIRL_B = 830, 300, 540


def S(name, d=0.2):
    if name == '10_final': return LEND('09_girl') + 0.1
    return LT(name) - d


def wall_shadow2(ctx, x, t, arm=0.0, eyes=0.9, mouth=0.0, blow=0.0, sway=0.0, rise=1.0):
    """Palych's shadow standing on the wall; arm 0..1 lifts the whistle to its mouth."""
    ctx.save()
    ctx.rectangle(-3000, -3000, 9000, FLOOR + 3000); ctx.clip()
    ctx.translate(x, FLOOR)
    ctx.scale(1.0 + 0.04*math.sin(t*1.7), rise)
    s = WALL_H/1000
    ctx.scale(s, s)
    col = (0.025, 0.02, 0.03, 0.9)
    setc(ctx, col)
    for dx in (-70, 70):
        rrect(ctx, dx - 50, -470, 100, 470, 36); ctx.fill()
    ctx.save(); ctx.translate(0, -430); ctx.rotate(sway)
    ctx.move_to(-120, 0); ctx.line_to(-190, -360); ctx.curve_to(-190, -410, -150, -420, -110, -420)
    ctx.line_to(110, -420); ctx.curve_to(150, -420, 190, -410, 190, -360); ctx.line_to(120, 0); ctx.close_path(); ctx.fill()
    ctx.restore()
    # left arm hangs
    rrect(ctx, -195 - 40, -830, 80, 380, 38); ctx.fill(); circle(ctx, -200, -445, 46); ctx.fill()
    # right arm: shoulder -> elbow -> hand, lerped from hanging to hand-at-mouth
    a = smooth(arm)
    S0 = (195, -810)
    E0 = lerp(200, 330, a), lerp(-620, -760, a)
    H0 = lerp(200, 60, a), lerp(-440, -905, a)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(84)
    ctx.move_to(*S0); ctx.line_to(*E0); ctx.line_to(*H0); ctx.stroke()
    circle(ctx, H0[0], H0[1], 46); ctx.fill()
    # neck + head
    rrect(ctx, -40, -900, 80, 70, 20); ctx.fill()
    circle(ctx, 0, -970, 115); ctx.fill()
    # whistle on its cord: hangs on the chest, then rides up in the hand
    sw = 0.95 + 0.08*math.sin(t*2.2)
    hang = (math.sin(sw)*330, -840 + math.cos(sw)*330)
    wx, wy = lerp(hang[0], H0[0] - 60, a), lerp(hang[1], H0[1] + 15, a)
    ctx.set_line_width(9)
    ctx.move_to(-35, -840); ctx.line_to(wx, wy); ctx.line_to(35, -840); ctx.stroke()
    ctx.save(); ctx.translate(wx, wy); ctx.rotate(lerp(sw - 0.2, math.pi, a))
    ctx.scale(1.4, 1.4); rrect(ctx, -26, -14, 74, 40, 14); ctx.fill(); circle(ctx, -8, 20, 24); ctx.fill()
    ctx.restore()
    m = ctx.get_matrix()
    ctx.restore()
    e = EMIT['ctx']
    if e is None: return
    z = m.xx
    if eyes > 0.01:
        for k in (-1, 1):
            ex, ey = m.transform_point(k*42, -985)
            e.identity_matrix(); setc(e, (1, 1, 0.96, eyes))
            ellipse(e, ex, ey, 20*z, 12*z*(0.25 if blow > 0.5 else 1.0)); e.fill()
        if mouth > 0.02 and a < 0.6:
            mx, my = m.transform_point(0, -910)
            e.identity_matrix(); setc(e, (1, 1, 0.96, 0.85*eyes))
            ellipse(e, mx, my, 34*z, (3 + 16*mouth)*z); e.fill()
    if blow > 0.01:  # sound rings from the whistle
        cx, cy = m.transform_point(H0[0] - 80, H0[1])
        e.identity_matrix(); e.set_line_width(6)
        for i in range(4):
            k = ((t*1.6) + i/4) % 1
            setc(e, (0.95, 0.95, 1.0, 0.5*blow*(1 - k)))
            e.new_sub_path(); e.arc(cx, cy, (40 + 700*k)*z/0.82, math.pi*0.55, math.pi*1.45); e.stroke()


def body2(ctx, t, x=None, smile=1.0, mouth=0.0, look=(-1, 0.6), lean=0.0, tremble=0.0, brow=-0.3, la=(8, 5), ra=(10, 5)):
    bx, by, s = PDOOR
    if x is not None: bx = x
    draw_person(ctx, 'palych', bx, by, s, dict(la=la, ra=ra, look=look, copy=1.0, eyes_glow=0.6, smile=smile, mouth=mouth,
                                               brow=brow, pale=0.75, tremble=tremble, lean=lean))
    palych_extras(ctx, bx, by, s, smile)


def whistle_hit(t):
    """the shriek: strong right after СВИСТ, fades over 2.5 s"""
    return clamp(1 - (t - T_SVIST)/2.6) if t >= T_SVIST - 0.05 else 0.0


def ring_r(t):
    return lerp(430, 720, smooth((t - (T_SVIST + 0.1))/0.8)*0.5 + smooth((t - T_OTPR)/0.8)*0.5)


def body_pose(t):
    h = whistle_hit(t)
    if t < T_SVIST - 0.05:
        return dict(smile=1.0, look=(-1, 0.5))
    return dict(smile=0.0, mouth=0.6 + 0.3*math.sin(t*20)*h, look=(0, -0.8), lean=0.0,
                tremble=t*0.3, brow=1.0, la=(40 + 20*math.sin(t*13), 60), ra=(30 + 25*math.sin(t*11), 80))


def kids_room(ctx, t, lighter=1.0):
    """Vovan, girl and Gosha (lighter) in the basement. returns lights"""
    g = smooth((t - T_HVAT)/0.4)
    draw_person(ctx, 'vovan', VOV_B, FEET, KID_S, dict(la=(25, 30), ra=(lerp(30, 80, g), lerp(40, -5, g)), look=(1, -0.4), brow=1.0, pale=0.6,
                                                     tremble=t*0.02))
    draw_person(ctx, 'girl', GIRL_B, FEET + 50, GIRL_S, dict(look=(1, -0.6), brow=1.0, la=(lerp(30, 70, g), 10), ra=(30, 30), pale=0.35,
                                                           tremble=t*0.04))
    hands = draw_person(ctx, 'gosha', GOSHA_B, FEET + 20, KID_S, dict(la=(150, 10), ra=(20, 10), look=(1, -0.5), brow=1.0, pale=0.5,
                                                                    mouth=mouth_env('05_gosha', t)))
    hx, hy = hands[0]
    draw_lighter(ctx, hx, hy - 20, t, lighter)
    return [flame_light(ctx, hx, hy - 20, t, lighter, 900, 1.25)]


def room(ctx, t, arm=0.0, blow=0.0, mouth=0.0):
    draw_basement(ctx, FLOOR, mats=False)
    draw_doorway(ctx)
    wall_shadow2(ctx, WALLX, t, arm=arm, blow=blow, mouth=mouth)
    ring(ctx, ring_r(t), 0.8)
    body2(ctx, t, **body_pose(t))
    return kids_room(ctx, t)


def arm_of(t):
    if t < T_BEGOM - 0.1:
        return smooth((t - T_PODN)/(T_SVK + 0.3 - T_PODN))*0.55
    return 0.55 + 0.45*smooth((t - (T_BEGOM - 0.1))/0.35) - 0.6*smooth((t - (T_SVIST + 2.6))/0.6)


def scene1(ctx, t):  # wide: the body's eyes are black again; its shadow on the wall reaches for the whistle
    k = smooth((t - T_TEN + 0.6)/2.0)
    begin(ctx, zoom=lerp(1.1, 1.3, k), cx=lerp(1150, 1500, k), cy=lerp(FLOOR - 160, FLOOR - 330, k), shake=1.0, t=t)
    lights = room(ctx, t, arm=arm_of(t))
    lx, ly = dev(ctx, 1500, FLOOR - 500)
    lights.append((lx, ly, 0.35, COLD, 700, 0))
    return lights, (0.02, 0.02, 0.03)


def scene2(ctx, t):  # close on the wall shadow: «Ребята… по моему свистку… бегом!»
    a = LT('02_palych'); k = smooth((t - a)/3.5)
    begin(ctx, zoom=lerp(1.3, 1.4, k), cx=WALLX - 40, cy=FLOOR - 470, shake=1.0 + 2*clamp(1 - abs(t - T_BEGOM)/0.3), t=t)
    draw_basement(ctx, FLOOR, mats=False)
    draw_doorway(ctx)
    wall_shadow2(ctx, WALLX, t, arm=arm_of(t), mouth=mouth_env('02_palych', t), blow=0.6*smooth((t - T_BEGOM - 0.2)/0.2))
    body2(ctx, t, **body_pose(t))
    lx, ly = dev(ctx, 900, FLOOR - 300)
    fl = 1 + 0.1*math.sin(t*23)
    return [(lx, ly, 1.1*fl, LIGHTER, 1000, 0)], (0.02, 0.02, 0.03)


def scene3(ctx, t):  # the shriek: the body doubles up, the stray shadows recoil to the walls
    a = LT('03_narr'); k = smooth((t - a)/6.0)
    h = whistle_hit(t)
    begin(ctx, zoom=lerp(1.1, 1.15, k), cx=lerp(1260, 1150, k), cy=FLOOR - 160, shake=1.0 + 8*h, t=t)
    lights = room(ctx, t, arm=arm_of(t), blow=h)
    lx, ly = dev(ctx, 1500, FLOOR - 500)
    lights.append((lx, ly, 0.35, COLD, 700, 0))
    return lights, (0.02, 0.02, 0.03)


def scene4(ctx, t):  # the shadow shouts: «В спортзал! Там прожекторы на аккумуляторах!»
    a = LT('04_palych'); k = smooth((t - a)/4.5)
    begin(ctx, zoom=lerp(1.45, 1.55, k), cx=lerp(1420, 1480, k), cy=FLOOR - 420, shake=1.2, t=t)
    draw_basement(ctx, FLOOR, mats=False)
    draw_doorway(ctx)
    wall_shadow2(ctx, WALLX, t, arm=arm_of(t), mouth=mouth_env('04_palych', t), sway=0.05*math.sin(t*3))
    body2(ctx, t, **body_pose(t))
    lx, ly = dev(ctx, 800, FLOOR - 250)
    fl = 1 + 0.1*math.sin(t*23)
    return [(lx, ly, 1.1*fl, LIGHTER, 1000, 0)], (0.02, 0.02, 0.03)


def scene5(ctx, t):  # Gosha with the lighter: «Вован, хватай её за руку! Бежим!»
    a = LT('05_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.75, 1.85, k), cx=lerp(640, 620, k), cy=FEET - 470, shake=1.2, t=t)
    draw_basement(ctx, FLOOR, mats=False)
    ring(ctx, ring_r(t), 0.8)
    lights = kids_room(ctx, t)
    lx, ly = dev(ctx, 1200, FLOOR - 500)
    lights.append((lx, ly, 0.3, COLD, 700, 0))
    return lights, (0.02, 0.02, 0.03)


# ---------- corridor ----------
CFLOOR = 1350

def draw_corridor(ctx, door_x=None):
    setc(ctx, hexc('#4f5550')); ctx.rectangle(-600, -400, 4800, CFLOOR + 400); ctx.fill()
    setc(ctx, hexc('#3d4a47')); ctx.rectangle(-600, CFLOOR - 420, 4800, 420); ctx.fill()
    setc(ctx, hexc('#323d3a')); ctx.rectangle(-600, CFLOOR - 426, 4800, 12); ctx.fill()
    for (x, y, r, a) in STAINS:
        setc(ctx, (0, 0, 0, a)); ellipse(ctx, x*2 - 300, y*0.7, r, r*0.7); ctx.fill()
    # dead ceiling lamps
    for x in range(-400, 4200, 520):
        setc(ctx, hexc('#2a2d30')); rrect(ctx, x, 140, 240, 34, 8); ctx.fill()
        setc(ctx, hexc('#3b3f44')); rrect(ctx, x + 12, 170, 216, 14, 5); ctx.fill()
    # black windows (no sun) and lockers
    for x in range(-300, 4200, 1040):
        setc(ctx, hexc('#2e3134')); ctx.rectangle(x - 14, 330, 368, 418); ctx.fill()
        setc(ctx, hexc('#07080a')); ctx.rectangle(x, 344, 340, 390); ctx.fill()
        setc(ctx, hexc('#2e3134')); ctx.rectangle(x + 163, 344, 14, 390); ctx.fill(); ctx.rectangle(x, 530, 340, 12); ctx.fill()
    for x0 in range(260, 4200, 1040):
        for i in range(5):
            xx = x0 + i*92
            setc(ctx, hexc('#4a5a6e')); rrect(ctx, xx, CFLOOR - 560, 86, 560, 4); ctx.fill()
            setc(ctx, hexc('#3b495a'))
            for j in range(4): ctx.rectangle(xx + 20, CFLOOR - 530 + j*16, 46, 7); ctx.fill()
            setc(ctx, hexc('#8a8f96')); rrect(ctx, xx + 66, CFLOOR - 330, 10, 50, 3); ctx.fill()
    # floor
    setc(ctx, hexc('#5c5349')); ctx.rectangle(-600, CFLOOR, 4800, 1400); ctx.fill()
    setc(ctx, hexc('#4b443c')); ctx.set_line_width(4)
    for i in range(-12, 50):
        ctx.move_to(i*120, CFLOOR); ctx.line_to(i*120 + (i*120 - 540)*0.8, CFLOOR + 1200); ctx.stroke()
    for j in range(1, 8):
        yy = CFLOOR + (j**1.6)*24
        ctx.move_to(-600, yy); ctx.line_to(4200, yy); ctx.stroke()
    setc(ctx, (0, 0, 0, 0.35)); ctx.rectangle(-600, CFLOOR, 4800, 14); ctx.fill()


def basement_exit(ctx, x0):
    """the open basement door on the corridor wall: stairs down into black, the body leaning in it"""
    setc(ctx, hexc('#2a2622')); ctx.rectangle(x0 - 30, CFLOOR - 810, 370, 810); ctx.fill()
    setc(ctx, hexc('#060506')); ctx.rectangle(x0, CFLOOR - 780, 310, 780); ctx.fill()
    setc(ctx, hexc('#4b5154')); ctx.rectangle(x0 + 306, CFLOOR - 780, 60, 780); ctx.fill()


GYM_X = 2900        # centre of the gym double door (corridor coordinates)

def gym_doors(ctx, opn=0.0, rattle=0.0, t=0.0):
    x0, x1, top = GYM_X - 300, GYM_X + 300, CFLOOR - 860
    setc(ctx, hexc('#2c2824')); ctx.rectangle(x0 - 40, top - 40, x1 - x0 + 80, CFLOOR - top + 40); ctx.fill()
    setc(ctx, hexc('#020203')); ctx.rectangle(x0, top, x1 - x0, CFLOOR - top); ctx.fill()
    # sign
    setc(ctx, hexc('#1d3a66')); rrect(ctx, GYM_X - 260, top - 190, 520, 110, 12); ctx.fill()
    setc(ctx, hexc('#e8e6df')); ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(76); ext = ctx.text_extents('СПОРТЗАЛ')
    ctx.move_to(GYM_X - ext.width/2 - ext.x_bearing, top - 135 - ext.height/2 - ext.y_bearing); ctx.show_text('СПОРТЗАЛ')
    for side in (-1, 1):
        w = 300*(1 - (0.75*opn if side == 1 else 0))
        jit = math.sin(t*60)*4*rattle*side
        lx = x0 if side == -1 else x1 - w
        ctx.save(); ctx.translate(jit, 0)
        setc(ctx, hexc('#7a3b2a')); ctx.rectangle(lx + 4, top + 4, w - 8, CFLOOR - top - 4); ctx.fill()
        setc(ctx, hexc('#6a3323')); ctx.rectangle(lx + 30, top + 360, w - 60, 400); ctx.fill()
        if w > 120:
            cxw = lx + w/2
            setc(ctx, hexc('#9aa0a6')); circle(ctx, cxw, top + 200, 74); ctx.fill()
            setc(ctx, hexc('#030304')); circle(ctx, cxw, top + 200, 60); ctx.fill()
            setc(ctx, hexc('#b0b4b8')); rrect(ctx, lx + 40, top + 430, w - 80, 26, 10); ctx.fill()
        ctx.restore()


def runner_x(t, t0, x0, x1, dur):
    return lerp(x0, x1, smooth((t - t0)/dur))


def run_group(ctx, t, gx, run=1.0, lit=1.0, look=(1, 0), gosha_mouth=0.0, vov_mouth=0.0, girl_mouth=0.0):
    """three kids moving right: girl (held by Vovan), Vovan, Gosha ahead with the lighter. gx = Gosha's x."""
    ph = t*13
    bob = lambda o: -abs(math.sin(ph + o))*22*run
    rp = None if run < 0.05 else ph
    vx = gx - 240
    vla = (25, 5)
    vhx, _ = hand_off(KID_S, -1, vla)
    gra = (25, 5)
    ghx, _ = hand_off(GIRL_S, 1, gra)
    girl_x = vx + vhx - ghx
    draw_person(ctx, 'girl', girl_x, FEET + 40 + bob(1.0), GIRL_S, dict(run=rp, la=(30, 20), ra=gra, look=look, brow=1.0, pale=0.35,
                                                                       mouth=girl_mouth))
    draw_person(ctx, 'vovan', vx, FEET + 10 + bob(2.0), KID_S, dict(run=None if rp is None else rp + 2, la=vla, ra=(40, 40), look=look,
                                                                  brow=1.0, pale=0.6, mouth=vov_mouth))
    hands = draw_person(ctx, 'gosha', gx, FEET + 20 + bob(0.5), KID_S, dict(run=None if rp is None else rp + 1, la=(30, 40), ra=(165, -15),
                                                                          look=look, brow=1.0, pale=0.5, mouth=gosha_mouth))
    hx, hy = hands[1]
    draw_lighter(ctx, hx, hy - 20, t, lit)
    return [flame_light(ctx, hx, hy - 20, t, lit, lerp(380, 900, lit), lerp(0.5, 1.25, lit))]


def flame_of(t):
    """flame size: shrinks through the run, gutters near the gym, dies on ПОГАС"""
    if t >= T_POGAS + 0.1: return 0.0
    base = lerp(1.0, 0.55, smooth((t - T_ZAZH)/2.5))
    base = lerp(base, 0.4, smooth((t - (T_GASNET - 0.3))/0.6))
    if t > T_POGAS - 0.35: base *= (0.3 if int(t*25) % 2 else 0.9)
    return base*(1 + 0.08*math.sin(t*37))


def scene6(ctx, t):  # corridor: they dash past the body in the basement door; the flame shrinks
    a = S('06_narr'); b = S('07_vovan')
    gx = runner_x(t, a - 0.2, 760, 2300, b - a + 0.6)
    begin(ctx, zoom=1.1, cx=gx - 330, cy=FEET - 600, shake=1.5, t=t)
    draw_corridor(ctx)
    basement_exit(ctx, 200)
    body2(ctx, t, x=355, smile=0.0, mouth=0.4, look=(1, 0.2), lean=0.0, tremble=t*0.3, brow=1.0, la=(40, 60), ra=(30, 80))
    gym_doors(ctx, 0.0)
    lights = run_group(ctx, t, gx, lit=flame_of(t))
    lx, ly = dev(ctx, 400, CFLOOR - 500)
    lights.append((lx, ly, 0.2, COLD, 600, 0))
    return lights, (0.02, 0.02, 0.03)


def scene7(ctx, t):  # the gym door: «Вот он, спортзал… Гоша, огонь гаснет!»
    a = LT('07_vovan'); k = smooth((t - a)/3.8)
    gx = runner_x(t, S('06_narr') - 0.2, 760, 2300, S('07_vovan') - S('06_narr') + 0.6)
    gx = lerp(gx, 2650, smooth((t - a)/1.2))
    run = 1 - smooth((t - a - 0.4)/0.6)
    begin(ctx, zoom=lerp(1.1, 1.2, k), cx=lerp(2300, 2360, k), cy=FEET - 640, shake=1.2, t=t)
    draw_corridor(ctx)
    gym_doors(ctx, 0.0)
    lights = run_group(ctx, t, gx, run=run, lit=flame_of(t), look=(1, -0.4) if t < T_GASNET - 0.4 else (1, 0.6),
                       vov_mouth=mouth_env('07_vovan', t))
    lx, ly = dev(ctx, 2300, CFLOOR - 700)
    lights.append((lx, ly, 0.45, COLD, 900, 0))
    return lights, (0.02, 0.02, 0.03)


def scene8(ctx, t):  # the flame dies at the door; from the dark gym — a short whistle
    a = LT('08_narr'); k = smooth((t - a)/6.0)
    rat = clamp(1 - abs(t - T_SVISTNUL - 0.2)/0.4)
    begin(ctx, zoom=lerp(1.2, 1.7, k), cx=lerp(2400, GYM_X - 40, k), cy=lerp(FEET - 620, CFLOOR - 520, k), shake=1.0 + 4*rat, t=t)
    draw_corridor(ctx)
    gym_doors(ctx, 0.0, rattle=rat, t=t)
    lit = flame_of(t)
    lights = run_group(ctx, t, 2650, run=0.0, lit=lit, look=(1, -0.5))
    lx, ly = dev(ctx, 2300, CFLOOR - 700)
    lights.append((lx, ly, 0.55, COLD, 900, 0))
    e = EMIT['ctx']
    if e is not None and t > T_SVISTNUL - 0.05:  # faint sound arcs from the door crack
        e.set_matrix(ctx.get_matrix()); e.set_line_width(5)
        q = clamp((t - T_SVISTNUL)/1.0)
        for i in range(3):
            kk = clamp(q*1.4 - i*0.2)
            if 0 < kk < 1:
                setc(e, (0.9, 0.9, 1.0, 0.45*(1 - kk)))
                e.new_sub_path(); e.arc(GYM_X, CFLOOR - 520, 40 + 380*kk, math.pi*0.6, math.pi*1.4); e.stroke()
    return lights, (0.02, 0.02, 0.03)


def scene9(ctx, t):  # dark: the girl whispers «Палыч же остался в подвале… Тогда кто там свистит?»
    a = LT('09_girl'); k = smooth((t - a)/3.9)
    gx = 2650
    girl_x = gx - 240 + hand_off(KID_S, -1, (25, 5))[0] - hand_off(GIRL_S, 1, (25, 5))[0]
    begin(ctx, zoom=lerp(2.2, 2.35, k), cx=girl_x + 60, cy=FEET - 420, shake=1.0, t=t)
    draw_corridor(ctx)
    draw_person(ctx, 'vovan', gx - 240, FEET + 10, KID_S, dict(la=(25, 5), ra=(40, 40), look=(1, -0.3), brow=1.0, pale=0.6))
    draw_person(ctx, 'girl', girl_x, FEET + 40, GIRL_S, dict(la=(30, 20), ra=(25, 5), look=(1, -0.2), brow=1.0, pale=0.35,
                                                           mouth=mouth_env('09_girl', t)*0.7, tremble=t*0.05))
    lx, ly = dev(ctx, girl_x + 500, FEET - 800)
    return [(lx, ly, 0.75, COLD, 800, 0)], (0.02, 0.02, 0.03)


def scene10(ctx, t):  # final: the right door leaf creaks open into black; a whistle swings in the dark
    a = S('10_final')
    opn = smooth((t - a - 0.4)/2.2)*0.5
    zin = smooth((t - a)/3.5)
    begin(ctx, zoom=lerp(1.6, 2.1, zin), cx=lerp(GYM_X - 60, GYM_X + 120, zin), cy=CFLOOR - 480, shake=0.8, t=t)
    draw_corridor(ctx)
    gym_doors(ctx, opn, t=t)
    lx, ly = dev(ctx, GYM_X - 600, CFLOOR - 700)
    e = EMIT['ctx']
    g = smooth((t - a - 1.6)/0.8)
    if e is not None and g > 0:
        e.set_matrix(ctx.get_matrix())
        sw = 0.35*math.sin((t - a)*2.4)
        px, py = GYM_X + 190, CFLOOR - 860
        wx, wy = px + math.sin(sw)*300, py + math.cos(sw)*300
        e.set_line_width(4); setc(e, (0.85, 0.86, 0.9, 0.55*g))
        e.move_to(px - 12, py); e.line_to(wx, wy); e.line_to(px + 12, py); e.stroke()
        e.save(); e.translate(wx, wy); e.rotate(-sw)
        setc(e, (0.8, 0.82, 0.86, 0.9*g)); rrect(e, -26, 0, 52, 30, 10); e.fill(); circle(e, -14, 32, 18); e.fill()
        setc(e, (1, 1, 1, 0.9*g)); rrect(e, -18, 5, 18, 6, 3); e.fill()
        e.restore()
    return [(lx, ly, 0.6, COLD, 900, 0)], (0.02, 0.02, 0.03)


NAMES = ['01_narr', '02_palych', '03_narr', '04_palych', '05_gosha', '06_narr', '07_vovan', '08_narr', '09_girl']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]
SCENES = []
for i, fn in enumerate(FNS):
    a = 0.0 if i == 0 else S(NAMES[i])
    b = S(NAMES[i + 1]) if i + 1 < len(NAMES) else S('10_final')
    SCENES.append((a, b, fn))
END = S('10_final') + 4.0
SCENES.append((S('10_final'), END, scene10))
DUR = END + 3.3
EP, EPNAME = 18, 'СВИСТОК'
