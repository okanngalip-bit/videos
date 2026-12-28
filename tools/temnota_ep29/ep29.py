# ================= episode 29 «Искры» =================
LAST = '12_girl'
T_STEP = LT('04_narr')                          # Gosha steps up to the pole
T_GRAB = WT('04_narr', 'НАШЁЛ')                 # finds the two bitten ends
T_JOIN = WT('04_narr', 'ПРИЖАЛ')                # presses them together
T_SPARK = WT('05_gosha', 'АЙ!') - 0.15           # sparks start
T_ON = WT('06_narr', 'ВСПЫХНУЛ')                 # the second floodlight blazes
T_REL = LT('08_gosha') - 0.3                     # Gosha lets go and looks behind him
T_TURN = WT('09_narr', 'ОБЕРНУЛСЯ')              # Vovan turns to the girl's place
T_CRAWL = WT('11_narr', 'ТОЛЬКО') - 0.2          # the hostless shadow crawls to the door
PSC = 0.88


def S(name, d=0.2):
    return LT(name) - d


GY = FEET + 10
GX0, GX1 = 2100, 2200
GIRLX = 1180
VX, VY = 420, FEET - 40
BY = FEET - 50
RT = (2260, 1790)
CUT_Y = RT[1] - 250
J = (RT[0] + 26 + 8, CUT_Y)          # where the two cable ends meet
LAMP_HEAD = (RT[0], RT[1] - 510)
DOOR_GIRL = (-190, FLOOR + 14)


def on(t):
    """the right floodlight: dead, then flickers with the sparks, then blazes"""
    if t < T_SPARK + 0.4: return 0.0
    if t < T_ON:
        r = random.Random(int(t*20)).random()
        return 0.35 if r > 0.8 else 0.0
    return min(1.0, 0.25 + (t - T_ON)/0.25) * (0.93 + 0.07*math.sin(t*31))


def power(t): return on(t)


def sparking(t): return T_SPARK < t < T_ON + 0.6


def body_x(t):
    x = 2430
    x = lerp(x, 2370, smooth((t - LT('02_palych'))/1.6))
    x = lerp(x, 2470, smooth((t - T_SPARK)/0.5))
    return x


def body_alpha(t): return 1 - smooth((t - T_ON)/0.15)


def gosha_x(t): return lerp(GX0, GX1, smooth((t - T_STEP)/0.9))


def hand_targets(t):
    """world positions of Gosha's left / right hands on the cable"""
    lo = (J[0], CUT_Y + 26); up = (J[0], CUT_Y - 26)
    k = smooth((t - T_JOIN)/0.5)
    L = (lerp(up[0] - 6, J[0] - 10, k), lerp(up[1] - 10, J[1] - 12, k))
    R = (lerp(lo[0] + 6, J[0] + 8, k), lerp(lo[1] + 12, J[1] + 12, k))
    return L, R


def mixang(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))


def gosha_state(t):
    x, y = gosha_x(t), GY
    rest_l, rest_r = (24, 20), (28, 30)
    p = dict(la=rest_l, ra=rest_r, look=(1, -0.1), brow=1.0, pale=0.5, tremble=t*0.08,
             mouth=max(mouth_env('05_gosha', t), mouth_env('08_gosha', t)))
    if S('02_palych') < t < T_STEP: p['look'] = (0.4, 0.0); p['lid'] = 0.0
    if T_STEP < t < T_STEP + 0.9: p['run'] = (t - T_STEP)*6.0
    g = smooth((t - T_GRAB + 0.5)/0.6) * (1 - smooth((t - T_REL)/0.5))
    if g > 0:
        L, R = hand_targets(t)
        a = ik(-1, (L[0] - x)/KID_S, (L[1] - y)/KID_S + 270)
        b = ik(1, (R[0] - x)/KID_S, (R[1] - y)/KID_S + 270)
        p['la'] = mixang(rest_l, a, g); p['ra'] = mixang(rest_r, b, g)
        p['look'] = (1, 0.5)
    if sparking(t):
        p['brow'] = 1.3; p['tremble'] = t*0.4; p['lid'] = 0.35
    if T_ON < t < T_REL:
        p['look'] = (-0.6, -0.1); p['lid'] = 0.25*(1 - smooth((t - T_ON)/1.5))
    if t > T_REL:
        p['look'] = (1, -0.1) if (t - T_REL) % 2.2 < 1.1 else (-1, -0.1)
        p['tremble'] = t*0.05; p['pale'] = 0.35
    if t > LT('10_vovan') - 0.4:
        p['look'] = (-1, -0.05); p['pale'] = 0.5
    return x, y, p


def vovan_pose(t):
    p = dict(la=(20, 20), ra=(24, 20), look=(1, -0.1), brow=1.0, pale=0.0,
             mouth=max(mouth_env('03_vovan', t), mouth_env('07_vovan', t), mouth_env('10_vovan', t)))
    if t < T_ON: p['tremble'] = t*0.06
    if S('03_vovan') < t < S('04_narr'):
        p['ra'] = (150, 15); p['la'] = (35, 40)                     # waving, shouting into the dark
    if T_ON + 0.3 < t < T_REL + 0.6:
        k = smooth((t - T_ON - 0.3)/0.4)
        p['la'] = mixang((20, 20), (160, 12), k); p['ra'] = mixang((24, 20), (160, 12), k)
        p['brow'] = 0.2; p['look'] = (1, -0.2)
    if T_REL + 0.6 < t < T_TURN - 0.4:
        k = smooth((t - T_REL - 0.6)/0.5)
        p['la'] = mixang((160, 12), (20, 20), k); p['ra'] = mixang((160, 12), (24, 20), k); p['look'] = (1, -0.1)
    if t > T_TURN - 0.4:
        p['look'] = (1, 0.1); p['brow'] = 1.2; p['pale'] = 0.25
        p['la'] = (30, 60); p['ra'] = (34, 60)
    if t > LT('10_vovan') - 0.3:
        p['tremble'] = t*0.07; p['la'] = (40, 110); p['ra'] = (40, 110)
    return VX, VY, p


def girl_present(t): return t < T_GRAB      # taken in the dark, unseen


def girl_pose(t):
    return dict(la=(30, 60), ra=(34, 60), look=(1, 0.0), brow=1.0, pale=0.4, tremble=t*0.07)


# ---------- props ----------
def left_tripod(ctx):
    x, y = 290, 1790
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    setc(ctx, hexc('#14301f')); rrect(ctx, x - 46, y - 52, 92, 30, 5); ctx.fill()
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.1)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    setc(ctx, hexc('#4a4436')); rrect(ctx, -82, -54, 164, 108, 8); ctx.fill()
    ctx.restore()


def right_tripod_back(ctx, t):
    """legs, pole, head and the open battery (drawn behind Gosha)"""
    x, y = RT
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    o = on(t)
    ctx.save(); ctx.translate(*LAMP_HEAD); ctx.rotate(0.15)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    setc(ctx, hexc('#55585c')); rrect(ctx, -82, -54, 164, 108, 8); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if e is not None and o > 0.02:
        e.set_matrix(ctx.get_matrix()); e.save(); e.translate(*LAMP_HEAD); e.rotate(0.15)
        setc(e, (1, 0.98, 0.92, 0.95*min(1, o))); rrect(e, -82, -54, 164, 108, 8); e.fill(); e.restore()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    setc(ctx, hexc('#14301f')); rrect(ctx, x - 46, y - 52, 92, 30, 5); ctx.fill()
    ctx.save(); ctx.translate(x - 60, y - 66); ctx.rotate(-1.9)
    setc(ctx, hexc('#2a7049')); rrect(ctx, 0, -10, 120, 14, 4); ctx.fill(); ctx.restore()
    if e is not None:
        e.set_matrix(ctx.get_matrix())
        for i in range(4):
            setc(e, (0.35, 0.95, 0.45, 0.9)); rrect(e, x - 42 + i*22, y - 48, 18, 22, 3); e.fill()


def cable(ctx, t, hands):
    """the bitten cable: hanging ends, then in Gosha's hands, then twisted together"""
    x, y = RT
    cx = x + 26
    g = smooth((t - T_GRAB + 0.5)/0.6)
    rel = t > T_REL
    (lx, ly), (rx, ry) = hands
    lo0 = (cx + 8, CUT_Y + 26); up0 = (cx + 8, CUT_Y - 26)
    if rel:
        lo = (J[0] + 4, J[1] + 8); up = (J[0] - 4, J[1] - 8)
    else:
        lo = (lerp(lo0[0], rx, g), lerp(lo0[1], ry, g)); up = (lerp(up0[0], lx, g), lerp(up0[1], ly, g))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); setc(ctx, hexc('#121214'))
    ctx.move_to(cx, y - 66); ctx.curve_to(cx + 30, y - 120, cx + 10, y - 170, lo[0], lo[1]); ctx.stroke()
    ctx.move_to(up[0], up[1]); ctx.curve_to(cx + 8, CUT_Y - 80, cx + 4, y - 400, cx + 4, y - 440); ctx.line_to(x + 40, y - 450); ctx.stroke()
    if rel:      # twisted joint wrapped round
        setc(ctx, hexc('#2a2a2e')); rrect(ctx, J[0] - 11, J[1] - 16, 22, 32, 6); ctx.fill()
        setc(ctx, hexc('#e08a3a')); ctx.set_line_width(3)
        for i in range(3):
            ctx.move_to(J[0] - 10, J[1] - 10 + i*9); ctx.line_to(J[0] + 10, J[1] - 5 + i*9); ctx.stroke()
    elif g < 0.5:
        setc(ctx, hexc('#e08a3a')); ctx.set_line_width(3.5)
        for i in range(-2, 3):
            ctx.move_to(lo[0] + i*1.5, lo[1]); ctx.line_to(lo[0] + i*4, lo[1] - 10); ctx.stroke()
            ctx.move_to(up[0] + i*1.5, up[1]); ctx.line_to(up[0] + i*4, up[1] + 10); ctx.stroke()


def sparks(ctx, t):
    e = EMIT['ctx']
    if e is None or not sparking(t): return
    r = random.Random(int(t*30))
    if r.random() < 0.12: return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    jx, jy = J
    setc(e, (1, 1, 0.85, 0.95)); circle(e, jx, jy, 10 + 8*r.random()); e.fill()
    for i in range(22):
        a = r.uniform(0, 2*math.pi); d0 = r.uniform(10, 50); d1 = d0 + r.uniform(50, 190)
        e.set_line_width(r.uniform(3.5, 7))
        setc(e, (1, r.uniform(0.75, 0.95), r.uniform(0.3, 0.6), 0.95))
        e.move_to(jx + d0*math.cos(a), jy + d0*math.sin(a) + 0.5*d0); e.line_to(jx + d1*math.cos(a), jy + d1*math.sin(a) + 0.002*d1*d1); e.stroke()


def spark_level(t):
    if not sparking(t): return 0.0
    return 0.25 + 0.75*random.Random(int(t*30) + 99).random()


# ---------- the body behind Gosha ----------
def body_dark(ctx, t, x, y, k, mo_name):
    if k < 0.01: return
    s = PSC
    mo = mouth_env(mo_name, t)
    ctx.push_group()
    draw_person(ctx, 'palych', x, y, s, dict(la=(8, 5), ra=(10, 8), look=(-0.7, 0.1), copy=1.0, smile=1.0, mouth=mo,
                                             brow=-0.4, pale=0.75))
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(k)
    hx, hy = x, y - 700*s
    bl = 0.1 if int(t*2.3) % 9 == 4 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s - 4, hy + 5*s, 8, 8*bl, (1, 1, 0.95, k))
    e = EMIT['ctx']
    if e is not None:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.75*k))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s + 6*s*mo); e.close_path(); e.fill()


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


# ---------- the girl's hostless shadow and the girl in the doorway ----------
def crawl_x(t): return lerp(GIRLX, 60, smooth((t - T_CRAWL)/(LEND(LAST) - T_CRAWL + 0.5)))


def girl_floor_shadow(ctx, t):
    if t < T_ON: return
    fx, fy = crawl_x(t), FEET + 40
    w = 1.15; L = 560
    wig = math.sin(t*5)*0.04 if t > T_CRAWL else 0
    ctx.save()
    ctx.rectangle(-3000, FLOOR + 2, 9000, 4000); ctx.clip()
    ctx.translate(fx, fy); ctx.scale(1, 0.45); ctx.rotate(math.pi + wig)
    setc(ctx, (0.03, 0.02, 0.03, 0.85*min(1, on(t))))
    for o in (-38, 38):
        rrect(ctx, 0, o*w - 24*w, L*0.46, 48*w, 24*w); ctx.fill()
    rrect(ctx, L*0.42, -95*w, L*0.38, 190*w, 30*w); ctx.fill()
    for o in (-118, 118):
        rrect(ctx, L*0.48, o*w - 22*w, L*0.30, 44*w, 22*w); ctx.fill()
    rrect(ctx, L*0.78, -22*w, L*0.06, 44*w, 10); ctx.fill()
    ellipse(ctx, L*0.9, 0, 70*w, 85*w); ctx.fill()
    for o in (-1, 1):                       # two pigtails
        ellipse(ctx, L*0.95, o*112*w, 34*w, 40*w); ctx.fill()
    ctx.restore()


def girl_in_door(ctx, t):
    a = smooth((t - LT(LAST) - 0.3)/1.2)
    if a < 0.01: return
    x, y = DOOR_GIRL; s = GIRL_S*0.9
    wave = math.sin((t - LT(LAST))*3.0)
    pose = dict(la=(25, 20), ra=(140 + 15*wave, 30), look=(1, 0.2), brow=0.0, smile=0.5, pale=0.6)
    ctx.push_group()
    draw_person(ctx, 'girl', x, y, s, pose)
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(0.3*a)
    hx, hy = x, y - 700*s
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s, hy + 5*s, 11, 12, (0.95, 0.95, 0.9, a))
        emit_ellipse(ctx, hx + kk*48*s + 4, hy + 8*s, 4, 4, (0.05, 0.05, 0.05, a))


def shadows(ctx, t, gx, gp, vp):
    o = on(t)
    if o < 0.05: return
    a = 0.6*min(1, o)
    host_shadow(ctx, 'vovan', vp, a, VX, VY, VX - 260)
    gp2 = dict(gp); gp2.pop('run', None)
    host_shadow(ctx, 'gosha', gp2, a, gx, GY, gx - 650)


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp = gosha_state(t)
    vx, vy, vp = vovan_pose(t)
    shadows(ctx, t, gx, gp, vp)
    whistle_floor(ctx, -30, FEET + 30)
    girl_in_door(ctx, t)
    girl_floor_shadow(ctx, t)
    left_tripod(ctx)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    if girl_present(t):
        ip = girl_pose(t)
        draw_person(ctx, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
        clear_emit(ctx, lambda c: draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, ip))
    body_dark(ctx, t, body_x(t), BY, body_alpha(t), '02_palych')
    right_tripod_back(ctx, t)
    hands = draw_person(ctx, 'gosha', gx, gy, KID_S, gp)
    clear_emit(ctx, lambda c: draw_person(c, 'gosha', gx, gy, KID_S, gp))
    cable(ctx, t, hands)
    sparks(ctx, t)


def lights(ctx, t):
    z = max(ctx.get_matrix().xx, 0.7)
    o = on(t)
    out_ = []
    gx_, gy_ = dev(ctx, RT[0], RT[1] - 40)
    out_.append((gx_, gy_, 0.22*(1 - 0.7*min(1, o)), (0.4, 1.0, 0.5), 520*z, 0))
    if o > 0.01:
        lx, ly = dev(ctx, LAMP_HEAD[0] - 80, LAMP_HEAD[1] + 10)
        out_.append((lx, ly, 0.8*o, LAMP, 2400*z, 0, math.pi + 0.12, 0.6))
        cx_, cy_ = dev(ctx, 1100, 1100)
        out_.append((cx_, cy_, 0.14*o, LAMP, 1500*z, 0))
    sl = spark_level(t)
    if sl > 0:
        jx, jy = dev(ctx, *J)
        out_.append((jx, jy, 0.9*sl, (1.0, 0.85, 0.55), 420*z, 30*z))
    cold = 0.09*(1 - min(1, o))
    bx, by = dev(ctx, 800, 1150)
    out_.append((bx, by, cold, COLD, 1100*z, 0))
    kk = 0.006 + 0.09*o
    return out_, (AMB[0] + kk, AMB[1] + kk*0.97, AMB[2] + kk*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # darkness, four green bars, someone breathing behind Gosha
    k = smooth(t/7.0)
    begin(ctx, zoom=lerp(1.25, 1.5, k), cx=lerp(2250, 2280, k), cy=lerp(1380, 1320, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene2(ctx, t):   # Palych: don't turn around
    a = S('02_palych'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.8, 2.0, k), cx=lerp(2300, 2280, k), cy=1180, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene3(ctx, t):   # Vovan shouts from the dark
    a = S('03_vovan'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.0, 1.1, k), cx=lerp(820, 780, k), cy=1350, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene4(ctx, t):   # groping for the two bitten ends
    a = S('04_narr'); k = smooth((t - a)/4.2)
    begin(ctx, zoom=lerp(1.4, 2.1, k), cx=lerp(2220, 2260, k), cy=lerp(1400, 1470, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene5(ctx, t):   # sparks, it bites
    a = S('05_gosha'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.6, 1.75, k), cx=2250, cy=1480, shake=1.5 + 3*spark_level(t), t=t)
    world(ctx, t); return lights(ctx, t)


def scene6(ctx, t):   # the floodlight blazes across the hall
    a = S('06_narr'); k = smooth((t - a)/4.8)
    begin(ctx, zoom=lerp(1.2, 0.9, k), cx=lerp(2200, 1950, k), cy=lerp(1300, 1250, k), shake=0.6 + sh(t, T_ON, 6, 0.4), t=t)
    world(ctx, t); return lights(ctx, t)


def scene7(ctx, t):   # Vovan: there's light!
    a = S('07_vovan'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=480, cy=FEET - 430, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene8(ctx, t):   # Gosha: where's Palych?
    a = S('08_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.5, 1.6, k), cx=lerp(2260, 2300, k), cy=FEET - 450, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene9(ctx, t):   # nowhere. Vovan turns to where the girl stood
    a = S('09_narr'); k = smooth((t - T_TURN + 0.3)/1.8)
    begin(ctx, zoom=lerp(1.4, 1.0, k), cx=lerp(470, 950, k), cy=lerp(FEET - 430, 1380, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene10(ctx, t):  # Vovan: Gosha... where is she?
    a = S('10_vovan'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.7, 1.85, k), cx=470, cy=FEET - 470, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene11(ctx, t):  # the shadow with two pigtails crawls to the door
    a = S('11_narr')
    begin(ctx, zoom=1.15, cx=crawl_x(t) - 120, cy=FEET - 250, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene12(ctx, t):  # her voice from the dark doorway
    a = S('12_girl'); k = smooth((t - a)/5.0)
    begin(ctx, zoom=lerp(1.15, 1.45, k), cx=lerp(-60, -150, k), cy=lerp(1420, 1230, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


NAMES = ['01_narr', '02_palych', '03_vovan', '04_narr', '05_gosha', '06_narr', '07_vovan', '08_gosha', '09_narr', '10_vovan', '11_narr', '12_girl']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = LEND(LAST) + 1.7
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 29, 'ИСКРЫ'
