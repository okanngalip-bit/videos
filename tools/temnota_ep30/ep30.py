# ================= episode 30 «Чужой голос» =================
LAST = '11_narr'
T_GO = WT('02_vovan', 'ГОША,')                 # Vovan starts toward the door
T_STOP = WT('03_gosha', 'СТОЙ,') + 0.2          # ...and stops
T_LIFT = WT('05_narr', 'ПОДНЯЛА')               # the girl's shadow lifts its head
T_CRAWL = WT('05_narr', 'ПОДПОЛЗЛА')            # crawls to the whistle
T_PUSH = WT('05_narr', 'ТОЛКНУЛА')              # pushes it to Vovan
T_TAKE = LT('06_vovan') - 0.2                    # whistle in Vovan's hand (scene boundary)
T_SMILE = LT('07_palych') - 0.1                  # the girl's face: Palych's voice and teeth
T_LIPS = WT('09_narr', 'ПОДНЁС')                 # whistle to his lips
T_BLINK = WT('09_narr', 'МИГНУЛ.')               # the floodlight blinks
T_FL = LT('10_gosha') - 0.3                      # wire comes apart: flicker
OFFS = [(WT('11_narr', 'ВСПЫШКОЙ') - 0.05, 0.45), (WT('11_narr', 'ДЕВОЧКА') + 0.1, 0.4), (WT('11_narr', 'ШАГ') - 0.05, 0.4)]
T_DARK = LEND(LAST) + 0.05
T_LAST = T_DARK + 0.55                           # one last flash: she is right beside Vovan
PSC = 0.88


def S(name, d=0.2):
    return LT(name) - d


GY = FEET + 10
GX1 = 2200
VX0, VX1 = 420, 395
VY = FEET - 40
RT = (2260, 1790)
CUT_Y = RT[1] - 250
J = (RT[0] + 26 + 8, CUT_Y)
LAMP_HEAD = (RT[0], RT[1] - 510)
DOOR_Y = FLOOR + 14
WH0 = (-30, FEET + 30)
WH1 = (300, FEET + 66)


def in_off(t):
    if T_BLINK < t < T_BLINK + 0.22: return True
    for a, d in OFFS:
        if a < t < a + d: return True
    if T_DARK < t < T_LAST or t > T_LAST + 0.3: return True
    return False


def on(t):
    """the right floodlight: steady, blinks, then the twisted wire gives way"""
    if in_off(t): return 0.0
    base = 0.95 + 0.05*math.sin(t*31)
    if T_FL < t < OFFS[0][0]:
        r = random.Random(int(t*12)).random()
        if r > 0.72: return 0.0
        if r > 0.5: return 0.45
    if t > OFFS[0][0]: base *= 0.8
    return base


def power(t): return on(t)


def sparking(t):
    if T_FL < t < T_DARK:
        return random.Random(int(t*15) + 5).random() > 0.45 or (on(t) < 0.5 and on(t) > 0)
    return T_BLINK - 0.1 < t < T_BLINK + 0.3


def vov_x(t):
    return lerp(VX0, VX1, smooth((t - T_GO)/(T_STOP - T_GO)))


def hand_targets():
    return (J[0] - 10, J[1] - 12), (J[0] + 8, J[1] + 12)


def mixang(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))


def gosha_state(t):
    x, y = GX1, GY
    p = dict(look=(-1, -0.05), brow=1.0, pale=0.45, tremble=t*0.06,
             mouth=max(mouth_env('03_gosha', t), mouth_env('08_gosha', t), mouth_env('10_gosha', t)))
    L, R = hand_targets()
    p['la'] = ik(-1, (L[0] - x)/KID_S, (L[1] - y)/KID_S + 270)
    p['ra'] = ik(1, (R[0] - x)/KID_S, (R[1] - y)/KID_S + 270)
    if S('03_gosha') < t < S('04_girl'): p['brow'] = 1.3
    if t > T_FL:
        p['brow'] = 1.35; p['tremble'] = t*0.35; p['lid'] = 0.3; p['look'] = (0.6, 0.4)
    if t > LT('11_narr'): p['look'] = (-1, 0.0)
    return x, y, p


def vovan_state(t):
    x = vov_x(t)
    p = dict(la=(20, 20), ra=(24, 20), look=(-1, -0.1), brow=0.6, pale=0.0,
             mouth=max(mouth_env('02_vovan', t), mouth_env('06_vovan', t)))
    if S('02_vovan') < t < T_STOP:
        p['ra'] = (150, 20); p['brow'] = 0.0                            # reaching out to her
    if T_STOP < t < T_TAKE:
        p['brow'] = 1.1; p['look'] = (-1, 0.05)
    if t > T_PUSH: p['look'] = (-0.6, 0.6)                              # watching the whistle slide
    if t > T_TAKE:
        p['ra'] = (92, 4); p['look'] = (0.4, 0.45); p['brow'] = 1.0  # whistle in his hand
    if t > S('07_palych'): p['look'] = (-1, 0.0); p['brow'] = 1.4; p['pale'] = 0.2; p['tremble'] = t*0.05
    if t > T_LIPS - 0.2:
        l = smooth((t - T_LIPS + 0.2)/0.6)
        a = ik(1, 46, -352)
        p['ra'] = mixang(p['ra'], a, l); p['mouth'] = 0.0
    if t > T_BLINK: p['tremble'] = t*0.08
    return x, VY, p


# ---------- the girl in the doorway (dark, white eyes) ----------
def girl_x(t):
    x = -190
    for i, (a, d) in enumerate(OFFS):
        x = lerp(x, (-90, 5, 90)[i], smooth((t - a - 0.05)/(d - 0.1)))
    x = lerp(x, 165, smooth((t - T_DARK - 0.05)/0.4))
    return x


def girl_in_door(ctx, t):
    x, y = girl_x(t), DOOR_Y if t < OFFS[0][0] else lerp(DOOR_Y, FEET + 40, smooth((t - OFFS[0][0])/1.2))
    s = GIRL_S*0.9
    smile = smooth((t - T_SMILE)/0.5)
    wave = math.sin(t*3.0)
    k = 1 - smooth((t - LT('02_vovan') - 1.0)/1.5)          # stops waving once Vovan comes
    if t > LT('04_girl') - 0.3: k = max(k, smooth((t - LT('04_girl') + 0.3)/0.5)*(1 - smooth((t - LEND('04_girl'))/0.6)))
    ra = mixang((30, 40), (140 + 15*wave, 30), k)
    if t > LT('11_narr'): ra = (60, 70)                     # reaching for Vovan
    pose = dict(la=(25, 20), ra=ra, look=(1, 0.2), brow=0.0, smile=0.0, pale=0.6)
    ctx.push_group()
    draw_person(ctx, 'girl', x, y, s, pose)
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(0.4)
    setc(ctx, (0.04, 0.035, 0.06, 0.72)); ctx.mask(g)
    hx, hy = x, y - 700*s
    for kk in (-1, 1):
        ey = 12 - 4*smile
        emit_ellipse(ctx, hx + kk*48*s, hy + 5*s, 11, ey, (0.95, 0.95, 0.9, 1))
        emit_ellipse(ctx, hx + kk*48*s + 4, hy + 8*s, 4, min(4, ey), (0.05, 0.05, 0.05, 1))
    m = max(mouth_env('04_girl', t), mouth_env('07_palych', t))
    e = EMIT['ctx']
    if e is not None and smile > 0.02:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.85*smile))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s + 8*s*m); e.close_path(); e.fill()


# ---------- the girl's hostless shadow pushes the whistle ----------
SL = 560


def shadow_head(t):
    """head position and floor angle of the girl's shadow"""
    h0 = (60 - 0.9*SL, FEET + 40)
    a = math.pi
    x = h0[0]
    c = smooth((t - T_CRAWL)/(T_PUSH - T_CRAWL))
    x = lerp(x, WH0[0] - 70, c); a = lerp(math.pi, 2*math.pi, c)
    p = smooth((t - T_PUSH)/1.1)
    x = lerp(x, WH1[0] - 70, p)
    return x, FEET + 40, a


def whistle_pos(t):
    p = smooth((t - T_PUSH)/1.1)
    return lerp(WH0[0], WH1[0], p), lerp(WH0[1], WH1[1], p)


def girl_floor_shadow(ctx, t):
    hx, hy, a = shadow_head(t)
    w = 1.15
    wig = math.sin(t*5)*0.04 if t > T_LIFT else 0
    a += wig
    fx = hx - 0.9*SL*math.cos(a); fy = hy - 0.9*SL*math.sin(a)*0.45
    ctx.save()
    ctx.rectangle(-3000, FLOOR + 2, 9000, 4000); ctx.clip()
    ctx.translate(fx, fy); ctx.scale(1, 0.45); ctx.rotate(a)
    setc(ctx, (0.03, 0.02, 0.03, 0.85*min(1, on(t))))
    L = SL
    for o in (-38, 38):
        rrect(ctx, 0, o*w - 24*w, L*0.46, 48*w, 24*w); ctx.fill()
    rrect(ctx, L*0.42, -95*w, L*0.38, 190*w, 30*w); ctx.fill()
    for o in (-118, 118):
        rrect(ctx, L*0.48, o*w - 22*w, L*0.30, 44*w, 22*w); ctx.fill()
    rrect(ctx, L*0.78, -22*w, L*0.06, 44*w, 10); ctx.fill()
    lift = 1 + 0.12*smooth((t - T_LIFT)/0.6)
    ellipse(ctx, L*0.9, 0, 70*w*lift, 85*w*lift); ctx.fill()
    for o in (-1, 1):
        ellipse(ctx, L*0.95, o*112*w, 34*w, 40*w); ctx.fill()
    ctx.restore()
    ey = smooth((t - T_LIFT)/0.5) * (1 - 0.6*smooth((t - LT('07_palych'))/1.0))
    if ey > 0.01:
        for k in (-1, 1):
            emit_ellipse(ctx, hx + 6, hy + k*15, 7, 5, (1, 1, 0.95, ey))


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


def cable(ctx, t):
    x, y = RT
    cx = x + 26
    gap = 6*smooth((t - T_FL)/2.0) + (8 if in_off(t) and t > T_FL else 0)
    lo = (J[0] + 4, J[1] + 8 + gap); up = (J[0] - 4, J[1] - 8 - gap)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); setc(ctx, hexc('#121214'))
    ctx.move_to(cx, y - 66); ctx.curve_to(cx + 30, y - 120, cx + 10, y - 170, lo[0], lo[1]); ctx.stroke()
    ctx.move_to(up[0], up[1]); ctx.curve_to(cx + 8, CUT_Y - 80, cx + 4, y - 400, cx + 4, y - 440); ctx.line_to(x + 40, y - 450); ctx.stroke()
    setc(ctx, hexc('#e08a3a')); ctx.set_line_width(3)
    for i in range(3):
        ctx.move_to(J[0] - 10, J[1] - 10 + i*9); ctx.line_to(J[0] + 10, J[1] - 5 + i*9); ctx.stroke()


def sparks(ctx, t):
    e = EMIT['ctx']
    if e is None or not sparking(t): return
    r = random.Random(int(t*30))
    if r.random() < 0.15: return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    jx, jy = J
    setc(e, (1, 1, 0.85, 0.95)); circle(e, jx, jy, 8 + 8*r.random()); e.fill()
    for i in range(16):
        a = r.uniform(0, 2*math.pi); d0 = r.uniform(10, 40); d1 = d0 + r.uniform(40, 150)
        e.set_line_width(r.uniform(3, 6))
        setc(e, (1, r.uniform(0.75, 0.95), r.uniform(0.3, 0.6), 0.95))
        e.move_to(jx + d0*math.cos(a), jy + d0*math.sin(a) + 0.5*d0); e.line_to(jx + d1*math.cos(a), jy + d1*math.sin(a) + 0.002*d1*d1); e.stroke()


def spark_level(t):
    if not sparking(t): return 0.0
    return 0.25 + 0.75*random.Random(int(t*30) + 99).random()


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def shadows(ctx, t, gx, gp, vx, vp):
    o = on(t)
    if o < 0.05: return
    a = 0.6*min(1, o)
    vp2 = dict(vp); vp2.pop('run', None)
    host_shadow(ctx, 'vovan', vp2, a, vx, VY, vx - 260)
    host_shadow(ctx, 'gosha', dict(gp), a, gx, GY, gx - 650)


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp = gosha_state(t)
    vx, vy, vp = vovan_state(t)
    shadows(ctx, t, gx, gp, vx, vp)
    girl_floor_shadow(ctx, t)
    girl_in_door(ctx, t)
    left_tripod(ctx)
    if t < T_TAKE: whistle_floor(ctx, *whistle_pos(t))
    vh = draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    if t >= T_TAKE:
        lips = t > T_LIPS - 0.2
        if lips: front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
        whistle_hand(ctx, vh[1][0] + 4, vh[1][1] - 4, 0.8, cord=not lips)
    right_tripod_back(ctx, t)
    draw_person(ctx, 'gosha', gx, gy, KID_S, gp)
    clear_emit(ctx, lambda c: draw_person(c, 'gosha', gx, gy, KID_S, gp))
    cable(ctx, t)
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
def scene1(ctx, t):   # the girl waves from the dark doorway
    k = smooth(t/5.5)
    begin(ctx, zoom=lerp(0.95, 1.1, k), cx=lerp(200, 60, k), cy=lerp(1330, 1300, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene2(ctx, t):   # Vovan: it's her! she's alive!
    a = S('02_vovan'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.45, 1.25, k), cx=vov_x(t) - 60, cy=FEET - 440, shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene3(ctx, t):   # Gosha: stop! I can't let go of the wire
    a = S('03_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.4, 1.6, k), cx=lerp(2200, 2240, k), cy=FEET - 470, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene4(ctx, t):   # the girl: come to me, I'm so cold
    a = S('04_girl'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.35, 1.6, k), cx=lerp(-120, -170, k), cy=lerp(1300, 1220, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene5(ctx, t):   # her shadow lifts its head and pushes the whistle
    hx, hy, a = shadow_head(t)
    wx, wy = whistle_pos(t)
    begin(ctx, zoom=1.2, cx=lerp(-150, 140, smooth((t - T_CRAWL + 0.5)/(LEND('05_narr') - T_CRAWL + 0.3))), cy=FEET - 240, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene6(ctx, t):   # Vovan: the whistle? she wants me to blow it?
    a = S('06_vovan'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=VX1 + 40, cy=FEET - 470, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene7(ctx, t):   # Palych's voice out of the girl
    a = S('07_palych'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.5, 1.85, k), cx=-185, cy=lerp(1230, 1180, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene8(ctx, t):   # Gosha: that's Palych's voice!
    a = S('08_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.5, 1.6, k), cx=lerp(2230, 2260, k), cy=FEET - 460, shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene9(ctx, t):   # one creature, many bodies... whistle to his lips... the light blinks
    a = S('09_narr'); k = smooth((t - a)/6.5)
    begin(ctx, zoom=lerp(1.0, 1.35, k), cx=lerp(60, 260, k), cy=lerp(1330, FEET - 440, k), shake=0.4 + sh(t, T_BLINK, 4, 0.3), t=t)
    world(ctx, t); return lights(ctx, t)


def scene10(ctx, t):  # Gosha: the wire is coming apart!
    a = S('10_gosha'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.5, 1.7, k), cx=2250, cy=lerp(FEET - 430, FEET - 470, k), shake=1.5 + 3*spark_level(t), t=t)
    world(ctx, t); return lights(ctx, t)


def scene11(ctx, t):  # with every flash she stands a step closer
    a = S('11_narr'); k = smooth((t - a)/(END - a))
    begin(ctx, zoom=lerp(1.05, 1.3, k), cx=lerp(80, 190, k), cy=lerp(1330, 1300, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


NAMES = ['01_narr', '02_vovan', '03_gosha', '04_girl', '05_narr', '06_vovan', '07_palych', '08_gosha', '09_narr', '10_gosha', '11_narr']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
END = T_LAST + 1.4
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 30, 'ЧУЖОЙ ГОЛОС'
