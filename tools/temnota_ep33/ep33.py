# ================= episode 33 «Вверх» =================
LAST = '12_vovan'
T_TILT = WT('04_narr', 'РЫВКОМ') + 0.1            # Gosha jerks the floodlight up to the ceiling
T_REL = T_TILT + 0.35                             # shadows shrink under the feet, the pull lets go
T_FREE = WT('07_vovan', 'ОТПУСТИЛО!')             # Vovan steps back from the threshold
T_LOOK = WT('09_girl', 'ПОТОЛКЕ?') - 0.3          # everyone looks up
T_EYES = WT('10_narr', 'ГЛАЗА.')                  # eyes open all over the ceiling
T_DROP = WT('12_vovan', 'ОТРЫВАЮТСЯ')             # the shadows start to peel off the ceiling
GS = GIRL_S*0.9


def S(name, d=0.2):
    return LT(name) - d


GY = FEET + 10
GX1 = 2200
VX0, VX1 = -20, 260
VY = FEET - 40
GIRL_X0, GIRL_X1, GIRL_Y = 140, 470, FEET + 40
RT = (2260, 1790)
CUT_Y = RT[1] - 250
J = (RT[0] + 26 + 8, CUT_Y)
LAMP_HEAD = (RT[0], RT[1] - 510)
DOOR_Y = FLOOR + 14
DOOR = (-430, FLOOR - 860, 480, 860)
PX, PS_ = -190, 0.8
THRESH = (-120, FLOOR + 30)


def on(t): return 0.95 + 0.05*math.sin(t*31)
def power(t): return on(t)
def mixang(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))
def tilt(t): return smooth((t - T_TILT)/0.55)
def pull(t): return 1 - smooth((t - T_REL)/0.7)
def look_up(t): return smooth((t - T_LOOK)/0.6)


def vovan_x(t): return lerp(VX0, VX1, smooth((t - T_FREE)/1.3))
def girl_x(t): return lerp(GIRL_X0, GIRL_X1, smooth((t - T_FREE - 0.2)/1.4))


# ---------- Gosha at the right floodlight ----------
def gosha_state(t):
    x, y = GX1, GY
    p = dict(la=(20, 15), ra=(22, 15), look=(-1, -0.05), brow=1.5, pale=0.45, tremble=t*0.05,
             mouth=mouth_env('03_gosha', t))
    tk = tilt(t)
    # right hand on the lamp the whole time; it rides up as the lamp turns to the ceiling
    tx = LAMP_HEAD[0] + lerp(92, 30, tk); ty = LAMP_HEAD[1] + lerp(-2, -70, tk)
    p['ra'] = ik(1, (tx - x)/KID_S, (ty - y)/KID_S + 270)
    if S('03_gosha') < t < T_TILT + 0.6:   # determined, grabs with both hands
        p['brow'] = 0.9; p['look'] = (-1, -0.1)
        k = smooth((t - S('03_gosha'))/0.4)
        p['la'] = mixang((20, 15), ik(-1, (LAMP_HEAD[0] - 90 - x)/KID_S, (LAMP_HEAD[1] + 30 - y)/KID_S + 270), k)
    if t > T_TILT + 0.6: p['look'] = (-1, 0.0); p['brow'] = 1.2; p['tremble'] = 0.0
    if t > T_LOOK:
        u = look_up(t); p['look'] = (lerp(-1, -0.2, u), lerp(0.0, -1.0, u)); p['brow'] = 1.6
    return x, y, p


# ---------- Vovan ----------
def vovan_state(t):
    x = vovan_x(t)
    fr = smooth((t - T_FREE)/0.6)
    p = dict(la=(25, 20), ra=(110, 15), look=(1, -0.1), brow=1.8, pale=0.2, tremble=t*0.08,
             lean=0.24*pull(t), mouth=max(mouth_env('07_vovan', t), mouth_env(LAST, t)))
    if t > T_REL:
        p['ra'] = mixang((110, 15), (28, 75), smooth((t - T_REL)/0.6)); p['look'] = (-0.5, 0.7)
    if t > T_FREE:
        p['look'] = (1, -0.1); p['brow'] = lerp(1.8, 0.8, fr); p['tremble'] = 0.0; p['la'] = (60, 40)
    if t > LEND('07_vovan') + 0.3: p['la'] = (25, 20); p['brow'] = 1.0
    if t > T_LOOK:
        u = look_up(t); p['look'] = (0.2, lerp(-0.1, -1.0, u)); p['brow'] = 1.6
    if t > S(LAST):
        p['brow'] = 1.9; p['tremble'] = t*0.1; p['la'] = (70, 60)
    return x, VY, p


# ---------- the girl ----------
def girl_state(t):
    x = girl_x(t)
    p = dict(la=(60, 40), ra=(60, 40), look=(-0.6, 0.6), brow=1.6, pale=0.4, tremble=t*0.08,
             lean=0.16*pull(t), mouth=max(mouth_env('05_girl', t), mouth_env('09_girl', t)))
    if t > S('05_girl'):
        p['look'] = (-0.3, 0.9); p['brow'] = 1.2; p['tremble'] = 0.0; p['la'] = (25, 20); p['ra'] = (25, 20)
    if t > T_FREE: p['look'] = (1, -0.1)
    if t > T_LOOK:
        u = look_up(t); p['look'] = (lerp(1, 0.3, u), lerp(-0.1, -1.0, u)); p['brow'] = 1.7
        p['ra'] = mixang((25, 20), (160, 20), smooth((t - T_LOOK - 0.3)/0.5))   # points up
    if t > LT('10_narr') + 1.0: p['ra'] = (40, 60)
    return x, GIRL_Y, p


# ---------- Palych's body in the doorway ----------
def draw_palych_dark(ctx, t):
    x, y, s = PX, DOOR_Y, PS_
    look = (0.6, 0.2) if t < T_LOOK else (0.4, -0.8)
    pose = dict(la=(8, 5), ra=(10, 5), look=look, copy=1.0, pale=0.75)
    ctx.save()
    ctx.rectangle(*DOOR); ctx.clip()
    ctx.push_group()
    draw_person(ctx, 'palych', x, y, s, pose)
    g = ctx.pop_group()
    setc(ctx, (0.02, 0.02, 0.03, 0.9)); ctx.mask(g)
    ctx.restore()
    hx, hy = x, y - 700*s
    e = EMIT['ctx']
    ey = 5*s if t < T_LOOK else -4*s
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s, hy + ey, 12, 9, (0.95, 0.95, 0.9, 1))
        emit_ellipse(ctx, hx + kk*48*s + 3, hy + ey + 3, 4, 4, (0.05, 0.05, 0.05, 1))
    talk = max(mouth_env('02_palych', t), mouth_env('11_palych', t))
    hiss = smooth((t - T_REL)/0.3)*(1 - smooth((t - T_REL - 1.2)/0.5))   # loses the smile when the pull breaks
    smile = 1 - hiss
    if e is not None and smile > 0.02:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.85*smile))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s + 8*s*talk); e.close_path(); e.fill()
    if e is not None:   # the whistle on his chest
        e.set_matrix(ctx.get_matrix())
        wx, wy = x - 26*s + 30*s, y - 430*s
        setc(e, (0.75, 0.77, 0.8, 0.55*(0.7 + 0.3*math.sin(t*4))))
        rrect(e, wx - 30*s, wy - 17*s, 60*s, 34*s, 12*s); e.fill()


def dark_reach(ctx, t):
    """the body's long dark arm at Vovan's shoulder; it snaps back into the doorway when the pull breaks"""
    k = 1 - smooth((t - T_REL - 0.1)/0.6)
    if k <= 0.01: return
    s = PS_
    sh = (PX + 112*s, DOOR_Y - 540*s)
    vx = vovan_x(t)
    end = (lerp(sh[0] + 40, vx - 55, k), lerp(sh[1], VY - 485, k))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, (0.075, 0.065, 0.085, 1)); ctx.set_line_width(44)
    mx, my = (sh[0] + end[0])/2, min(sh[1], end[1]) - 90*k
    ctx.move_to(*sh); ctx.curve_to(mx, my, mx, my, end[0], end[1]); ctx.stroke()
    ellipse(ctx, end[0] + 10, end[1] + 6, 30, 22); ctx.fill()
    ctx.set_line_width(12)
    for i in range(4):
        a = 0.5 + i*0.32
        ctx.move_to(end[0] + 10, end[1] + 6)
        ctx.curve_to(end[0] + 40*math.cos(a - 0.6), end[1] + 30, end[0] + 70*math.cos(a), end[1] + 40 + 40*math.sin(a), end[0] + 60*math.cos(a), end[1] + 85)
        ctx.stroke()


# ---------- cast shadows ----------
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
    ctx.transform(cairo.Matrix(1, 0, lean, 1, -lean*FLOOR, 0))
    as_shadow(ctx, who, sx, FLOOR, k, p, 0.8*a)
    ctx.restore()


def tendril(ctx, x, y, k, t, ph, w0=70):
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
    tk = smooth((t - T_TILT)/0.7)
    a = 0.6*(1 - tk)
    k = pull(t)
    host = [('vovan', vp, vx, VY, vx - 380, 0.0),
            ('girl', girlp, girlx, GIRL_Y, girlx - 290, 1.3),
            ('gosha', gp, gx, GY, gx - 850, 2.6)]
    for who, p, x, y, sx, ph in host:
        lean_shadow(ctx, who, p, a, x, y, sx, 0.45*k, k, t, ph)
    for who, p, x, y, sx, ph in host:
        tendril(ctx, x, y, k, t, ph, 90 if who != 'gosha' else 60)
    # light from above: each shadow shrinks to a small pool right under the feet
    for who, p, x, y, sx, ph in host:
        if tk > 0.01:
            setc(ctx, (0.03, 0.025, 0.04, 0.6*tk))
            ellipse(ctx, x, y + 6, lerp(160, 85, tk), lerp(30, 20, tk)); ctx.fill()


# ---------- the shadows on the ceiling ----------
_R = np.random.default_rng(33)
CEIL = []
for i in range(26):
    cx_ = -350 + i*118 + _R.uniform(-40, 40)
    cy_ = GTOP - 90 - (i % 3)*260 - _R.uniform(0, 90)
    CEIL.append((cx_, cy_, _R.uniform(0.75, 1.1), _R.uniform(-0.5, 0.5), _R.uniform(0, 0.9)))
DROPPERS = (4, 9, 13, 18, 22)


def ceiling_shadows(ctx, t):
    e = EMIT['ctx']
    lit = smooth((t - T_TILT - 0.2)/0.8)
    eyes_k = [smooth((t - T_EYES - d*0.9)/0.25) for (_, _, _, _, d) in CEIL]
    for i, (x, y, s, ang, d) in enumerate(CEIL):
        dy = 0.0; stretch = 0.0
        if i in DROPPERS:
            u = smooth((t - T_DROP - 0.25*DROPPERS.index(i))/1.6)
            dy = 520*u; stretch = u
        ctx.save(); ctx.translate(x, y + dy); ctx.rotate(ang); ctx.scale(s, s)
        setc(ctx, (0.03, 0.025, 0.04, 0.5 + 0.4*lit))
        # a flat shadow-person lying on the ceiling, head down
        ellipse(ctx, 0, 0, 44, 50); ctx.fill()
        ellipse(ctx, 0, -130, 52, 105); ctx.fill()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(26)
        for sd in (-1, 1):
            ctx.move_to(sd*40, -170); ctx.curve_to(sd*110, -120, sd*120, -40, sd*95, 30 + 20*math.sin(t*2 + i)); ctx.stroke()
            ctx.move_to(sd*22, -220); ctx.line_to(sd*40, -330); ctx.stroke()
        ctx.restore()
        if stretch > 0.01:   # a dark strand still holding it to the ceiling
            setc(ctx, (0.03, 0.025, 0.04, 0.85))
            ctx.move_to(x - 30*s, y - 200*s); ctx.line_to(x + 30*s, y - 200*s)
            ctx.line_to(x + 8, y + dy - 120*s); ctx.line_to(x - 8, y + dy - 120*s); ctx.close_path(); ctx.fill()
        ek = eyes_k[i]
        if ek > 0.02:
            c, sn = math.cos(ang), math.sin(ang)
            for kk in (-1, 1):
                ox, oy = kk*17*s, 10*s
                ex, ey = x + ox*c - oy*sn, y + dy + ox*sn + oy*c
                emit_ellipse(ctx, ex, ey, 9*s, 7*s*ek, (0.95, 0.95, 0.9, 0.95))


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


def lamp_geom(t):
    """the lamp head: rotation and how much of its glass we see (it faces up at the end)"""
    tk = tilt(t)
    return lerp(0.15, -0.05, tk), lerp(1.0, 0.32, tk)


def right_tripod_back(ctx, t):
    x, y = RT
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    o = on(t)
    rot, face = lamp_geom(t)
    ctx.save(); ctx.translate(*LAMP_HEAD); ctx.rotate(rot)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    ctx.save(); ctx.translate(0, -70*(1 - face)); ctx.scale(1, face)
    setc(ctx, hexc('#55585c')); rrect(ctx, -82, -54, 164, 108, 8); ctx.fill()
    ctx.restore()
    setc(ctx, hexc('#2b2d31')); rrect(ctx, 70, -20, 44, 40, 6); ctx.fill()
    setc(ctx, hexc('#c0392b')); rrect(ctx, 82, -30, 18, 26, 5); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if e is not None and o > 0.02:
        e.set_matrix(ctx.get_matrix()); e.save(); e.translate(*LAMP_HEAD); e.rotate(rot)
        e.translate(0, -70*(1 - face)); e.scale(1, face)
        setc(e, (1, 0.98, 0.92, 0.95*min(1, o))); rrect(e, -82, -54, 164, 108, 8); e.fill(); e.restore()
        tk = tilt(t)
        if tk > 0.05:   # a faint visible beam going straight up
            e.save(); e.set_matrix(ctx.get_matrix())
            g = cairo.LinearGradient(0, LAMP_HEAD[1] - 60, 0, GTOP - 300)
            g.add_color_stop_rgba(0, 1, 0.97, 0.88, 0.22*tk); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0.0)
            e.set_source(g)
            hx = LAMP_HEAD[0]
            e.move_to(hx - 85, LAMP_HEAD[1] - 60); e.line_to(hx + 85, LAMP_HEAD[1] - 60)
            e.line_to(hx + 520, GTOP - 300); e.line_to(hx - 520, GTOP - 300); e.close_path(); e.fill(); e.restore()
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
    setc(ctx, hexc('#a4713f')); ctx.rectangle(-900, FLOOR, 4400, 3200); ctx.fill()
    draw_gym(ctx); draw_truss(ctx); draw_switch(ctx, 0.0)
    ceiling_shadows(ctx, t)
    draw_palych_dark(ctx, t)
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


def lights(ctx, t):
    z = max(ctx.get_matrix().xx, 0.5)
    o = on(t); tk = tilt(t)
    out_ = []
    gx_, gy_ = dev(ctx, RT[0], RT[1] - 40)
    out_.append((gx_, gy_, 0.07, (0.4, 1.0, 0.5), 520*z, 0))
    lx, ly = dev(ctx, LAMP_HEAD[0] - lerp(80, 0, tk), LAMP_HEAD[1] + lerp(10, -60, tk))
    ang = lerp(math.pi + 0.12, 1.5*math.pi + 0.08, tk)
    out_.append((lx, ly, 0.8*o, LAMP, 2400*z, 0, ang, lerp(0.6, 0.75, tk)))
    cx_, cy_ = dev(ctx, 1100, 1100)
    out_.append((cx_, cy_, lerp(0.14, 0.2, tk)*o, LAMP, 1500*z, 0))
    fx_, fy_ = dev(ctx, 2120, 1300)
    out_.append((fx_, fy_, 0.3*o, LAMP, 420*z, 0))
    if tk > 0.01:   # the lit ceiling bounces soft light down over the whole gym
        for bx in (2100, 1000, 0):
            px, py = dev(ctx, bx, GTOP - 250)
            out_.append((px, py, 0.38*tk*o*(1.0 if bx == 2100 else 0.6), LAMP, 1500*z, 0))
    kk = 0.006 + 0.09*o + 0.025*tk
    return out_, (AMB[0] + kk, AMB[1] + kk*0.97, AMB[2] + kk*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # cold open: their own shadows drag them to the dark door
    k = smooth(t/5.5)
    begin(ctx, zoom=lerp(1.2, 1.0, k), cx=lerp(80, 250, k), cy=lerp(FEET - 480, FEET - 560, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene2(ctx, t):   # «so, Gosha? the light... or your friends?»
    a = S('02_palych'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.75, 1.95, k), cx=-250, cy=lerp(1000, 960, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene3(ctx, t):   # Gosha: neither!
    a = S('03_gosha'); k = smooth((t - a)/2.2)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=2210, cy=FEET - 480, shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene4(ctx, t):   # he jerks the floodlight up, into the ceiling
    a = S('04_narr'); k = smooth((t - a)/(LT('05_girl') - a))
    begin(ctx, zoom=lerp(1.2, 0.8, k), cx=lerp(2180, 1900, k), cy=lerp(FEET - 560, FEET - 900, k), shake=0.4 + sh(t, T_TILT + 0.3, 7, 0.5), t=t)
    world(ctx, t); return lights(ctx, t)


def scene5(ctx, t):   # the girl: the shadows got short!
    a = S('05_girl'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.2, 1.1, k), cx=lerp(120, 180, k), cy=lerp(FEET - 330, FEET - 380, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene6(ctx, t):   # wide: light from above, the shadows hid under their feet
    a = S('06_narr'); k = smooth((t - a)/(LEND('06_narr') - a + 0.5))
    begin(ctx, zoom=lerp(0.47, 0.45, k), cx=lerp(1080, 1120, k), cy=1380, shake=0.3, t=t)
    world(ctx, t); return lights(ctx, t)


def scene7(ctx, t):   # Vovan: it let go! my legs are mine again
    a = S('07_vovan'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.35, 1.25, k), cx=lerp(60, 280, k), cy=lerp(FEET - 420, FEET - 450, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene8(ctx, t):   # the question to the viewer
    a = S('08_narr'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.0, 1.08, k), cx=lerp(330, 360, k), cy=FEET - 600, shake=0.3, t=t)
    world(ctx, t); return lights(ctx, t)


def scene9(ctx, t):   # the girl looks up: what is that on the ceiling?
    a = S('09_girl'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.25, 1.15, k), cx=lerp(330, 380, k), cy=lerp(FEET - 450, FEET - 560, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene10(ctx, t):  # the camera tilts up: eyes all over the ceiling
    a = S('10_narr'); k = smooth((t - a)/(LEND('10_narr') - a))
    begin(ctx, zoom=lerp(0.6, 0.7, k), cx=lerp(1100, 1000, k), cy=lerp(300, -700, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene11(ctx, t):  # «thank you, Gosha. now they can see where to jump»
    a = S('11_palych'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.75, 1.95, k), cx=-250, cy=lerp(1000, 960, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene12(ctx, t):  # Vovan: they're peeling off the ceiling!
    a = S(LAST); k = smooth((t - a)/(END - a))
    begin(ctx, zoom=lerp(0.62, 0.66, k), cx=lerp(950, 900, k), cy=lerp(200, 300, k), shake=0.6 + sh(t, T_DROP + 0.4, 5, 0.6), t=t)
    world(ctx, t); return lights(ctx, t)


NAMES = ['01_narr', '02_palych', '03_gosha', '04_narr', '05_girl', '06_narr', '07_vovan', '08_narr', '09_girl', '10_narr', '11_palych', '12_vovan']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = LEND(LAST) + 1.8


def ST_(i):
    if i == 0: return 0.0
    return S(NAMES[i])


SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.4
EP, EPNAME = 33, 'ВВЕРХ'
XF = 0.3
