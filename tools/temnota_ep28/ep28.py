# ================= episode 28 «Провод» =================
LAST = '12_narr'
T_RAISE = WT('05_narr', 'ПОВЁЛ') - 0.2          # Vovan lifts the dim beam further right
T_WALK = WT('05_narr', 'ПОВЁЛ') + 0.3            # Gosha starts walking in the light
T_ARRIVE = WT('07_narr', 'ДОБЕЖАЛ') + 0.9        # Gosha reaches the second floodlight
T_LID = WT('07_narr', 'ОТКРЫЛ')                   # opens the battery lid
T_CLOSE = LT('11_palych') - 0.5                   # the body slides up close behind Gosha in the dark
T_OUT = WT('12_narr', 'ПОГАСЛО.')                  # the last bar dies, the beam goes out
PSC = 0.88


def S(name, d=0.2):
    if name == '13_final': return LEND(LAST) + 0.15
    return LT(name) - d


def walk(t): return smooth((t - T_WALK)/(T_ARRIVE - T_WALK))
def raise_(t): return smooth((t - T_RAISE)/(T_ARRIVE - 0.6 - T_RAISE))
def out(t): return smooth((t - T_OUT)/0.35)


def power(t):
    """dim yellow lamp on its last bar; flickers, dies at T_OUT"""
    p = 0.55
    dip = max(0.0, math.sin(t*1.7)*math.sin(t*13.0) - 0.6)
    p *= 1 - 0.9*dip
    if t > LT('11_palych') - 0.3:
        p *= 0.6 + 0.4*abs(math.sin(t*23))*(1 if int(t*5) % 3 else 0.3)
    if T_OUT - 0.6 < t < T_OUT:
        p *= 0.3 + 0.7*(int(t*14) % 2)
    return p*(1 - out(t))


def lamp_col(t): return (1.0, 0.78, 0.42)


GX0, GX1, GY = 660, 2100, FEET + 10
GIRLX = 1180
LAMP_L = (290, 1790 - 510)
VX, VY = 420, FEET - 40
BX1, BY = 1900, FEET - 50
RT = (2260, 1790)          # the second floodlight
YAW_R = 1.2


def reach(t): return lerp(1760, 2420, raise_(t))      # where the beam fades out on the floor
def ang(t): return lerp(0.13, -0.01, raise_(t))


def body_x(t):
    x = max(BX1, reach(t) + 230)
    if t > T_CLOSE: x = lerp(x, 2430, smooth((t - T_CLOSE)/1.6))
    return x


def gosha_x(t): return lerp(GX0, GX1, walk(t))


def gosha_state(t):
    x, y = gosha_x(t), GY
    p = dict(la=(24, 20), ra=(28, 30), look=(1, -0.1), brow=1.0, pale=0.3,
             mouth=max(mouth_env('02_gosha', t), mouth_env('08_gosha', t)))
    if t < S('02_gosha'): p['look'] = (1, 0.0)
    if S('02_gosha') < t < S('03_girl'):
        p['ra'] = (130, 10); p['look'] = (1, -0.2)       # points at the dark second floodlight
    if S('03_girl') < t < T_WALK: p['look'] = (-1, -0.1)
    w = walk(t)
    if 0 < w < 1:
        p['run'] = (t - T_WALK)*7.0; p['la'] = (20 + 15*math.sin(t*7), 15); p['ra'] = (20 - 15*math.sin(t*7), 15)
        p['look'] = (1, 0.0); p['tremble'] = t*0.05
    if t > T_ARRIVE:
        k = smooth((t - T_ARRIVE)/0.5)
        p['lean'] = -0.28*k
        p['ra'] = (lerp(28, 10, k), lerp(30, 5, k)); p['la'] = (lerp(24, 40, k), lerp(20, 60, k))
        p['look'] = (0.8, 0.8)
    if t > S('08_gosha') and t < S('09_girl'):
        p['look'] = (-1, -0.2)                             # shouts to the others
    if t > T_CLOSE:
        p['look'] = (0.3, 0.6); p['tremble'] = t*0.08; p['pale'] = 0.5
    if t > T_CLOSE + 1.4: p['look'] = (1, -0.1)            # turns his eyes to the voice
    return x, y, p


def vovan_pose(t):
    x, y = VX, VY
    hy = LAMP_L[1]
    a = ik(-1, (LAMP_L[0] - 60 - x)/KID_S, (hy - 30 - y)/KID_S + 270)
    b = ik(1, (LAMP_L[0] + 40 - x)/KID_S, (hy + 10 - y)/KID_S + 270)
    p = dict(la=a, ra=b, look=(1, -0.1), brow=1.0, pale=0.0, mouth=mouth_env('04_vovan', t))
    if T_RAISE < t < T_RAISE + 1.0: p['sx'] = 4*math.sin(t*18)
    if t > T_OUT: p['look'] = (1, 0.0); p['tremble'] = t*0.07
    return x, y, p


def girl_pose(t):
    p = dict(la=(30, 60), ra=(34, 60), look=(1, 0.0), brow=1.0, pale=0.4,
             mouth=max(mouth_env('03_girl', t), mouth_env('09_girl', t)))
    if S('03_girl') < t < S('04_vovan'): p['ra'] = (120, 15)     # points: right behind Palych
    if t > T_CLOSE: p['la'] = (60, 120); p['ra'] = (60, 120); p['tremble'] = t*0.07
    return p


# ---------- props ----------
def draw_lamp_tripod(ctx, x, y, yw, on, t):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    setc(ctx, hexc('#14301f')); rrect(ctx, x - 46, y - 52, 92, 30, 5); ctx.fill()
    rot = -0.15*math.cos(yw) + 1.6*ang(t)*0.35
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(rot)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    fw = max(10, 82*math.cos(yw)); fx = 100*math.sin(yw)*0.85
    setc(ctx, hexc('#9b7a22')); rrect(ctx, fx - fw - 8, -62, 2*fw + 16, 124, 10); ctx.fill()
    if on < 0.05:
        setc(ctx, hexc('#4a4436')); rrect(ctx, fx - fw, -54, 2*fw, 108, 8); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if e is not None:
        if on > 0.02:
            e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(rot)
            c = lamp_col(t)
            setc(e, (c[0], c[1], c[2], 0.95*min(1, on/0.55))); rrect(e, fx - fw, -54, 2*fw, 108, 8); e.fill(); e.restore()
        e.set_matrix(ctx.get_matrix())
        a = (0.35 + 0.65*(1 if int(t*3) % 2 else 0))*(1 - smooth((t - T_OUT + 0.1)/0.2))
        if a > 0.02:
            setc(e, (1.0, 0.25, 0.2, 0.9*a)); rrect(e, x - 42, y - 48, 18, 22, 3); e.fill()


def right_tripod(ctx, t):
    """the second floodlight: dark head, full battery with an open lid, the bitten cable"""
    x, y = RT
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(0.15)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    setc(ctx, hexc('#55585c')); rrect(ctx, -82, -54, 164, 108, 8); ctx.fill()
    ctx.restore()
    # cable: from the battery up the pole to the head, bitten through at CUT_Y
    ctx.set_line_width(9); setc(ctx, hexc('#121214'))
    cx = x + 26
    ctx.move_to(cx, y - 66); ctx.curve_to(cx + 30, y - 120, cx + 10, y - 170, cx + 8, CUT_Y + 26); ctx.stroke()
    ctx.move_to(cx + 8, CUT_Y - 26); ctx.line_to(cx + 4, y - 440); ctx.line_to(x + 40, y - 450); ctx.stroke()
    setc(ctx, hexc('#e08a3a')); ctx.set_line_width(3.5)
    for i in range(-2, 3):          # frayed copper strands at both ends
        ctx.move_to(cx + 8 + i*1.5, CUT_Y + 26); ctx.line_to(cx + 8 + i*4, CUT_Y + 16); ctx.stroke()
        ctx.move_to(cx + 8 + i*1.5, CUT_Y - 26); ctx.line_to(cx + 8 + i*4, CUT_Y - 16); ctx.stroke()
    setc(ctx, hexc('#121214'))
    for sgn in (1, -1):              # tooth notches on the insulation
        for j in range(3):
            yy = CUT_Y + sgn*(30 + j*9)
            ctx.move_to(cx + 3, yy); ctx.line_to(cx - 1, yy + sgn*4); ctx.line_to(cx + 3, yy + sgn*8); ctx.close_path(); ctx.fill()
    # battery box
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    setc(ctx, hexc('#14301f')); rrect(ctx, x - 46, y - 52, 92, 30, 5); ctx.fill()
    k = smooth((t - T_LID)/0.5)       # the lid flips up
    ctx.save(); ctx.translate(x - 60, y - 66); ctx.rotate(-1.9*k)
    setc(ctx, hexc('#2a7049')); rrect(ctx, 0, -10, 120, 14, 4); ctx.fill(); ctx.restore()
    e = EMIT['ctx']
    if e is not None and k > 0.05:
        e.set_matrix(ctx.get_matrix())
        for i in range(4):
            a = k*clamp((t - T_LID - 0.3 - i*0.25)/0.2)
            if a < 0.02: continue
            setc(e, (0.35, 0.95, 0.45, 0.9*a)); rrect(e, x - 42 + i*22, y - 48, 18, 22, 3); e.fill()


CUT_Y = RT[1] - 250


def beam(ctx, t):
    e = EMIT['ctx']
    if e is None: return
    p = power(t)
    if p < 0.02: return
    a0 = ang(t); x0, y0 = LAMP_L; L = reach(t) - x0 + 150
    c = lamp_col(t)
    e.set_matrix(ctx.get_matrix()); e.save()
    g = cairo.LinearGradient(x0, y0, x0 + L*math.cos(a0), y0 + L*math.sin(a0))
    g.add_color_stop_rgba(0, c[0], c[1], c[2], 0.2*min(1.2, p)); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    e.set_source(g)
    e.move_to(x0, y0)
    for s in (-0.2, 0.2):
        e.line_to(x0 + L*math.cos(a0 + s), y0 + L*math.sin(a0 + s))
    e.close_path(); e.fill(); e.restore()


# ---------- the body ----------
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
        emit_ellipse(ctx, hx + kk*48*s - 4, hy + 5*s, 8, 8*bl, (1, 1, 0.95, 1.0))
    e = EMIT['ctx']
    if e is not None:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.75))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s + 6*s*mo); e.close_path(); e.fill()


def body(ctx, t):
    x = body_x(t)
    bob = 8*abs(math.sin(t*3.0)) if T_RAISE < t < T_ARRIVE else 0
    k = 1.0
    mo = '06_palych' if t < S('07_narr') else '11_palych'
    body_dark(ctx, t, x, BY - bob, k, mo)


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def shadows(ctx, t, gx, gp, vp, ip):
    p = power(t)
    if p < 0.05: return
    a = 0.6*min(1, p/0.55)
    host_shadow(ctx, 'girl', ip, a*0.8, GIRLX, FEET + 40, GIRLX + 220)
    host_shadow(ctx, 'vovan', vp, a, VX, VY, VX + 260)
    gp2 = dict(gp); gp2.pop('run', None)
    host_shadow(ctx, 'gosha', gp2, a*(1 - 0.6*walk(t)), gx, GY, gx + lerp(300, 120, walk(t)))


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp = gosha_state(t)
    vx, vy, vp = vovan_pose(t); ip = girl_pose(t)
    shadows(ctx, t, gx, gp, vp, ip)
    whistle_floor(ctx, -30, FEET + 30)
    beam(ctx, t)
    body(ctx, t)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    def figs(c):
        draw_person(c, 'gosha', gx, gy, KID_S, gp)
        draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    figs(ctx)
    clear_emit(ctx, figs)
    right_tripod(ctx, t)
    draw_lamp_tripod(ctx, LAMP_L[0], 1790, YAW_R, power(t), t)


def lights(ctx, t):
    p = power(t); c = lamp_col(t)
    z = max(ctx.get_matrix().xx, 0.7)
    out_ = []
    lx, ly = dev(ctx, *LAMP_L)
    out_.append((lx, ly, 0.10*p, c, 1300*z, 40*z))
    out_.append((lx, ly, 1.0*p, c, (reach(t) - 290)*1.05*z, 0, ang(t), 0.34))
    bx, by = dev(ctx, lerp(1000, 1500, raise_(t)), 1450)
    out_.append((bx, by, 0.15*p, c, 800*z, 0))
    k = smooth((t - T_LID - 0.3)/1.0)        # the full battery's green glow
    if k > 0:
        gx_, gy_ = dev(ctx, RT[0], RT[1] - 40)
        out_.append((gx_, gy_, 0.22*k, (0.4, 1.0, 0.5), 520*z, 0))
    kk = 0.006 + 0.07*p
    return out_, (AMB[0] + kk, AMB[1] + kk*0.97, AMB[2] + kk*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # the trembling beam, the body waits at its edge
    k = smooth(t/5.0)
    begin(ctx, zoom=lerp(0.9, 1.0, k), cx=lerp(1050, 1250, k), cy=1300, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene2(ctx, t):   # Gosha: the second floodlight!
    a = S('02_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.5, 1.6, k), cx=GX0 + 60, cy=FEET - 430, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene3(ctx, t):   # girl: it's in the dark, right behind Palych
    a = S('03_girl'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(0.95, 1.1, k), cx=lerp(1800, 1950, k), cy=1350, shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene4(ctx, t):   # Vovan: go, I'll light the way
    a = S('04_vovan'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.5, 1.6, k), cx=lerp(470, 450, k), cy=FEET - 440, shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene5(ctx, t):   # the beam goes further, Gosha walks, the body backs off
    a = S('05_narr'); k = smooth((t - a)/6.5)
    begin(ctx, zoom=lerp(0.85, 0.95, k), cx=lerp(1250, 1900, k), cy=1320, shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene6(ctx, t):   # Palych: come closer, Gosha
    a = S('06_palych'); k = smooth((t - a)/3.3)
    begin(ctx, zoom=lerp(1.2, 1.35, k), cx=lerp(2150, 2300, k), cy=lerp(1250, 1200, k), shake=0.5, t=t)
    world(ctx, t); return lights(ctx, t)


def scene7(ctx, t):   # Gosha reaches the floodlight and opens the battery
    a = S('07_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.1, 1.5, k), cx=lerp(2050, 2200, k), cy=lerp(1400, 1520, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene8(ctx, t):   # four green bars
    a = S('08_gosha'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(2.6, 3.0, k), cx=RT[0] - 40, cy=lerp(1640, 1660, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene9(ctx, t):   # girl: then why did it go out?
    a = S('09_girl'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.6, 1.7, k), cx=GIRLX - 80, cy=FEET - 330, shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene10(ctx, t):  # the bitten cable
    a = S('10_narr'); k = smooth((t - a)/5.0)
    begin(ctx, zoom=lerp(2.2, 3.2, k), cx=RT[0] + 30, cy=lerp(1450, CUT_Y, k), shake=0.4, t=t)
    world(ctx, t); return lights(ctx, t)


def scene11(ctx, t):  # its voice right behind Gosha
    a = S('11_palych'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.3, 1.5, k), cx=lerp(2200, 2280, k), cy=lerp(1300, 1220, k), shake=0.6, t=t)
    world(ctx, t); return lights(ctx, t)


def scene12(ctx, t):  # the last bar on the first floodlight dies
    a = S('12_narr'); k = smooth((t - a)/2.2)
    begin(ctx, zoom=lerp(2.0, 2.8, k), cx=lerp(330, 300, k), cy=lerp(1560, 1730, k), shake=0.5 + sh(t, T_OUT, 4), t=t)
    world(ctx, t); return lights(ctx, t)


def scene13(ctx, t):  # darkness: Gosha in the green glow, the eyes beside him
    a = S('13_final'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.5, 1.9, k), cx=lerp(2250, 2300, k), cy=lerp(1350, 1250, k), shake=0.8 + sh(t, a + 1.4, 5, 0.4), t=t)
    world(ctx, t); return lights(ctx, t)


NAMES = ['01_narr', '02_gosha', '03_girl', '04_vovan', '05_narr', '06_palych', '07_narr', '08_gosha', '09_girl', '10_narr', '11_palych', '12_narr', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 28, 'ПРОВОД'
