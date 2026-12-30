# ================= episode 31 «Позвал» =================
LAST = '12_palych'
T_WH = WT('04_narr', 'СВИСТНУЛ')                 # Vovan blows the whistle
T_TW = WT('04_narr', 'СКРУТИЛ')                  # Gosha twists the wire again
T_ON = WT('04_narr', 'ВСПЫХНУЛ.') + 0.15         # floodlight flares up
T_EYES = WT('07_narr', 'ГЛАЗА')                  # the girl opens her (normal) eyes
T_CR = WT('07_narr', 'ПОЛЗЛА')                   # her shadow crawls back home
T_RISE = WT('07_narr', 'ПОЛЗЛА') + 1.15                   # she gets up
T_ANS = WT('11_narr', 'СВИСТНУЛ')                # whistle answers from the corridor
T_COME = LT('12_palych') - 0.2                   # the body comes out of the dark
PSC = 0.88
GS = GIRL_S*0.9


def S(name, d=0.2):
    return LT(name) - d


GY = FEET + 10
GX1 = 2200
VX = 395
VY = FEET - 40
GIRL_X, GIRL_Y = 165, FEET + 40
RT = (2260, 1790)
CUT_Y = RT[1] - 250
J = (RT[0] + 26 + 8, CUT_Y)
LAMP_HEAD = (RT[0], RT[1] - 510)
DOOR_Y = FLOOR + 14
DOOR = (-430, FLOOR - 860, 480, 860)      # black doorway interior


def on(t):
    """right floodlight: dead until Gosha twists the wire, then steady"""
    if t < T_ON: return 0.0
    if t < T_ON + 0.35:   # catches with a couple of stutters
        r = random.Random(int(t*20)).random()
        return 0.0 if r > 0.6 else 1.0
    return 0.95 + 0.05*math.sin(t*31)


def power(t): return on(t)


def sparking(t):
    if S('03_gosha') < t < T_TW - 0.3:
        return random.Random(int(t*15) + 5).random() > 0.7
    if T_TW - 0.3 < t < T_ON + 0.3:
        return random.Random(int(t*15) + 5).random() > 0.3
    return False


def mixang(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))


def hand_targets():
    return (J[0] - 10, J[1] - 12), (J[0] + 8, J[1] + 12)


# ---------- Gosha at the right floodlight ----------
def gosha_state(t):
    x, y = GX1, GY
    p = dict(look=(-1, -0.05), brow=1.3, pale=0.45, tremble=t*0.06,
             mouth=max(mouth_env('03_gosha', t), mouth_env('05_gosha', t), mouth_env('09_gosha', t)))
    L, R = hand_targets()
    held = (ik(-1, (L[0] - x)/KID_S, (L[1] - y)/KID_S + 270), ik(1, (R[0] - x)/KID_S, (R[1] - y)/KID_S + 270))
    p['la'], p['ra'] = held
    if T_TW - 0.3 < t < T_ON + 0.4:
        p['tremble'] = t*0.4; p['brow'] = 1.5; p['lid'] = 0.4
    rel = smooth((t - S('05_gosha') - 0.3)/0.5)          # lets go: it holds by itself
    if rel > 0:
        cheer = ((150, 30), (150, 30))
        p['la'] = mixang(held[0], cheer[0], rel); p['ra'] = mixang(held[1], cheer[1], rel)
        p['brow'] = lerp(1.3, -0.2, rel); p['pale'] = 0.2; p['tremble'] = 0.0
    down = smooth((t - LEND('05_gosha') - 0.2)/0.6)
    if down > 0:
        p['la'] = mixang(p['la'], (20, 15), down); p['ra'] = mixang(p['ra'], (22, 15), down)
        p['brow'] = lerp(p['brow'], 0.8, down)
    if t > S('09_gosha'): p['brow'] = 1.0; p['la'] = (40, 60); p['ra'] = (40, 60)     # shrugs: how?
    if t > S('11_narr') + 0.3: p['brow'] = 1.4; p['look'] = (-1, 0.0); p['pale'] = 0.4; p['la'] = (20, 15); p['ra'] = (22, 15); p['tremble'] = t*0.05
    return x, y, p


# ---------- Vovan with the whistle ----------
LIPS = ik(1, 46, -352)


def vovan_state(t):
    x = VX
    p = dict(la=(20, 20), ra=LIPS, look=(-1, 0.0), brow=1.4, pale=0.2, tremble=t*0.06,
             mouth=mouth_env('06_vovan', t))
    lips = t < T_WH + 1.0
    if not lips:
        k = smooth((t - T_WH - 1.0)/0.5)
        p['ra'] = mixang(LIPS, (28, 75), k); p['tremble'] = 0.0
    if t > T_ON: p['brow'] = 1.0; p['look'] = (-0.3, 0.2)
    if t > S('06_vovan'): p['look'] = (-0.7, 0.8); p['brow'] = 1.2; p['la'] = (35, 25)
    if t > T_RISE: p['look'] = (-1, 0.25); p['brow'] = 0.9; p['la'] = (20, 20)
    if t > S('09_gosha') - 0.1 and t < S('10_girl'): p['look'] = (1, 0.0)
    if t > S('11_narr') + 0.3: p['look'] = (-1, -0.1); p['brow'] = 1.5; p['pale'] = 0.25; p['tremble'] = t*0.05
    return x, VY, p, lips


# ---------- the girl ----------
def copy_alpha(t):
    """the dark copy fades as the thing leaves her"""
    return 1 - smooth((t - T_WH - 0.15)/0.35)


def draw_copy(ctx, t, vx):
    a = copy_alpha(t)
    if a <= 0.01: return
    x, y, s = GIRL_X, GIRL_Y, GS
    pose = dict(la=(25, 20), ra=(60, 20), look=(1, 0.0), brow=0.0, pale=0.6)
    sh = (x + 112*s, y - 540*s)
    tgt = (vx - 112*KID_S + 10, VY - 540*KID_S + 10)        # Vovan's left shoulder
    ctx.push_group()
    draw_person(ctx, 'girl', x, y, s, pose)
    # far too long arm, reaching up to his shoulder
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, CHARS['girl']['jacket']); ctx.set_line_width(60*s)
    mx, my = (sh[0] + tgt[0])/2, min(sh[1], tgt[1]) - 70
    ctx.move_to(*sh); ctx.curve_to(mx, my, mx, my, tgt[0], tgt[1]); ctx.stroke()
    setc(ctx, SKIN_PALE); ellipse(ctx, tgt[0], tgt[1], 26, 20); ctx.fill()
    for i in range(4):
        rrect(ctx, tgt[0] - 26 + i*14, tgt[1] - 4, 10, 34, 5); ctx.fill()
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(0.4*a)
    setc(ctx, (0.04, 0.035, 0.06, 0.72*a)); ctx.mask(g)
    hx, hy = x, y - 700*s
    m = mouth_env('02_girl', t)
    if t < T_WH + 0.12:
        for kk in (-1, 1):
            emit_ellipse(ctx, hx + kk*48*s, hy + 5*s, 11, 8, (0.95, 0.95, 0.9, 1))
            emit_ellipse(ctx, hx + kk*48*s + 4, hy + 8*s, 4, 4, (0.05, 0.05, 0.05, 1))
        e = EMIT['ctx']
        if e is not None:
            e.set_matrix(ctx.get_matrix()); w = 74*s; my2 = hy + 72*s
            setc(e, (0.9, 0.88, 0.8, 0.85))
            for i in range(-3, 4):
                e.move_to(hx + i*w/4.5 - 5*s, my2); e.line_to(hx + i*w/4.5 + 5*s, my2); e.line_to(hx + i*w/4.5, my2 + 10*s + 8*s*m); e.close_path(); e.fill()
    # the thing leaves her: eyes streak away into the dark doorway
    k = (t - T_WH - 0.12)/0.75
    if 0 < k < 1:
        u = ease_in(k)
        ex, ey = lerp(hx, -200, u), lerp(hy, FLOOR - 520, u) - 120*math.sin(math.pi*k)
        sc = lerp(1, 0.5, u)
        for j in range(5):   # little trail
            ta = (1 - j/5)*(1 - smooth((k - 0.8)/0.2))
            jx = ex + j*18*(1 if hx > -200 else -1)
            for kk in (-1, 1):
                emit_ellipse(ctx, jx + kk*26*sc, ey, 10*sc, 6*sc, (0.95, 0.95, 0.9, 0.9*ta if j == 0 else 0.25*ta))


def girl_pose(t):
    lid = 1.85*(1 - smooth((t - T_EYES)/0.4))
    p = dict(la=(14, 8), ra=(14, 8), look=(1, -0.2), brow=1.0, pale=0.5, lid=lid,
             mouth=max(mouth_env('08_girl', t), mouth_env('10_girl', t)))
    if t > T_EYES + 0.4: p['look'] = (0.6, -0.5)
    if t > T_RISE + 1.0:
        p['look'] = (1, -0.1); p['la'] = (20, 15); p['ra'] = (25, 20); p['pale'] = 0.4
    if t > S('09_gosha') - 0.1 and t < S('10_girl'): p['look'] = (1, -0.05)
    if t > S('11_narr') + 0.3: p['look'] = (-1, -0.1); p['brow'] = 1.5; p['tremble'] = t*0.05; p['ra'] = (50, 70)
    return p


def rise_k(t): return smooth((t - T_RISE)/0.9)


def draw_girl_real(ctx, t):
    a = 1 - copy_alpha(t)
    if a <= 0.01: return
    r = rise_k(t)
    ctx.push_group()
    ctx.save(); ctx.translate(GIRL_X, GIRL_Y - 78*(1 - r)); ctx.rotate(-math.pi/2*(1 - r))
    draw_person(ctx, 'girl', 0, 0, GS, girl_pose(t))
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


# ---------- her shadow comes home ----------
SL = 560


def shadow_state(t):
    c = smooth((t - T_CR)/1.2)
    hx = lerp(230, GIRL_X - 0.9*SL, c)
    hy = lerp(FEET + 40, GIRL_Y + 40, c)
    a = lerp(2*math.pi, 3*math.pi, c)
    eyes = 0.5*(1 - smooth((t - T_CR - 0.9)/0.4))
    alpha = 0.85*min(1, on(t))*(1 - rise_k(t))
    return hx, hy, a, eyes, alpha


def girl_floor_shadow(ctx, t):
    hx, hy, a, eyes, alpha = shadow_state(t)
    if t < T_CR: a += math.sin(t*5)*0.04
    if alpha > 0.01:
        w = 1.15
        fx = hx - 0.9*SL*math.cos(a); fy = hy - 0.9*SL*math.sin(a)*0.45
        ctx.save()
        ctx.rectangle(-3000, FLOOR + 2, 9000, 4000); ctx.clip()
        ctx.translate(fx, fy); ctx.scale(1, 0.45); ctx.rotate(a)
        setc(ctx, (0.03, 0.02, 0.03, alpha))
        L = SL
        for o in (-38, 38):
            rrect(ctx, 0, o*w - 24*w, L*0.46, 48*w, 24*w); ctx.fill()
        rrect(ctx, L*0.42, -95*w, L*0.38, 190*w, 30*w); ctx.fill()
        for o in (-118, 118):
            rrect(ctx, L*0.48, o*w - 22*w, L*0.30, 44*w, 22*w); ctx.fill()
        rrect(ctx, L*0.78, -22*w, L*0.06, 44*w, 10); ctx.fill()
        ellipse(ctx, L*0.9, 0, 70*w, 85*w); ctx.fill()
        for o in (-1, 1):
            ellipse(ctx, L*0.95, o*112*w, 34*w, 40*w); ctx.fill()
        ctx.restore()
    if eyes > 0.01:
        for k in (-1, 1):
            emit_ellipse(ctx, hx + 6*math.cos(a), hy + k*15, 7, 5, (1, 1, 0.95, eyes))


# ---------- Palych's body coming up the dark corridor ----------
def draw_palych_dark(ctx, t):
    if t < T_ANS - 0.1: return
    k = smooth((t - T_COME)/(LEND(LAST) + 0.8 - T_COME))
    s = lerp(0.42, 0.8, k)
    x = lerp(-150, -190, k)
    y = lerp(FLOOR - 120, DOOR_Y, k)
    ctx.save()
    ctx.rectangle(*DOOR); ctx.clip()
    pose = dict(la=(8, 5), ra=(10, 5), look=(0.6, 0.2), copy=1.0, pale=0.75)
    ctx.push_group()
    draw_person(ctx, 'palych', x, y, s, pose)
    g = ctx.pop_group()
    setc(ctx, (0.02, 0.02, 0.03, 0.9)); ctx.mask(g)
    ctx.restore()
    hx, hy = x, y - 700*s
    eo = smooth((t - T_ANS - 0.2)/0.6)
    smile = smooth((t - LT(LAST) - 0.6)/0.6)
    if eo > 0.01:
        for kk in (-1, 1):
            emit_ellipse(ctx, hx + kk*max(48*s, 26), hy + 5*s, 12, 9, (0.95, 0.95, 0.9, eo))
            emit_ellipse(ctx, hx + kk*max(48*s, 26) + 3, hy + 8*s, 4, 4, (0.05, 0.05, 0.05, eo))
    e = EMIT['ctx']
    if e is not None and smile > 0.02:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        m = mouth_env(LAST, t)
        setc(e, (0.9, 0.88, 0.8, 0.85*smile))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s + 8*s*m); e.close_path(); e.fill()
    # faint glint of the whistle on his chest
    if e is not None and eo > 0.01:
        e.set_matrix(ctx.get_matrix())
        setc(e, (0.75, 0.77, 0.8, 0.5*eo*(0.7 + 0.3*math.sin(t*4))))
        rrect(e, x - 26*s, y - (270 + 160)*s, 60*s, 34*s, 12*s); e.fill()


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
    gap = 6*(1 - smooth((t - T_TW)/(T_ON - T_TW)))
    lo = (J[0] + 4, J[1] + 8 + gap); up = (J[0] - 4, J[1] - 8 - gap)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); setc(ctx, hexc('#121214'))
    ctx.move_to(cx, y - 66); ctx.curve_to(cx + 30, y - 120, cx + 10, y - 170, lo[0], lo[1]); ctx.stroke()
    ctx.move_to(up[0], up[1]); ctx.curve_to(cx + 8, CUT_Y - 80, cx + 4, y - 400, cx + 4, y - 440); ctx.line_to(x + 40, y - 450); ctx.stroke()
    setc(ctx, hexc('#e08a3a')); ctx.set_line_width(3)
    n = 3 if t < T_TW else 6
    for i in range(n):
        ctx.move_to(J[0] - 10, J[1] - 12 + i*28/n); ctx.line_to(J[0] + 10, J[1] - 7 + i*28/n); ctx.stroke()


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


def whistle_blast(ctx, t, mx, my):
    """sound rings from the whistle at his lips"""
    e = EMIT['ctx']
    k = (t - T_WH)/1.0
    if e is None or not (0 < k < 1): return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3):
        u = (k*1.6 - i*0.25)
        if 0 < u < 1:
            e.set_line_width(7*(1 - u) + 2)
            setc(e, (0.95, 0.97, 1.0, 0.8*(1 - u)))
            r = 40 + 260*u
            e.arc(mx, my, r, -0.7, 0.7); e.stroke()
            e.arc(mx, my, r*0.9, math.pi - 0.6, math.pi + 0.6); e.stroke()


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def shadows(ctx, t, gx, gp, vx, vp):
    o = on(t)
    if o < 0.05: return
    a = 0.6*min(1, o)
    host_shadow(ctx, 'vovan', dict(vp), a, vx, VY, vx - 260)
    host_shadow(ctx, 'gosha', dict(gp), a, gx, GY, gx - 650)
    r = rise_k(t)
    if r > 0.05:
        host_shadow(ctx, 'girl', girl_pose(t), a*r, GIRL_X, GIRL_Y, GIRL_X - 200)


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    draw_palych_dark(ctx, t)
    gx, gy, gp = gosha_state(t)
    vx, vy, vp, lips = vovan_state(t)
    shadows(ctx, t, gx, gp, vx, vp)
    girl_floor_shadow(ctx, t)
    left_tripod(ctx)
    draw_girl_real(ctx, t)
    vh = draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    if lips: front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
    whistle_hand(ctx, vh[1][0] + 4, vh[1][1] - 4, 0.8, cord=not lips)
    whistle_blast(ctx, t, vh[1][0] - 20, vh[1][1] - 10)
    draw_copy(ctx, t, vx)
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
    cold = 0.11*(1 - min(1, o))
    bx, by = dev(ctx, 500, 1250)
    out_.append((bx, by, cold, COLD, 1100*z, 0))
    kk = 0.006 + 0.09*o
    return out_, (AMB[0] + kk, AMB[1] + kk*0.97, AMB[2] + kk*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # darkness: a cold hand on Vovan's shoulder
    k = smooth(t/5.0)
    begin(ctx, zoom=lerp(1.05, 1.4, k), cx=lerp(330, 280, k), cy=lerp(FEET - 520, FEET - 470, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene2(ctx, t):   # the copy whispers: don't blow it
    a = S('02_girl'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.7, 1.95, k), cx=230, cy=lerp(FEET - 400, FEET - 420, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene3(ctx, t):   # Gosha in the dark: blow it!
    a = S('03_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=2240, cy=FEET - 460, shake=1.0 + 3*spark_level(t), t=t)
    world(ctx, t); return lights(ctx, t)


def scene4(ctx, t):   # the whistle; the thing leaves her
    a = S('04_narr'); k = smooth((t - a)/2.5)
    begin(ctx, zoom=lerp(1.35, 1.2, k), cx=lerp(320, 200, k), cy=FEET - 470, shake=0.5 + sh(t, T_WH + 0.3, 8, 0.6), t=t)
    world(ctx, t); return lights(ctx, t)


def scene4b(ctx, t):  # Gosha twists the wire, light!
    a = WT('04_narr', 'ГОША') - 0.25; k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.6, 1.25, k), cx=lerp(2260, 2050, k), cy=lerp(FEET - 460, FEET - 520, k), shake=1.0 + 3*spark_level(t) + sh(t, T_ON, 6, 0.4), t=t)
    world(ctx, t); return lights(ctx, t)


def scene5(ctx, t):   # Gosha: it holds!
    a = S('05_gosha'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.5, 1.35, k), cx=2180, cy=FEET - 470, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene6(ctx, t):   # Vovan: look! she's here!
    a = S('06_vovan'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.35, 1.15, k), cx=lerp(320, 180, k), cy=lerp(FEET - 450, FEET - 330, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene7(ctx, t):   # the girl on the floor, her shadow crawls home, she gets up
    a = S('07_narr'); k = smooth((t - a)/(LEND('07_narr') - a))
    begin(ctx, zoom=lerp(1.5, 1.25, k), cx=lerp(-60, 60, k), cy=lerp(FEET - 120, FEET - 260, k), shake=0.35, t=t)
    world(ctx, t); return lights(ctx, t)


def scene8(ctx, t):   # the girl: it went away, the whistle called it
    a = S('08_girl'); k = smooth((t - a)/3.8)
    begin(ctx, zoom=lerp(1.5, 1.7, k), cx=lerp(240, 210, k), cy=FEET - 380, shake=0.35, t=t)
    world(ctx, t); return lights(ctx, t)


def scene9(ctx, t):   # Gosha: how? it got used to the whistle!
    a = S('09_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=2200, cy=FEET - 470, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene10(ctx, t):  # the girl: it doesn't scare it, it calls it
    a = S('10_girl'); k = smooth((t - a)/4.6)
    begin(ctx, zoom=lerp(1.3, 1.45, k), cx=lerp(290, 260, k), cy=FEET - 420, shake=0.35, t=t)
    world(ctx, t); return lights(ctx, t)


def scene11(ctx, t):  # a whistle answers from the dark corridor
    a = S('11_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.0, 1.12, k), cx=lerp(60, -20, k), cy=lerp(FEET - 560, FEET - 600, k), shake=0.5 + sh(t, T_ANS + 0.2, 4, 0.4), t=t)
    world(ctx, t); return lights(ctx, t)


def scene12(ctx, t):  # «coming, kids»
    a = S(LAST); k = smooth((t - a)/(END - a))
    begin(ctx, zoom=lerp(1.6, 1.9, k), cx=lerp(-310, -245, k), cy=lerp(980, 930, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


NAMES = ['01_narr', '02_girl', '03_gosha', '04_narr', None, '05_gosha', '06_vovan', '07_narr', '08_girl', '09_gosha', '10_girl', '11_narr', '12_palych']
FNS = [scene1, scene2, scene3, scene4, scene4b, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = LEND(LAST) + 1.6


def ST_(i):
    if i == 0: return 0.0
    if NAMES[i] is None: return WT('04_narr', 'ГОША') - 0.25
    return S(NAMES[i])


SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 31, 'ПОЗВАЛ'
