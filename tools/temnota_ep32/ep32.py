# ================= episode 32 «Выбор» =================
LAST = '12_vovan'
T_RAISE = WT('04_narr', 'ПОДНЯЛО')               # the body lifts its own whistle
T_WH = WT('04_narr', 'СВИСТНУЛО.') + 0.25         # ...and whistles softly
T_PULL = T_WH + 0.5                               # every shadow turns to the threshold
T_GSL = WT('05_girl', 'ТЯНЕТ')                    # the girl starts sliding
T_VSL = WT('07_vovan', 'ТЯНЕТ!')                  # Vovan starts sliding
T_VSL2 = WT('11_narr', 'ПРОЕХАЛИ')                # ...all the way to the threshold
T_HAND = LT('08_girl') + 1.2                      # Gosha's hand goes to the floodlight
T_REACH = LT(LAST) + 0.6                          # a long dark hand comes out of the door
GS = GIRL_S*0.9


def S(name, d=0.2):
    return LT(name) - d


GY = FEET + 10
GX1 = 2200
VX0, VX1, VX2 = 395, 300, -20
VY = FEET - 40
GIRL_X0, GIRL_X1, GIRL_Y = 165, 140, FEET + 40
RT = (2260, 1790)
CUT_Y = RT[1] - 250
J = (RT[0] + 26 + 8, CUT_Y)
LAMP_HEAD = (RT[0], RT[1] - 510)
DOOR_Y = FLOOR + 14
DOOR = (-430, FLOOR - 860, 480, 860)      # black doorway interior
PX, PS_ = -190, 0.8                       # Palych's body in the doorway
THRESH = (-120, FLOOR + 30)               # where the shadows are pulled to


def on(t):
    """right floodlight: steady (wire twisted in ep. 31), faint hum flicker"""
    return 0.95 + 0.05*math.sin(t*31)


def power(t): return on(t)


def mixang(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))


def pull(t): return smooth((t - T_PULL)/1.0)


def vovan_x(t):
    return lerp(lerp(VX0, VX1, smooth((t - T_VSL)/1.6)), VX2, smooth((t - T_VSL2)/2.2))


def girl_x(t):
    return lerp(GIRL_X0, GIRL_X1, smooth((t - T_GSL)/1.2))


# ---------- Gosha at the right floodlight ----------
def gosha_state(t):
    x, y = GX1, GY
    p = dict(la=(20, 15), ra=(22, 15), look=(-1, -0.05), brow=1.2, pale=0.3, tremble=0.0,
             mouth=max(mouth_env('02_gosha', t), mouth_env('09_gosha', t)))
    if S('02_gosha') < t < LEND('02_gosha') + 0.3:     # «don't be afraid»: open hand
        k = smooth((t - S('02_gosha'))/0.4)
        p['la'] = mixang((20, 15), (95, 15), k); p['brow'] = 0.6
    if t > T_PULL:
        p['brow'] = 1.5; p['pale'] = 0.45; p['tremble'] = t*0.05
        p['lean'] = 0.08*pull(t)
    hk = smooth((t - T_HAND)/0.7)
    if hk > 0:
        tx, ty = LAMP_HEAD[0] + 92, LAMP_HEAD[1] - 2     # the red power toggle
        tgt = ik(1, (tx - x)/KID_S, (ty - y)/KID_S + 270)
        p['ra'] = mixang(p['ra'], tgt, hk)
        p['look'] = (lerp(-1, 0.8, smooth((t - T_HAND)/0.5)), -0.3) if t < S('10_palych') else (-1, -0.05)
        if t > S('09_gosha'): p['look'] = (-0.2, -0.1)
        if t > S('10_palych') + 0.3: p['look'] = (-1, -0.05)
        if t > S('11_narr'): p['look'] = (-1, 0.1); p['brow'] = 1.7
    return x, y, p


# ---------- Vovan with the whistle ----------
def vovan_state(t):
    x = vovan_x(t)
    p = dict(la=(20, 20), ra=(28, 75), look=(-1, 0.0), brow=1.3, pale=0.2, tremble=t*0.03,
             mouth=max(mouth_env('07_vovan', t), mouth_env(LAST, t)))
    if t > T_PULL: p['look'] = (-0.6, 0.6); p['brow'] = 1.5
    if t > S('06_narr'): p['look'] = (-1, 0.1)
    if t > S('07_vovan'):
        p['look'] = (-0.4, 0.9); p['brow'] = 1.7; p['tremble'] = t*0.08
        p['lean'] = 0.2*smooth((t - S('07_vovan'))/0.6)
        p['la'] = (45, 30)
    if t > S('08_girl') + 0.4: p['look'] = (-0.8, 0.0)
    if t > S('11_narr'): p['look'] = (-0.4, 0.9); p['lean'] = 0.24
    if t > S(LAST):      # turns to Gosha, reaches out to him
        k = smooth((t - S(LAST))/0.5)
        p['look'] = (1, -0.1); p['ra'] = mixang((28, 75), (110, 15), k); p['brow'] = 1.8; p['la'] = (25, 20)
    return x, VY, p


# ---------- the girl ----------
def girl_state(t):
    x = girl_x(t)
    p = dict(la=(20, 15), ra=(25, 20), look=(-1, -0.1), brow=1.2, pale=0.4, tremble=0.0,
             mouth=max(mouth_env('05_girl', t), mouth_env('08_girl', t)))
    if t > T_PULL:
        p['look'] = (-0.5, 0.9); p['brow'] = 1.6; p['tremble'] = t*0.08
        p['lean'] = 0.16*smooth((t - T_GSL)/0.6)
        p['la'] = (60, 40)
    if t > S('06_narr') + 0.3: p['look'] = (-1, 0.1)
    if t > S('08_girl'):          # shouts to Gosha, reaching for him
        k = smooth((t - S('08_girl'))/0.4)
        p['look'] = (1, -0.15); p['ra'] = mixang((25, 20), (115, 10), k); p['brow'] = 1.8
    if t > LEND('08_girl') + 0.4: p['look'] = (-0.6, 0.6); p['ra'] = (60, 40)
    if t > S(LAST): p['look'] = (-1, 0.0)
    return x, GIRL_Y, p


# ---------- Palych's body in the doorway ----------
def palych_pose(t):
    up = smooth((t - T_RAISE)/0.6)*(1 - smooth((t - T_WH - 1.4)/0.6))
    ra = mixang((10, 5), (150, 115), up)
    return dict(la=(8, 5), ra=ra, look=(0.6, 0.2), copy=1.0, pale=0.75), up


def draw_palych_dark(ctx, t):
    x, y, s = PX, DOOR_Y, PS_
    pose, up = palych_pose(t)
    ctx.save()
    ctx.rectangle(*DOOR); ctx.clip()
    ctx.push_group()
    hands = draw_person(ctx, 'palych', x, y, s, pose)
    g = ctx.pop_group()
    setc(ctx, (0.02, 0.02, 0.03, 0.9)); ctx.mask(g)
    ctx.restore()
    hx, hy = x, y - 700*s
    e = EMIT['ctx']
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s, hy + 5*s, 12, 9, (0.95, 0.95, 0.9, 1))
        emit_ellipse(ctx, hx + kk*48*s + 3, hy + 8*s, 4, 4, (0.05, 0.05, 0.05, 1))
    talk = max(mouth_env('03_palych', t), mouth_env('10_palych', t))
    smile = max(smooth((t - S('03_palych'))/0.5), 0)
    if e is not None and smile > 0.02 and up < 0.5:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.85*smile))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s + 8*s*talk); e.close_path(); e.fill()
    # the whistle on his chest; lifted to the mouth in his right hand
    if e is not None:
        e.set_matrix(ctx.get_matrix())
        cx_, cy_ = x - 26*s + 30*s, y - 430*s
        mx_, my_ = hx + 10, hy + 70*s
        wx, wy = lerp(cx_, mx_, up), lerp(cy_, my_, up)
        setc(e, (0.75, 0.77, 0.8, 0.55*(0.7 + 0.3*math.sin(t*4))))
        rrect(e, wx - 30*s, wy - 17*s, 60*s, 34*s, 12*s); e.fill()
    return (hx + 10, hy + 70*s)


def whistle_rings(ctx, t, mx, my):
    """soft sound rings from the body's whistle, rolling into the gym"""
    e = EMIT['ctx']
    k = (t - T_WH)/1.6
    if e is None or not (0 < k < 1): return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(4):
        u = (k*1.5 - i*0.22)
        if 0 < u < 1:
            e.set_line_width(6*(1 - u) + 2)
            setc(e, (0.85, 0.88, 0.95, 0.6*(1 - u)))
            r = 40 + 420*u
            e.arc(mx, my, r, -0.8, 0.8); e.stroke()


def dark_reach(ctx, t):
    """the body's long dark arm reaching out of the doorway towards Vovan"""
    k = smooth((t - T_REACH)/1.6)
    if k <= 0.01: return
    s = PS_
    sh = (PX + 112*s, DOOR_Y - 540*s)
    vx = vovan_x(t)
    end = (lerp(sh[0] + 40, vx - 55, k), lerp(sh[1], VY - 485, k))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, (0.075, 0.065, 0.085, 1)); ctx.set_line_width(44)
    mx, my = (sh[0] + end[0])/2, min(sh[1], end[1]) - 90
    ctx.move_to(*sh); ctx.curve_to(mx, my, mx, my, end[0], end[1]); ctx.stroke()
    ellipse(ctx, end[0] + 10, end[1] + 6, 30, 22); ctx.fill()
    ctx.set_line_width(12)
    for i in range(4):   # long fingers curling down towards his shoulder
        a = 0.5 + i*0.32
        ctx.move_to(end[0] + 10, end[1] + 6)
        ctx.curve_to(end[0] + 40*math.cos(a - 0.6), end[1] + 30, end[0] + 70*math.cos(a), end[1] + 40 + 40*math.sin(a), end[0] + 60*math.cos(a), end[1] + 85)
        ctx.stroke()


# ---------- cast shadows, pulled to the threshold ----------
def lean_shadow(ctx, who, pose, a, x, y, sx, lean, reach, t, ph):
    if a <= 0.01: return
    s = GIRL_S if who == 'girl' else KID_S
    k = SH_S*s/KID_S
    floor_strip(ctx, x, y - 4, sx, s, k, 0.6*a)
    p = dict(pose); p['tremble'] = 0.0; p['lean'] = 0.0
    if reach > 0:
        w = 6*math.sin(t*6 + ph)
        p['la'] = mixang(p['la'], (105 + w, 15), reach)
        p['ra'] = mixang(p['ra'], (40 + w, 40), reach)
    ctx.save()
    ctx.transform(cairo.Matrix(1, 0, lean, 1, -lean*FLOOR, 0))   # tops lean left, towards the door
    as_shadow(ctx, who, sx, FLOOR, k, p, 0.8*a)
    ctx.restore()


def tendril(ctx, x, y, k, t, ph, w0=70):
    """the floor part of a shadow, stretched in a dark tongue to the threshold"""
    if k <= 0.01: return
    tx, ty = THRESH
    ex, ey = lerp(x, tx, k), lerp(y, ty, k)
    ctx.save(); ctx.rectangle(-900, FLOOR + 4, 4400, 1500); ctx.clip()
    setc(ctx, (0.035, 0.03, 0.05, 0.62*min(1, k*1.5)))
    n = 24
    top, bot = [], []
    for i in range(n + 1):
        u = i/n
        px = lerp(x, ex, u); py = lerp(y, ey, u) + 14*math.sin(u*7 - t*5 + ph)*u
        w = lerp(w0, 14, u)
        top.append((px, py - w/2)); bot.append((px, py + w/2))
    ctx.move_to(*top[0])
    for q in top[1:]: ctx.line_to(*q)
    for q in reversed(bot): ctx.line_to(*q)
    ctx.close_path(); ctx.fill()
    ctx.restore()


def shadows(ctx, t, gx, gp, vx, vp, girlx, girlp):
    o = on(t)
    a = 0.6*min(1, o)
    k = pull(t)
    lean = 0.45*k
    host = [('vovan', vp, vx, VY, vx - 260 - 120*k, 0.0),
            ('girl', girlp, girlx, GIRL_Y, girlx - 200 - 90*k, 1.3),
            ('gosha', gp, gx, GY, gx - 650 - 200*k, 2.6)]
    for who, p, x, y, sx, ph in host:
        lean_shadow(ctx, who, p, a, x, y, sx, lean, k, t, ph)
    for who, p, x, y, sx, ph in host:
        tendril(ctx, x, y, k, t, ph, 90 if who != 'gosha' else 60)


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
    # power toggle on the back of the lamp
    setc(ctx, hexc('#2b2d31')); rrect(ctx, 70, -20, 44, 40, 6); ctx.fill()
    setc(ctx, hexc('#c0392b')); rrect(ctx, 82, -30, 18, 26, 5); ctx.fill()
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
    lo = (J[0] + 4, J[1] + 8); up = (J[0] - 4, J[1] - 8)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); setc(ctx, hexc('#121214'))
    ctx.move_to(cx, y - 66); ctx.curve_to(cx + 30, y - 120, cx + 10, y - 170, lo[0], lo[1]); ctx.stroke()
    ctx.move_to(up[0], up[1]); ctx.curve_to(cx + 8, CUT_Y - 80, cx + 4, y - 400, cx + 4, y - 440); ctx.line_to(x + 40, y - 450); ctx.stroke()
    setc(ctx, hexc('#e08a3a')); ctx.set_line_width(3)
    for i in range(6):
        ctx.move_to(J[0] - 10, J[1] - 12 + i*28/6); ctx.line_to(J[0] + 10, J[1] - 7 + i*28/6); ctx.stroke()


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    mouth = draw_palych_dark(ctx, t)
    gx, gy, gp = gosha_state(t)
    vx, vy, vp = vovan_state(t)
    girlx, girly, girlp = girl_state(t)
    shadows(ctx, t, gx, gp, vx, vp, girlx, girlp)
    left_tripod(ctx)
    vh = draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    whistle_hand(ctx, vh[1][0] + 4, vh[1][1] - 4, 0.8, cord=True)
    draw_person(ctx, 'girl', girlx, girly, GS, girlp)
    clear_emit(ctx, lambda c: draw_person(c, 'girl', girlx, girly, GS, girlp))
    dark_reach(ctx, t)
    right_tripod_back(ctx, t)
    draw_person(ctx, 'gosha', gx, gy, KID_S, gp)
    clear_emit(ctx, lambda c: draw_person(c, 'gosha', gx, gy, KID_S, gp))
    cable(ctx, t)
    whistle_rings(ctx, t, *mouth)


def lights(ctx, t):
    z = max(ctx.get_matrix().xx, 0.7)
    o = on(t)
    out_ = []
    gx_, gy_ = dev(ctx, RT[0], RT[1] - 40)
    out_.append((gx_, gy_, 0.07, (0.4, 1.0, 0.5), 520*z, 0))
    lx, ly = dev(ctx, LAMP_HEAD[0] - 80, LAMP_HEAD[1] + 10)
    out_.append((lx, ly, 0.8*o, LAMP, 2400*z, 0, math.pi + 0.12, 0.6))
    cx_, cy_ = dev(ctx, 1100, 1100)
    out_.append((cx_, cy_, 0.14*o, LAMP, 1500*z, 0))
    fx_, fy_ = dev(ctx, 2120, 1300)      # spill from the lamp onto Gosha
    out_.append((fx_, fy_, 0.3*o, LAMP, 420*z, 0))
    kk = 0.006 + 0.09*o
    return out_, (AMB[0] + kk, AMB[1] + kk*0.97, AMB[2] + kk*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # the body stops at the threshold; beyond it, light
    k = smooth(t/4.8)
    begin(ctx, zoom=lerp(0.95, 1.12, k), cx=lerp(200, 60, k), cy=lerp(FEET - 560, FEET - 600, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene2(ctx, t):   # Gosha: it won't come into the light
    a = S('02_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=2200, cy=FEET - 470, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene3(ctx, t):   # «I don't need to come in, Gosha»
    a = S('03_palych'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.75, 1.95, k), cx=-250, cy=lerp(1000, 960, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene4(ctx, t):   # he lifts his whistle and blows softly
    a = S('04_narr'); k = smooth((t - a)/(LT('05_girl') - a))
    begin(ctx, zoom=lerp(1.6, 1.05, k), cx=lerp(-240, 40, k), cy=lerp(1000, FEET - 640, k), shake=0.4 + sh(t, T_WH + 0.2, 4, 0.5), t=t)
    world(ctx, t); return lights(ctx, t)


def scene5(ctx, t):   # the girl: my shadow is pulling me!
    a = S('05_girl'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.35, 1.25, k), cx=lerp(180, 90, k), cy=lerp(FEET - 360, FEET - 300, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene6(ctx, t):   # wide: light from the right, every shadow lies to the door
    a = S('06_narr'); k = smooth((t - a)/(LEND('06_narr') - a))
    begin(ctx, zoom=0.52, cx=lerp(1400, 800, k), cy=FEET - 620, shake=0.3, t=t)
    world(ctx, t); return lights(ctx, t)


def scene7(ctx, t):   # Vovan: me too, my feet are sliding
    a = S('07_vovan'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.3, 1.4, k), cx=lerp(380, 300, k), cy=lerp(FEET - 420, FEET - 360, k), shake=0.7, t=t)
    world(ctx, t); return lights(ctx, t)


def scene8(ctx, t):   # the girl: Gosha, switch it off!
    a = S('08_girl'); k = smooth((t - a)/3.8)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=lerp(160, 150, k), cy=FEET - 380, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene9(ctx, t):   # Gosha's hand on the floodlight: if I switch it off...
    a = S('09_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.35, 1.5, k), cx=lerp(2230, 2250, k), cy=lerp(FEET - 470, FEET - 520, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene10(ctx, t):  # «choose, Gosha: the light... or your friends»
    a = S('10_palych'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.8, 2.1, k), cx=-260, cy=lerp(960, 900, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene11(ctx, t):  # Vovan's shoes slide all the way to the threshold
    a = S('11_narr'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.25, 1.1, k), cx=lerp(320, 80, k), cy=lerp(FEET - 230, FEET - 380, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene12(ctx, t):  # «Gosha... decide faster!» — and the dark hand comes out
    a = S(LAST); k = smooth((t - a)/(END - a))
    begin(ctx, zoom=lerp(1.35, 1.5, k), cx=lerp(60, 0, k), cy=lerp(FEET - 520, FEET - 560, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


NAMES = ['01_narr', '02_gosha', '03_palych', '04_narr', '05_girl', '06_narr', '07_vovan', '08_girl', '09_gosha', '10_palych', '11_narr', '12_vovan']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = LEND(LAST) + 2.0


def ST_(i):
    if i == 0: return 0.0
    if NAMES[i] == '05_girl': return T_WH + 0.9      # hold on the door through the whistle
    return S(NAMES[i])


SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 32, 'ВЫБОР'
XF = 0.3
